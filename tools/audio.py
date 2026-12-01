# /// script
# requires-python = ">=3.14"
# dependencies = ["kokoro-onnx>=0.4"]
# ///
"""Generate the natural-voice audio for 《开口就会问》 with Kokoro TTS.

Output, all in ebook/audio/:
    clips/<id>.m4a     one short clip for every sentence you can tap in the e-book (also used by Anki)
    chNN-shadow.m4a    shadowing track: each sentence, then a pause to repeat it
    chNN-dialog.m4a    the chapter's dialogs
    chNN-reply.m4a     the dialogs again; before each of Alex's lines there is a beep and a pause
                       for you to say it, then the model line

Kokoro (https://github.com/hexgrad/kokoro, Apache-2.0) runs locally. The model files (about 350 MB)
are downloaded once into .cache/kokoro/ from the kokoro-onnx project's releases. Converting to m4a
uses macOS `afconvert`, or `ffmpeg` elsewhere (the GitHub Pages workflow runs this on Linux).

Usage:
    uv run tools/audio.py            # generate what's missing, then rebuild with: uv run tools/build.py
    uv run tools/audio.py --list     # only count the lines that need audio
"""
from __future__ import annotations

import argparse
import math
import os
import shutil
import struct
import subprocess
import sys
import urllib.request
import wave
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

MODEL_URL = "https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/"
MODEL_FILES = ("kokoro-v1.0.onnx", "voices-v1.0.bin")
MODEL_DIR = build.CACHE / "kokoro"
WAV_DIR = build.CACHE / "kokoro-wav"
SR = 24000
BITRATE = "32000"


def ensure_model() -> None:
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    for name in MODEL_FILES:
        target = MODEL_DIR / name
        if target.exists():
            continue
        print(f"downloading {name} …")
        tmp = target.with_suffix(".part")
        urllib.request.urlretrieve(MODEL_URL + name, tmp)
        os.replace(tmp, target)


def lang_for(voice: str) -> str:
    return "en-gb" if voice.startswith("b") else "en-us"


def wav_path(text: str, voice: str) -> Path:
    return WAV_DIR / f"{build.clip_id(text, voice)}.wav"


def synthesize(jobs: list[tuple[str, str]]) -> None:
    todo = [j for j in jobs if not wav_path(*j).exists()]
    if not todo:
        return
    import numpy as np
    from kokoro_onnx import Kokoro

    kokoro = Kokoro(str(MODEL_DIR / MODEL_FILES[0]), str(MODEL_DIR / MODEL_FILES[1]))
    WAV_DIR.mkdir(parents=True, exist_ok=True)
    for n, (text, voice) in enumerate(todo, 1):
        samples, sr = kokoro.create(text, voice=voice, speed=build.VOICE_SPEED, lang=lang_for(voice))
        assert sr == SR, sr
        pcm = (np.clip(samples, -1.0, 1.0) * 32767).astype("<i2").tobytes()
        target = wav_path(text, voice)
        tmp = target.with_suffix(".tmp")
        with wave.open(str(tmp), "wb") as w:
            w.setnchannels(1)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes(pcm)
        os.replace(tmp, target)
        if n % 100 == 0 or n == len(todo):
            print(f"  voiced {n}/{len(todo)}", flush=True)


def to_m4a(src: Path, target: Path) -> None:
    tmp = target.with_name(target.stem + ".tmp.m4a")
    if shutil.which("afconvert"):
        cmd = ["afconvert", "-f", "m4af", "-d", "aac", "-b", BITRATE, str(src), str(tmp)]
    else:
        cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", str(src), "-c:a", "aac", "-b:a", BITRATE,
               "-movflags", "+faststart", str(tmp)]
    subprocess.run(cmd, check=True, capture_output=True)
    os.replace(tmp, target)


def frames(path: Path) -> bytes:
    with wave.open(str(path), "rb") as w:
        assert w.getframerate() == SR and w.getnchannels() == 1 and w.getsampwidth() == 2, path
        return w.readframes(w.getnframes())


def silence(seconds: float) -> bytes:
    return b"\x00\x00" * int(SR * seconds)


def beep(seconds: float = 0.12, freq: float = 880.0) -> bytes:
    n = int(SR * seconds)
    return b"".join(struct.pack("<h", int(5000 * math.sin(2 * math.pi * freq * k / SR)
                                          * min(1, k / 240, (n - k) / 240))) for k in range(n))


def seconds(pcm: bytes) -> float:
    return len(pcm) / 2 / SR


def write_track(chunks: list[bytes], target: Path) -> None:
    mix = build.CACHE / "mix" / f"{target.stem}.wav"
    mix.parent.mkdir(parents=True, exist_ok=True)
    with wave.open(str(mix), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes(b"".join(chunks))
    to_m4a(mix, target)
    mix.unlink()


def build_tracks(docs: list[build.Doc], adir: Path) -> None:
    for d in docs:
        if d.kind != "chapter":
            continue
        if d.says:
            buf = [silence(0.6)]
            for s in d.says:
                text = build.tts_text(s)
                if text:
                    pcm = frames(wav_path(text, build.AGENT_VOICE))
                    buf += [pcm, silence(1.2 * seconds(pcm) + 1.0)]
            write_track(buf, adir / f"{d.key}-shadow.m4a")
        if d.dialogs:
            talk, reply = [silence(0.6)], [silence(0.6)]
            for n, dl in enumerate(d.dialogs):
                uv = build.user_voice(d.key, n, build.dialog_user(dl))
                for t in dl.turns:
                    text = build.tts_text(t.text)
                    if not text:
                        continue
                    pcm = frames(wav_path(text, build.AGENT_VOICE if t.role == "agent" else uv))
                    talk += [pcm, silence(0.45)]
                    if t.role == "agent":
                        reply += [beep(), silence(1.3 * seconds(pcm) + 1.5), pcm, silence(0.8)]
                    else:
                        reply += [pcm, silence(0.45)]
                talk.append(silence(1.5))
                reply.append(silence(1.5))
            write_track(talk, adir / f"{d.key}-dialog.m4a")
            write_track(reply, adir / f"{d.key}-reply.m4a")
        print(f"  tracks for {d.key}", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--list", action="store_true", help="only count the lines that need audio")
    args = ap.parse_args()
    if not (shutil.which("afconvert") or shutil.which("ffmpeg")):
        raise SystemExit("needs afconvert (macOS) or ffmpeg to write m4a files")

    docs = build.load_book()
    jobs = build.voiced_lines(docs)
    missing = [j for j in jobs if not wav_path(*j).exists()]
    print(f"{len(jobs)} lines need audio, {len(missing)} not voiced yet")
    if args.list:
        return

    ensure_model()
    synthesize(jobs)

    adir = build.OUT / "audio"
    build.CLIP_DIR.mkdir(parents=True, exist_ok=True)
    wanted = {build.clip_id(*j): j for j in jobs}
    todo = [cid for cid in wanted if not (build.CLIP_DIR / f"{cid}.m4a").exists()]
    with ThreadPoolExecutor(max_workers=8) as ex:
        list(ex.map(lambda cid: to_m4a(wav_path(*wanted[cid]), build.CLIP_DIR / f"{cid}.m4a"), todo))
    stale = [p for p in build.CLIP_DIR.glob("*.m4a") if p.stem not in wanted]
    for p in stale:
        p.unlink()
    print(f"clips: {len(todo)} new, {len(stale)} removed, {len(wanted)} in total")

    build_tracks(docs, adir)
    print("done. Now run: uv run tools/build.py")


if __name__ == "__main__":
    main()
