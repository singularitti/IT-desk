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
import hashlib
import json
import math
import re
import shutil
import struct
import subprocess
import sys
import urllib.request
import wave
from collections.abc import Iterable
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


def download(url: str, target: Path) -> None:
    curl = shutil.which("curl")
    if curl:
        subprocess.run([curl, "--fail", "--location", "--silent", "--show-error", "--connect-timeout", "20",
                        "--max-time", "600", "--retry", "2", "--output", str(target), url], check=True)
    else:
        with urllib.request.urlopen(url, timeout=60) as response, target.open("wb") as file:
            shutil.copyfileobj(response, file)


def file_hash(path: Path) -> str:
    with path.open("rb") as file:
        return hashlib.file_digest(file, "sha256").hexdigest()


def ensure_model() -> None:
    for name, expected in zip(MODEL_FILES, build.MODEL_HASHES, strict=True):
        target = MODEL_DIR / name
        if target.is_file() and file_hash(target) == expected:
            continue
        print(f"downloading {name} …", flush=True)
        with build.atomic_output(target) as temporary:
            download(MODEL_URL + name, temporary)
            if file_hash(temporary) != expected:
                raise ValueError(f"SHA-256 mismatch for {name}")
        target.with_suffix(".part").unlink(missing_ok=True)  # clean up older interrupted downloads


def lang_for(voice: str) -> str:
    return "en-gb" if voice.startswith("b") else "en-us"


def wav_path(text: str, voice: str) -> Path:
    return WAV_DIR / f"{build.clip_id(text, voice)}.wav"


def check_wav(w: wave.Wave_read) -> None:
    if w.getframerate() != SR or w.getnchannels() != 1 or w.getsampwidth() != 2 or not w.getnframes():
        raise ValueError("expected nonempty 24 kHz mono PCM WAV")


def valid_wav(path: Path) -> bool:
    try:
        with wave.open(str(path), "rb") as w:
            check_wav(w)
            w.setpos(w.getnframes() - 1)
            return len(w.readframes(1)) == 2
    except (EOFError, OSError, ValueError, wave.Error):
        return False


def write_wav(chunks: Iterable[bytes], target: Path) -> None:
    with wave.open(str(target), "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        for chunk in chunks:
            w.writeframesraw(chunk)


def synthesize(jobs: list[tuple[str, str]]) -> None:
    if not jobs:
        return
    import numpy as np
    from kokoro_onnx import Kokoro

    ensure_model()
    kokoro = Kokoro(str(MODEL_DIR / MODEL_FILES[0]), str(MODEL_DIR / MODEL_FILES[1]))
    for n, (text, voice) in enumerate(jobs, 1):
        samples, sr = kokoro.create(text, voice=voice, speed=build.VOICE_SPEED, lang=lang_for(voice))
        if sr != SR or not samples.size:
            raise ValueError(f"invalid synthesis for clip {build.clip_id(text, voice)}")
        pcm = (np.clip(samples, -1.0, 1.0) * 32767).astype("<i2").tobytes()
        target = wav_path(text, voice)
        with build.atomic_output(target) as temporary:
            write_wav([pcm], temporary)
        if n % 100 == 0 or n == len(jobs):
            print(f"  voiced {n}/{len(jobs)}", flush=True)


def encode_m4a(src: Path, target: Path) -> None:
    if shutil.which("afconvert"):
        cmd = ["afconvert", "-f", "m4af", "-d", f"aac@{SR}", "-c", "1", "-b", BITRATE, str(src), str(target)]
    else:
        cmd = ["ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(src), "-c:a", "aac", "-ar", str(SR),
               "-ac", "1", "-b:a", BITRATE, "-movflags", "+faststart", str(target)]
    completed = subprocess.run(cmd, capture_output=True)
    if completed.returncode or not build.valid_m4a(target):
        raise RuntimeError(f"{cmd[0]} failed to encode {target.name} (exit {completed.returncode})")


def to_m4a(src: Path, target: Path) -> None:
    with build.atomic_output(target) as temporary:
        encode_m4a(src, temporary)


def frames(path: Path) -> bytes:
    with wave.open(str(path), "rb") as w:
        check_wav(w)
        pcm = w.readframes(w.getnframes())
        if len(pcm) != w.getnframes() * 2:
            raise ValueError(f"incomplete audio for {path.name}")
        return pcm


def silence(seconds: float) -> bytes:
    return b"\x00\x00" * int(SR * seconds)


def beep(seconds: float = 0.12, freq: float = 880.0) -> bytes:
    n = int(SR * seconds)
    return b"".join(struct.pack("<h", int(5000 * math.sin(2 * math.pi * freq * k / SR)
                                          * min(1, k / 240, (n - k) / 240))) for k in range(n))


def seconds(pcm: bytes) -> float:
    return len(pcm) / 2 / SR


def write_track(chunks: list[bytes], target: Path) -> None:
    # Use the same scratch directory for the WAV and AAC, cleaning it on either outcome.
    with build.atomic_output(target) as temporary:
        mix = temporary.with_suffix(".wav")
        write_wav(chunks, mix)
        encode_m4a(mix, temporary)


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


def print_cache_keys(docs: list[build.Doc], jobs: list[tuple[str, str]]) -> None:
    """Describe the WAV inventory and the inputs that determine chapter playback order."""
    ids = sorted(build.clip_id(text, voice) for text, voice in jobs)
    clips = hashlib.sha256("\n".join(ids).encode("ascii")).hexdigest()
    chapters = []
    for doc in docs:
        if doc.kind == "chapter":
            dialogs = [[(turn.role, turn.who, turn.text) for turn in dialog.turns] for dialog in doc.dialogs]
            chapters.append((doc.key, doc.says, dialogs))
    # The sorted set can be identical after a dialogue is reordered or split.
    plan = json.dumps([clips, chapters], ensure_ascii=False, separators=(",", ":"))
    print(f"engine={build.voice_cache_prefix().removesuffix('|') or 'v1'}")
    print(f"clips={clips}")
    print(f"media={hashlib.sha256(plan.encode('utf-8')).hexdigest()}")


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--list", action="store_true", help="only count the lines that need audio")
    mode.add_argument("--cache-keys", action="store_true", help="print CI cache keys without generating audio")
    args = ap.parse_args()
    docs = build.load_book()
    jobs = build.voiced_lines(docs)
    if args.cache_keys:
        print_cache_keys(docs, jobs)
        return
    missing = [j for j in jobs if not valid_wav(wav_path(*j))]
    print(f"{len(jobs)} lines need audio, {len(missing)} not voiced yet")
    if args.list:
        return
    if not (shutil.which("afconvert") or shutil.which("ffmpeg")):
        raise SystemExit("needs afconvert (macOS) or ffmpeg to write m4a files")
    if build.check(docs):
        raise SystemExit(1)

    synthesize(missing)

    adir = build.OUT / "audio"
    build.CLIP_DIR.mkdir(parents=True, exist_ok=True)
    wanted = {build.clip_id(*j): j for j in jobs}
    missing_ids = {build.clip_id(*j) for j in missing}
    available = build.existing_clips() - missing_ids
    todo = [cid for cid in wanted if cid not in available]
    with ThreadPoolExecutor(max_workers=8) as ex:
        list(ex.map(lambda cid: to_m4a(wav_path(*wanted[cid]), build.CLIP_DIR / f"{cid}.m4a"), todo))
    build_tracks(docs, adir)
    stale = [p for p in build.CLIP_DIR.glob("*.m4a")
             if p.stem not in wanted and re.fullmatch(r"[0-9a-f]{12}(?:\.tmp)?", p.stem)]
    tracks = {f"{key}-{kind}" for key, kinds in build.expected_tracks(docs).items() for kind in kinds}
    stale_tracks = [p for p in adir.glob("*.m4a") if p.stem not in tracks
                    and re.fullmatch(r"ch\d+-(?:shadow|dialog|reply)(?:\.tmp)?", p.stem)]
    for p in [*stale, *stale_tracks]:
        p.unlink()
    print(f"clips: {len(todo)} new, {len(stale)} removed, {len(wanted)} in total")
    if stale_tracks:
        print(f"tracks: {len(stale_tracks)} stale files removed")

    print("done. Now run: uv run tools/build.py")


if __name__ == "__main__":
    main()
