"""Verify the complete audio, web, EPUB and Anki editions after a full build."""

from __future__ import annotations

import html
import json
import posixpath
import re
import shutil
import sqlite3
import subprocess
from contextlib import closing
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree as ET
from zipfile import ZipFile

import build


def require(condition, message: str) -> None:
    if not condition:
        raise ValueError(message)


class WebBook(HTMLParser):
    def __init__(self):
        super().__init__()
        self.sections = []
        self.lines = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        classes = (attrs.get("class") or "").split()
        if tag == "section" and "doc" in classes:
            self.sections.append(attrs.get("id"))
        if {"say", "say-cell", "say-q", "turn"}.intersection(classes):
            self.lines.append((attrs.get("data-say"), attrs.get("data-voice", build.AGENT_VOICE),
                               attrs.get("data-clip")))


def check_web_and_audio(docs: list[build.Doc]) -> None:
    expected = {build.clip_id(text, voice) for text, voice in build.voiced_lines(docs)}
    audio = build.OUT / "audio"
    actual = {p.stem for p in (audio / "clips").glob("*.m4a")}
    require(actual == expected, f"clip inventory: {len(expected - actual)} missing, {len(actual - expected)} stale")
    tracks = {f"{key}-{kind}.m4a" for key, kinds in build.expected_tracks(docs).items() for kind in kinds}
    require({p.name for p in audio.glob("*.m4a")} == tracks, "chapter track inventory differs from manuscript")
    files = sorted(audio.rglob("*.m4a"))
    for path in files:
        require(build.valid_m4a(path), f"incomplete AAC container: {path.name}")
    if ffmpeg := shutil.which("ffmpeg"):
        # The inventory above restricts filenames to generated ASCII identifiers.
        playlist = "".join(f"file 'file:{p.relative_to(audio).as_posix()}'\n" for p in files)
        subprocess.run([ffmpeg, "-v", "error", "-xerror", "-nostdin", "-protocol_whitelist", "file,pipe",
                        "-f", "concat", "-safe", "0", "-i", "pipe:0", "-map", "0:a:0", "-f", "null", "-"],
                       cwd=audio, input=playlist, text=True, check=True)
        print(f"decoded {len(files)} AAC files with FFmpeg")

    page = WebBook()
    page.feed((build.OUT / "index.html").read_text(encoding="utf-8"))
    page.close()
    require(page.sections == [d.key for d in docs], "web sections differ from manuscript")
    expected_lines = [(line.text, line.voice, line.id) for d in docs for line in d.speech_markup.lines]
    require(page.lines == expected_lines, "web speech text, speaker, clip ID or reading order differs")
    manifest = json.loads((build.OUT / "manifest.webmanifest").read_text(encoding="utf-8"))
    for icon in manifest["icons"]:
        require((build.OUT / icon["src"]).is_file(), f"missing icon: {icon['src']}")
    require((build.OUT / "sw.js").is_file(), "missing service worker")
    print(f"web: {len(page.sections)} sections, {len(page.lines)} playable elements; "
          f"audio: {len(actual)} clips, {len(tracks)} tracks")


def check_epub(docs: list[build.Doc]) -> None:
    with ZipFile(build.OUT / f"{build.TITLE}.epub") as archive:
        require(archive.testzip() is None, "damaged EPUB ZIP member")
        require(archive.read("mimetype") == b"application/epub+zip", "incorrect EPUB media type")
        roots = {name: ET.fromstring(archive.read(name)) for name in archive.namelist()
                 if name.endswith((".xhtml", ".opf", ".ncx", ".xml"))}
        package = next(root for name, root in roots.items() if name.endswith(".opf"))
        require(build.manuscript_digest(docs) in {el.text for el in package.iterfind(".//{*}source")},
                "EPUB was not built from the current manuscript")
        nav_path = next(name for name in roots if name.endswith("/nav.xhtml"))
        toc = next(n for n in roots[nav_path].iterfind(".//{*}nav")
                   if n.get("{http://www.idpf.org/2007/ops}type") == "toc")
        links = list(toc.iterfind(".//{*}a"))
        titles = []
        last_part = ""
        for doc in docs:
            part = build.part_of(doc)
            if part and part != last_part:
                titles.append(part)
            titles.append(doc.title)
            last_part = part
        require(["".join(link.itertext()).strip() for link in links] == titles, "EPUB contents/order differs")
        for link in links:
            ref = urlsplit(link.get("href", ""))
            name = posixpath.normpath(posixpath.join(posixpath.dirname(nav_path), unquote(ref.path)))
            ids = {node.get("id") for node in roots[name].iter()}
            require(not ref.fragment or unquote(ref.fragment) in ids, f"broken EPUB contents link: {name}")
        details = sum(len(list(root.iterfind(".//{*}details"))) for root in roots.values())
        expected = sum(1 for d in docs for line, code in build.manuscript_lines(d.text)
                       if not code and line.lstrip().startswith("<details"))
        require(details == expected, "EPUB exercise answers differ from manuscript")
        print(f"epub: {len(links)} contents entries, {details} expandable answers")


def check_anki(docs: list[build.Doc]) -> None:
    with ZipFile(build.OUT / "kaikou.apkg") as archive, closing(sqlite3.connect(":memory:")) as db:
        require(archive.testzip() is None, "damaged Anki ZIP member")
        db.deserialize(archive.read("collection.anki2"))
        require(db.execute("PRAGMA integrity_check").fetchone() == ("ok",), "Anki database failed integrity check")
        media = json.loads(archive.read("media"))
        targets = {build.strip_md(c.en).lower(): c for _, c in build.unique_cards(docs)}
        needed = set()
        notes = db.execute("SELECT id, flds FROM notes").fetchall()
        require(len(notes) == len(targets), "unexpected Anki note count")
        for nid, raw in notes:
            zh, en, answer, _, en_audio, answer_audio = raw.split("\x1f")
            card = targets.pop(html.unescape(en).lower())
            require(zh == html.escape(build.strip_md(card.zh)) and answer == html.escape(build.strip_md(card.answer)),
                    f"Anki translation or answer differs: {nid}")
            ordinals = {row[0] for row in db.execute("SELECT ord FROM cards WHERE nid=?", (nid,))}
            require(ordinals == ({0, 1} if answer else {0}), f"incorrect Anki reverse card: {nid}")
            for field, sound in ((card.en, en_audio), (card.answer, answer_audio)):
                if not field:
                    require(not sound, f"empty Anki field has audio: {nid}")
                    continue
                cid = build.clip_id(build.tts_text(field), build.AGENT_VOICE)
                name = f"kaikou_{cid}.m4a"
                require(sound == f"[sound:{name}]", f"Anki audio differs: {nid}")
                needed.add(name)
        require(set(media.values()) == needed and len(media) == len(needed), "Anki media inventory differs")
        for member, name in media.items():
            require(bool(re.fullmatch(r"kaikou_[a-f0-9]{12}\.m4a", name)), "unexpected Anki media name")
            require(archive.read(member) == (build.CLIP_DIR / name.removeprefix("kaikou_")).read_bytes(),
                    f"Anki embedded audio differs: {name}")
        count, = db.execute("SELECT COUNT(*) FROM cards").fetchone()
        print(f"anki: {len(notes)} notes, {count} cards, {len(media)} embedded clips")


def main() -> None:
    docs = build.load_book()
    check_web_and_audio(docs)
    check_epub(docs)
    check_anki(docs)
    combined = (build.OUT / f"{build.TITLE}.md").read_text(encoding="utf-8")
    require(all(f"## {doc.title}\n" in combined for doc in docs), "combined Markdown is missing a document")
    print("complete editions verified")


if __name__ == "__main__":
    main()
