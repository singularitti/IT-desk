"""Build 《开口就会问》 from the Markdown sources in book/.

Usage:
    uv run tools/build.py            # check + web e-book + combined Markdown + Anki deck + EPUB
    uv run tools/build.py check      # only run the checks

The EPUB needs pandoc on the PATH; without it that step is skipped.

Natural-voice audio is made separately with `uv run tools/audio.py` (Kokoro TTS).
Run it before this script so the e-book and the Anki deck can pick up the clips.
"""
from __future__ import annotations

import argparse
import hashlib
import html
import itertools
import json
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import time
import zipfile
from contextlib import closing, contextmanager
from dataclasses import dataclass, field
from datetime import date
from functools import cache, cached_property
from importlib.metadata import version
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BOOK = ROOT / "book"
TOOLS = ROOT / "tools"
OUT = ROOT / "ebook"
CACHE = ROOT / ".cache"

TITLE = "开口就会问"
SUBTITLE = "Ask Away · 英语提问训练，从 IT 服务台到日常生活"

# (part title, number of its first chapter)
PARTS = [
    ("第一部分　先弄明白", 0),
    ("第二部分　问句是怎么搭起来的", 3),
    ("第三部分　服务台上怎么问", 12),
    ("第四部分　场景实战", 19),
    ("第五部分　出了服务台", 26),
]
SCENARIO_CHAPTERS = range(19, 26)

SAY_RE = re.compile(r"^- 🔊 (.+)$")
TURN_RE = re.compile(r"^> \*\*(Agent|User(?: \(([^)]+)\))?):\*\* (.+)$")
GLOSS_RE = re.compile(r"（[^）]*）")
CJK_RE = re.compile(r"[　-〿一-鿿＀-￯]")
FENCE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")

BANNED_ZH = ["让我们", "值得注意的是", "本质上", "底层逻辑", "赋能", "闭环", "抓手", "颗粒度"]
BANNED_EN = ["May I know", "Kindly", "do the needful", "revert back"]


# ---------------------------------------------------------------- parsing

@dataclass
class Turn:
    role: str  # "agent" | "user"
    who: str
    text: str  # Markdown inline text


@dataclass
class Dialog:
    title: str
    turns: list[Turn]


@dataclass
class Card:
    zh: str
    en: str
    answer: str


@dataclass
class Doc:
    path: Path
    kind: str  # "intro" | "chapter" | "appendix"
    key: str  # "home", "ch03", "appA"
    number: int | None
    title: str
    text: str
    says: list[str] = field(default_factory=list)
    dialogs: list[Dialog] = field(default_factory=list)
    cards: list[Card] = field(default_factory=list)
    headings: list[str] = field(default_factory=list)
    syntax_problems: list[str] = field(default_factory=list)

    @cached_property
    def speech_markup(self) -> SpeechMarkup:
        return SpeechMarkup(render_doc(self))


def strip_md(s: str) -> str:
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", s)
    s = s.replace("`", "")
    return s.strip()


DIGITS = ("zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine")
LETTER_NAMES = dict(zip("ABCDEFGHIJKLMNOPQRSTUVWXYZ", (
    "eigh", "bee", "see", "dee", "ee", "F", "gee", "aitch", "eye", "jay", "kay", "ell", "em",
    "en", "oh", "pee", "cue", "ar", "ess", "tee", "you", "vee", "double you", "ex", "why", "zee",
)))
SPELL_SYMBOLS = {".": "dot", "@": "at", "_": "underscore", "-": "dash", "+": "plus", "/": "slash", "\\": "backslash"}
DOMAIN = r"(?:[a-z0-9-]+\.)+(?:com|net|org|edu|gov|io|example)\b"
ADDRESS_RE = re.compile(
    rf"(?<![\w@])(?:[a-z0-9][a-z0-9._+-]*@{DOMAIN}|(?:https?://)?{DOMAIN}(?:/[a-z0-9_.-]+)*/?)", re.I)


def spell(s: str) -> str:
    return " ".join(DIGITS[int(c)] if c.isascii() and c.isdigit()
                    else LETTER_NAMES.get(c.upper(), SPELL_SYMBOLS.get(c, c)) for c in s)


def speak_address(match: re.Match) -> str:
    local, at, address = match[0].rpartition("@")
    protocol = re.match(r"(https?)://", address, re.I)
    if protocol:
        address = address[protocol.end():]
    host, slash, path = address.partition("/")
    if path.endswith("."):
        path, end = path[:-1], "."
    else:
        end = ""
    host_parts = {"neverssl": "never ess ess ell", "speedtest": "speed test", "sharepoint": "SharePoint", "io": "eye oh"}
    spoken_host = " dot ".join(host_parts.get(part.lower(), part.replace("-", " dash ")) for part in host.split("."))
    spoken_path = " slash " + re.sub(r"[/_.-]", lambda m: f" {SPELL_SYMBOLS[m[0]]} ", path) if slash else ""
    prefix = spell(local) + " at " if at else ""
    if protocol:
        prefix += spell(protocol[1]) + " colon slash slash "
    return prefix + spoken_host + spoken_path + end


def spoken_text(s: str) -> str:
    """Clean display text and make technical identifiers unambiguous for speech."""
    s = GLOSS_RE.sub("", s)
    s = re.sub(r"\s+/\s+", ". ", s)
    s = re.sub(r"\s*[↗↘]", "", s)
    s = re.sub(r"\[[^\]]*\]", "", s)
    s = re.sub(r"▒+", "something", s)
    s = "".join(ch for ch in s if not CJK_RE.match(ch))
    s = s.replace("What/When/Where", "What, when, or where").replace("Send/Receive", "Send and Receive")
    s = ADDRESS_RE.sub(speak_address, s)
    s = re.sub(r"\\{2}[A-Za-z][A-Za-z0-9]*(?:\\[A-Za-z0-9_-]+)+",
               lambda m: "backslash backslash " + " backslash ".join(m[0][2:].split("\\")), s)
    s = re.sub(r"\b(INC)\s*(\d{5,})\b", lambda m: spell(m[1]) + " " + spell(m[2]), s)
    s = re.sub(r"\bINC\b(?=\s+\d)", lambda m: spell(m[0]), s)
    s = re.sub(r"\b0[xX][0-9A-Fa-f]+\b", lambda m: spell(m[0]), s)
    s = re.sub(r"\b(?=[A-Z\d-]*\d)[A-Z]{2,}(?:-[A-Z\d]+){2,}\b", lambda m: spell(m[0]), s)
    s = re.sub(r"\b(?:[A-Z]-)+[A-Z]\b", lambda m: spell(m[0].replace("-", "")), s)
    s = re.sub(r"(?<![\d-])(?:\d-\d,\s*)+\d-\d(?![\d-])",
               lambda m: ", ".join(spell(group.strip().replace("-", "")) for group in m[0].split(",")), s)
    s = re.sub(r"\b(?:\d+-){2,}\d+\b|(?<![-\d])\b\d{3}-\d{4}\b(?!-\d)",
               lambda m: spell(m[0].replace("-", "")), s)
    s = re.sub(r"\bfs\d{2}\b", lambda m: spell(m[0]), s, flags=re.I)
    s = re.sub(r"\b[A-Z](?=\s+(?:as in|drive)\b)", lambda m: spell(m[0]), s)
    s = re.sub(r"\bA or B\b", "eigh or bee", s)
    s = re.sub(r"\bETA\b", "ee tee eigh", s)
    s = re.sub(r"\bEsc\b", "Escape", s)
    s = re.sub(r"\b(Microsoft|Office) 365\b", r"\1 three sixty-five", s)
    # Kokoro often pronounces the verb “close” like the adjective. Limit the
    # homophone to the verb uses in this book, preserving e.g. “a close call”.
    s = re.sub(r"\bclose\b(?= (?:the (?:lid|ticket|keyboard ticket|ones)|this ticket|it\b|chrome\b|"
               r"anything\b|completely\b|bracket\b|parenthesis\b|at seven\b)|, or show\b)",
               "cloze", s, flags=re.I)
    s = re.sub(r"(?<=the app )close(?=[?.!])", "cloze", s, flags=re.I)
    if re.fullmatch(r"[A-Z]", s.strip()):
        s = spell(s.strip())
    return re.sub(r"\s+", " ", s).strip()


def tts_text(s: str) -> str:
    """Get the spoken form of a Markdown line."""
    return spoken_text(html.unescape(strip_md(s)))


def manuscript_lines(text: str):
    """Yield each line and whether it is part of a fenced code block."""
    fence = ""
    for line in text.splitlines():
        match = FENCE_RE.match(line)
        if fence:
            yield line, True
            if match and match[1].startswith(fence) and not match[2].strip():
                fence = ""
        elif match:
            fence = match[1]
            yield line, True
        else:
            yield line, False


def parse_table(lines: list[str]) -> list[list[str]]:
    rows = []
    for ln in lines:
        ln = ln.strip()
        if not ln.startswith("|"):
            break
        cells = re.split(r"(?<!\\)\|", ln[1:])
        if not cells[-1].strip():
            cells.pop()
        cells = [c.strip().replace(r"\|", "|") for c in cells]
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
            continue
        rows.append(cells)
    return rows


def load_doc(path: Path, kind: str) -> Doc:
    text = path.read_text(encoding="utf-8")
    lines = [line if not code else "" for line, code in manuscript_lines(text)]
    first = lines[0] if lines else ""
    if not first.startswith("# "):
        raise SystemExit(f"{path.name}: first line must be a level-1 heading")
    title = first[2:].strip()
    if kind == "chapter":
        number = int(path.name[:2])
        key = f"ch{number:02d}"
    elif kind == "appendix":
        number = None
        key = f"app{path.name[0]}"
    else:
        number = None
        key = "home"
    doc = Doc(path, kind, key, number, title, text)

    last_h4 = ""
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("## ") or ln.startswith("### "):
            doc.headings.append(ln.lstrip("#").strip())
            last_h4 = ""
        if ln.startswith("#### "):
            last_h4 = ln[5:].strip()
        m = SAY_RE.match(ln)
        if m:
            doc.says.append(m.group(1).strip())
        elif "🔊" in ln:
            doc.syntax_problems.append(f"line {i + 1}: use '- 🔊 ' at the start of a read-aloud line")
        if re.match(r"^> \*\*(?:Agent|User\b)", ln) and not TURN_RE.match(ln):
            doc.syntax_problems.append(f"line {i + 1}: malformed dialog turn")
        if TURN_RE.match(ln):
            turns = []
            while i < len(lines) and TURN_RE.match(lines[i]):
                tm = TURN_RE.match(lines[i])
                role = "agent" if tm.group(1) == "Agent" else "user"
                who = "Alex" if role == "agent" else (tm.group(2) or "User")
                turns.append(Turn(role, who, tm.group(3).strip()))
                i += 1
            doc.dialogs.append(Dialog(last_h4 or "对话", turns))
            continue
        if re.match(r"^#{2,3} 记忆卡片\s*$", ln):
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            rows = parse_table(lines[j:])
            if len(rows) < 2 or len(rows[0]) != 3:
                doc.syntax_problems.append(f"line {i + 1}: 记忆卡片 must be followed by a three-column table")
            for offset, cells in enumerate(rows[1:], j + 3):
                if len(cells) != 3:
                    doc.syntax_problems.append(f"line {offset}: expected three flashcard cells")
                    continue
                zh, en, ans = cells
                doc.cards.append(Card(zh, en, "" if ans in ("—", "-", "–") else ans))
        i += 1
    return doc


def load_book() -> list[Doc]:
    docs = []
    intro = BOOK / "intro.md"
    if intro.exists():
        docs.append(load_doc(intro, "intro"))
    for p in sorted((BOOK / "chapters").glob("*.md")):
        docs.append(load_doc(p, "chapter"))
    for p in sorted((BOOK / "appendices").glob("*.md")):
        docs.append(load_doc(p, "appendix"))
    return docs


# ---------------------------------------------------------------- voices and clips
# Kokoro voice ids (see tools/audio.py). "a" = American, "b" = British; "f"/"m" = female/male.

AGENT_VOICE = "af_heart"
USER_VOICES = ["am_michael", "bf_emma", "am_fenrir", "af_bella", "bm_george", "am_puck"]
VOICE_SPEED = 1.0
MODEL_HASHES = (
    "7d5df8ecf7d4b1878015a32686053fd0eebe2bc377234608764cc0ef3636a6c5",
    "bca610b8308e8d99f32e6fe4197e7ec01679264efed0cac9140fe9c29f1fbf7d",
)
CLIP_DIR = OUT / "audio" / "clips"
# Table columns whose English is a wrong or awkward example: never voiced.
SILENT_HEADS = re.compile(r"错误|直译|别这么问|追责|别扭|需要判断|IT 的叫法|听起来像")
QUOTE_RE = re.compile(r'"([^"\n]+)"')


# The voice must match the speaker's gender. Add new names here; the check warns about unknown ones.
FEMALE_NAMES = {"Megan", "Priya", "Jen", "Aisha", "Linda", "Sarah", "Olivia", "Hannah", "Diane", "Nicole",
                "Maria", "Lauren", "Emily", "Grace", "Tina", "Rosa", "Rachel", "Ms. Thompson"}
MALE_NAMES = {"Dave", "Carlos", "Tom", "Kevin", "Raj", "Mike", "Ben", "Marcus", "Ryan", "Greg", "Jason",
              "Nick", "Luis", "Paul", "Mr. Thompson"}
NEUTRAL_NAMES = {"Sam", "Pharmacist", "User"}  # either voice is fine


def dialog_user(dl: "Dialog") -> str:
    return next((t.who for t in dl.turns if t.role == "user"), "User")


def user_voice(key: str, n: int, who: str = "") -> str:
    """Stable voice for the n-th dialog of a document, of the same gender as the speaker's name."""
    h = int(hashlib.md5(f"{key}-{n}".encode(), usedforsecurity=False).hexdigest(), 16)
    voice = USER_VOICES[h % len(USER_VOICES)]
    want = "f" if who in FEMALE_NAMES else "m" if who in MALE_NAMES else voice[1]
    if voice[1] != want:
        pool = [v for v in USER_VOICES if v[1] == want]
        voice = pool[h % len(pool)]
    return voice


@cache
def voice_cache_prefix() -> str:
    packages = ("kokoro-onnx", "onnxruntime", "espeakng-loader", "phonemizer")
    settings = "|".join((*MODEL_HASHES, *(version(name) for name in packages)))
    fingerprint = hashlib.sha256(settings.encode()).hexdigest()
    # Preserve existing web and Anki media names for the original locked engine.
    if fingerprint == "42a2e2331315be4633935c3c0d559499e9987970089342f9eea82ee244d728b1":
        return ""
    return fingerprint + "|"


def clip_id(text: str, voice: str) -> str:
    key = f"{voice_cache_prefix()}{voice}|{VOICE_SPEED}|{text}"
    return hashlib.sha1(key.encode(), usedforsecurity=False).hexdigest()[:12]


def speakable(text: str) -> bool:
    text = GLOSS_RE.sub("", text).strip()
    return bool(re.search(r"[A-Za-z]", text)) and not CJK_RE.search(text)


def agent_texts(doc: Doc) -> list[str]:
    return list(dict.fromkeys(line.text for line in doc.speech_markup.lines
                              if line.kind != "turn"))


@dataclass(frozen=True)
class SpeechLine:
    display: str
    text: str
    voice: str
    kind: str

    @property
    def id(self) -> str:
        return clip_id(self.text, self.voice)


def speech_lines(doc: Doc) -> list[SpeechLine]:
    """All speakable page elements and the source fields needed by Anki."""
    lines = list(doc.speech_markup.lines)
    for card in doc.cards:
        for field in (card.en, card.answer):
            text = tts_text(field)
            if text:
                lines.append(SpeechLine(strip_md(field), text, AGENT_VOICE, "card"))
    return lines


def voiced_lines(docs: list[Doc]) -> list[tuple[str, str]]:
    """Every (text, voice) pair that gets its own clip."""
    return list(dict.fromkeys((line.text, line.voice) for doc in docs for line in speech_lines(doc)))


def existing_clips() -> set[str]:
    return {p.stem for p in CLIP_DIR.glob("*.m4a") if re.fullmatch(r"[0-9a-f]{12}", p.stem) and valid_m4a(p)}


def valid_m4a(path: Path) -> bool:
    """Check container bounds, the audio sample entry and a nonempty media payload."""
    try:
        with path.open("rb") as file:
            end = file.seek(0, 2)
            position = 0
            kinds = set()
            while position < end:
                file.seek(position)
                header = file.read(8)
                if len(header) != 8:
                    return False
                size = int.from_bytes(header[:4])
                min_size = 8
                if size == 1:
                    length = file.read(8)
                    if len(length) != 8:
                        return False
                    size = int.from_bytes(length)
                    min_size = 16
                elif size == 0:
                    size = end - position
                if not min_size <= size <= end - position:
                    return False
                kind = header[4:]
                payload_size = size - min_size
                if kind == b"moov":
                    metadata = file.read(payload_size)
                    if b"mp4a" not in metadata or b"soun" not in metadata:
                        return False
                if (kind == b"ftyp" and payload_size < 8) or (kind == b"mdat" and not payload_size):
                    return False
                kinds.add(kind)
                position += size
    except OSError:
        return False
    return {b"ftyp", b"moov", b"mdat"} <= kinds


def expected_tracks(docs: list[Doc]) -> dict[str, tuple[str, ...]]:
    return {d.key: (("shadow",) if d.says else ()) + (("dialog", "reply") if d.dialogs else ())
            for d in docs if d.kind == "chapter"}


@contextmanager
def atomic_output(target: Path):
    """Publish the result only after its writer has finished successfully."""
    target.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=target.parent) as tmpdir:
        temporary = Path(tmpdir) / target.name
        yield temporary
        temporary.replace(target)


# ---------------------------------------------------------------- checks

def check(docs: list[Doc]) -> int:
    problems = 0
    expected = {"home", *(f"ch{n:02d}" for n in range(32)), *(f"app{letter}" for letter in "ABCDEFGHIJ")}
    missing = expected - {d.key for d in docs}
    if missing:
        print("missing documents: " + ", ".join(sorted(missing)))
        problems += len(missing)
    seen = set()
    print(f"{'file':<34} {'say':>4} {'dlg':>4} {'turn':>5} {'card':>5}")
    for d in docs:
        nturns = sum(len(x.turns) for x in d.dialogs)
        print(f"{d.path.name:<34} {len(d.says):>4} {len(d.dialogs):>4} {nturns:>5} {len(d.cards):>5}")
        warn = d.syntax_problems.copy()
        if d.key in seen:
            warn.append(f"duplicate document key: {d.key}")
        seen.add(d.key)
        if d.kind == "chapter":
            if not d.dialogs:
                warn.append("missing model dialog")
            need = ["练一练", "记忆卡片", "小结"]
            if d.number not in SCENARIO_CHAPTERS:
                need.insert(0, "跟我读")
            for h in need:
                if not any(x == h or x.startswith(h + "：") for x in d.headings):
                    warn.append(f"missing section: {h}")
            if len(d.cards) < 6:
                warn.append(f"only {len(d.cards)} cards")
            if len(d.says) < 8:
                warn.append(f"only {len(d.says)} 🔊 lines")
            if not d.title.startswith(f"第 {d.number} 章　"):
                warn.append("chapter number in the title must match the filename")
        if d.kind == "appendix" and not d.title.startswith(f"附录 {d.key[-1]}　"):
            warn.append("appendix letter in the title must match the filename")
        for c in d.cards:
            if not c.zh or not c.en:
                warn.append(f"empty card cell: {c}")
            if CJK_RE.search(GLOSS_RE.sub("", c.en)):
                warn.append(f"Chinese in English card column: {c.en}")
            if CJK_RE.search(GLOSS_RE.sub("", c.answer)):
                warn.append(f"Chinese in answer card column: {c.answer}")
        for w in BANNED_ZH:
            if w in d.text:
                warn.append(f"banned Chinese phrase: {w}")
        for w in BANNED_EN:
            for ln in d.text.splitlines():
                if w.lower() in ln.lower() and ("Agent:" in ln or ln.startswith("- 🔊")):
                    warn.append(f"banned English in model line: {ln[:70]}")
        for dl in d.dialogs:
            for t in dl.turns:
                if t.role == "agent" and re.search(
                    r"\b(what'?s|tell me|give me|read me|read out|type in)\b.{0,25}\b(password|passcode|code)\b",
                    t.text, re.I):
                    warn.append(f"agent may be asking for a secret: {t.text[:70]}")
        for dl in d.dialogs:
            for who in {t.who for t in dl.turns if t.role == "user"}:
                if who not in FEMALE_NAMES | MALE_NAMES | NEUTRAL_NAMES:
                    warn.append(f"speaker {who!r}: add the name to FEMALE_NAMES or MALE_NAMES in build.py")
            if len({t.who for t in dl.turns if t.role == "user"}) > 1:
                warn.append(f"dialog {dl.title!r} has more than one user speaker; they would share one voice")
        if d.text.count("<details") != d.text.count("</details>"):
            warn.append("unbalanced <details>")
        for w in warn:
            print(f"    ! {w}")
        problems += len(warn)
    total = lambda f: sum(f(d) for d in docs)
    print(f"\nTOTAL  say={total(lambda d: len(d.says))}  dialogs={total(lambda d: len(d.dialogs))}"
          f"  cards={total(lambda d: len(d.cards))}  warnings={problems}")
    return problems


# ---------------------------------------------------------------- HTML

def inline_md(md, s: str) -> str:
    out = md.reset().convert(s)
    return re.sub(r"^<p>(.*)</p>$", r"\1", out.strip(), flags=re.S)


def render_doc(d: Doc) -> str:
    import markdown

    md = markdown.Markdown(extensions=["extra", "sane_lists"], output_format="html")
    lines = list(manuscript_lines(d.text))[1:]  # drop the H1, rendered separately
    out: list[str] = []
    dcount = 0
    i = 0
    while i < len(lines):
        ln, code = lines[i]
        if code:
            out.append(ln)
            i += 1
            continue
        m = SAY_RE.match(ln)
        if m:
            raw = m.group(1).strip()
            gloss = ""
            gm = re.search(r"（[^）]*）\s*$", raw)
            if gm:
                gloss = gm.group(0).strip()
                raw = raw[: gm.start()].rstrip()
            attr = html.escape(tts_text(raw), quote=True)
            item = f'- <span class="say" data-say="{attr}">{inline_md(md, raw)}</span>'
            if gloss:
                item += f' <span class="gloss">{gloss}</span>'
            out.append(item)
            i += 1
            continue
        if TURN_RE.match(ln):
            dcount += 1
            block = [f'<div class="dialog" data-id="{d.key}-d{dcount}">',
                     '<div class="dlg-bar"><button type="button" data-act="play">▶ 听对话</button>'
                     '<button type="button" data-act="reply">接话练习</button></div>']
            dialog = d.dialogs[dcount - 1]
            uv = user_voice(d.key, dcount - 1, dialog_user(dialog))
            for turn in dialog.turns:
                voice = AGENT_VOICE if turn.role == "agent" else uv
                spoken = html.escape(tts_text(turn.text), quote=True)
                block.append(
                    f'<p class="turn {turn.role}" data-say="{spoken}" data-voice="{voice}">'
                    f'<span class="who">{html.escape(turn.who)}</span>'
                    f'<span class="line">{inline_md(md, turn.text)}</span></p>')
                i += 1
            block.append("</div>")
            out.append("")
            out.append("".join(block))
            out.append("")
            continue
        out.append(ln)
        i += 1
    body = md.reset().convert("\n".join(out))
    body = body.replace("<table>", '<div class="table-wrap"><table>').replace("</table>", "</table></div>")
    # a small "card" class for the flashcard table
    body = re.sub(r'(<h[23][^>]*>记忆卡片</h[23]>\s*<div class="table-wrap">)<table>',
                  r'\1<table class="cards">', body)
    return body


VOID_TAGS = frozenset("area base br col embed hr img input link meta param source track wbr".split())


@dataclass
class Element:
    tag: str
    attrs: dict[str, str | None] = field(default_factory=dict)
    children: list[str | Element] = field(default_factory=list)
    speech: SpeechLine | None = None

    def text(self) -> str:
        if self.tag == "br":
            return " "
        return "".join(node.text() if isinstance(node, Element) else node for node in self.children)

    def contains_code(self) -> bool:
        return self.tag in {"code", "pre"} or any(isinstance(node, Element) and node.contains_code()
                                                   for node in self.children)

    def render(self, clips: set[str]) -> str:
        if self.tag == "!--":
            return f"<!--{self.children[0]}-->"
        content = "".join(node.render(clips) if isinstance(node, Element) else html.escape(node, quote=False)
                          for node in self.children)
        if not self.tag:
            return content
        attrs = self.attrs.copy()
        if self.speech and self.speech.id in clips:
            attrs["data-clip"] = self.speech.id
        attributes = "".join(f" {key}" if value is None else f' {key}="{html.escape(value, quote=True)}"'
                             for key, value in attrs.items())
        start = f"<{self.tag}{attributes}>"
        return start if self.tag in VOID_TAGS else f"{start}{content}</{self.tag}>"


class SpeechMarkup(HTMLParser):
    """Annotate the same rendered elements that feed both playback and audio generation."""

    def __init__(self, rendered: str):
        super().__init__()
        self.root = Element("")
        self.stack = [self.root]
        self.lines: list[SpeechLine] = []
        self.feed(rendered)
        self.close()
        self.annotate(self.root)

    def handle_starttag(self, tag, attrs):
        node = Element(tag, dict(attrs))
        self.stack[-1].children.append(node)
        if tag not in VOID_TAGS:
            self.stack.append(node)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID_TAGS:
            self.handle_endtag(tag)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag == tag:
                del self.stack[i:]
                break

    def handle_data(self, data):
        children = self.stack[-1].children
        if children and isinstance(children[-1], str):
            children[-1] += data
        else:
            children.append(data)

    def handle_comment(self, data):
        self.stack[-1].children.append(Element("!--", children=[data]))

    def add_speech(self, node: Element, display: str, text: str, kind: str, voice: str = AGENT_VOICE):
        if text:
            node.attrs["data-say"] = text
            node.speech = SpeechLine(display, text, voice, kind)
            self.lines.append(node.speech)

    def annotate(self, node: Element):
        classes = (node.attrs.get("class") or "").split()
        if "say" in classes:
            self.add_speech(node, node.text(), node.attrs["data-say"], "say")
        elif "turn" in classes:
            line = next(child for child in node.children if isinstance(child, Element)
                        and child.attrs.get("class") == "line")
            self.add_speech(node, line.text(), node.attrs["data-say"], "turn", node.attrs["data-voice"])
        elif node.tag == "table":
            self.annotate_table(node)
        elif node.tag not in {"!--", "a", "code", "pre", "summary", "h1"} and "gloss" not in classes:
            children = []
            for child in node.children:
                if isinstance(child, Element):
                    self.annotate(child)
                    children.append(child)
                else:
                    children.extend(self.quoted_speech(child))
            node.children = children

    def annotate_table(self, table: Element):
        heads: list[str] = []
        for group in table.children:
            if not isinstance(group, Element):
                continue
            for row in group.children:
                if not isinstance(row, Element) or row.tag != "tr":
                    continue
                cells = [node for node in row.children if isinstance(node, Element)]
                if group.tag == "thead":
                    heads = [cell.text() for cell in cells]
                    for cell in cells:
                        self.annotate(cell)
                    continue
                for i, cell in enumerate(cells):
                    if i < len(heads) and SILENT_HEADS.search(heads[i]):
                        continue
                    display = cell.text().strip()
                    text = spoken_text(display) if speakable(display) and not cell.contains_code() else ""
                    if text:
                        span = Element("span", {"class": "say-cell"}, cell.children)
                        self.add_speech(span, display, text, "say-cell")
                        cell.children = [span]
                    else:
                        self.annotate(cell)

    def quoted_speech(self, text: str):
        start = 0
        for match in QUOTE_RE.finditer(text):
            display = match[1]
            speech = spoken_text(display) if speakable(display) else ""
            if not speech:
                continue
            yield text[start:match.start()]
            span = Element("span", {"class": "say-q"}, [match[0]])
            self.add_speech(span, display, speech, "say-q")
            yield span
            start = match.end()
        yield text[start:]


def toc_html(docs: list[Doc]) -> str:
    parts = []
    chapters = [d for d in docs if d.kind == "chapter"]
    for idx, (ptitle, start) in enumerate(PARTS):
        end = PARTS[idx + 1][1] if idx + 1 < len(PARTS) else 10**6
        items = [d for d in chapters if start <= d.number < end]
        if not items:
            continue
        lis = "".join(f'<li><a href="#{d.key}">{html.escape(d.title)}</a></li>' for d in items)
        parts.append(f'<li class="part"><span>{html.escape(ptitle)}</span><ol>{lis}</ol></li>')
    apps = [d for d in docs if d.kind == "appendix"]
    if apps:
        lis = "".join(f'<li><a href="#{d.key}">{html.escape(d.title)}</a></li>' for d in apps)
        parts.append(f'<li class="part"><span>附录</span><ol>{lis}</ol></li>')
    return '<ol class="toc">' + "".join(parts) + "</ol>"


def part_of(d: Doc) -> str:
    if d.kind == "appendix":
        return "附录"
    if d.kind != "chapter":
        return ""
    title = ""
    for ptitle, start in PARTS:
        if d.number >= start:
            title = ptitle
    return title


def build_html(docs: list[Doc]) -> Path:
    audio_index = {}
    for key, kinds in expected_tracks(docs).items():
        for kind in kinds:
            file = OUT / "audio" / f"{key}-{kind}.m4a"
            if valid_m4a(file):
                audio_index.setdefault(key, {})[kind] = f"audio/{file.name}"
    clips = existing_clips()
    sections = []
    for d in docs:
        body = d.speech_markup.root.render(clips)
        part = part_of(d)
        header = f'<p class="part-label">{html.escape(part)}</p>' if part else ""
        sections.append(
            f'<section class="doc" id="{d.key}" data-title="{html.escape(d.title, quote=True)}" hidden>'
            f'{header}<h1>{html.escape(d.title)}</h1>{body}</section>')
    nav = [{"key": d.key, "title": d.title} for d in docs]
    tpl = (TOOLS / "template.html").read_text(encoding="utf-8")
    page = (tpl.replace("__TITLE__", TITLE)
               .replace("__SUBTITLE__", SUBTITLE)
               .replace("__BUILD_DATE__", date.today().isoformat())
               .replace("<!--TOC-->", toc_html(docs))
               .replace("<!--CONTENT-->", "\n".join(sections))
               .replace("/*NAV*/[]", json.dumps(nav, ensure_ascii=False).replace("<", "\\u003c"))
               .replace("/*AUDIO*/{}", json.dumps(audio_index, ensure_ascii=False)))
    speakable_count = sum(len(d.speech_markup.lines) for d in docs)
    print(f"clips: {page.count('data-clip=')}/{speakable_count} tappable lines use natural-voice clips")
    OUT.mkdir(exist_ok=True)
    target = OUT / "index.html"
    for name in ("sw.js", "manifest.webmanifest", "icon.svg"):
        shutil.copy2(TOOLS / "static" / name, OUT / name)
    # PNG icons (Android home screen, iOS) are rendered from the SVG, not kept in the repository
    for size in (192, 512):
        render_svg(TOOLS / "static" / "icon.svg", OUT / f"icon-{size}.png", size)
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
    with atomic_output(target) as temporary:
        temporary.write_text(page, encoding="utf-8")
    return target


def render_svg(svg: Path, png: Path, width: int) -> None:
    """Rasterize an SVG with resvg (bundled with the resvg-py package; uses the system's fonts)."""
    import resvg_py

    png.write_bytes(bytes(resvg_py.svg_to_bytes(svg_path=str(svg), width=width)))


def build_combined_md(docs: list[Doc]) -> Path:
    chunks = [f"# {TITLE}\n\n{SUBTITLE}\n"]
    current_part = None
    for d in docs:
        part = part_of(d)
        if part and part != current_part:
            chunks.append(f"\n---\n\n<!-- {part} -->\n")
            current_part = part
        # demote headings by one level so the book title stays the only H1
        body = "\n".join(re.sub(r"^(#{1,5}) ", r"#\1 ", line) if not code else line
                         for line, code in manuscript_lines(d.text))
        chunks.append(body.strip() + "\n")
    target = OUT / f"{TITLE}.md"
    with atomic_output(target) as temporary:
        temporary.write_text("\n\n".join(chunks), encoding="utf-8")
    return target


# ---------------------------------------------------------------- EPUB

def epub_markdown(d: Doc, part: str | None) -> str:
    """Markdown for pandoc: parts become level-1 headings and everything else moves down a level."""
    out: list[str] = []
    if part:
        out += [f"# {part}", ""]
    lines = list(manuscript_lines(d.text))
    for i, (ln, code) in enumerate(lines):
        if code:
            out.append(ln)
            continue
        if re.match(r"^#{1,5} ", ln):
            ln = "#" + ln
        ln = re.sub(r"^- 🔊 ", "- ", ln)
        ln = ln.replace('<details markdown="1">', "<details>")
        m = TURN_RE.match(ln)
        if m:  # show speaker names the way the web book does
            ln = f"> **{'Alex' if m.group(1) == 'Agent' else (m.group(2) or 'User')}:** {m.group(3)}"
        out.append(ln)
        # each dialog turn is its own paragraph inside the quote
        if m and i + 1 < len(lines) and not lines[i + 1][1] and TURN_RE.match(lines[i + 1][0]):
            out.append(">")
    return "\n".join(out) + "\n"


def manuscript_digest(docs: list[Doc]) -> str:
    digest = hashlib.sha256()
    for doc in docs:
        digest.update(doc.key.encode() + b"\0" + doc.text.encode() + b"\0")
    return "urn:sha256:" + digest.hexdigest()


def build_epub(docs: list[Doc]) -> Path | None:
    pandoc = shutil.which("pandoc")
    if not pandoc:
        print("epub: skipped (pandoc not found)")
        return None
    target = OUT / f"{TITLE}.epub"
    help_text = subprocess.run([pandoc, "--help"], check=True, capture_output=True).stdout
    split = "--split-level=2" if b"--split-level" in help_text else "--epub-chapter-level=2"
    with atomic_output(target) as temporary:
        work = temporary.parent
        files = []
        current = None
        for n, d in enumerate(docs):
            part = part_of(d) or None
            heading = part if part != current else None
            current = part or current
            d_text = epub_markdown(d, heading)
            if d.kind == "intro":  # the preface stays a top-level entry
                d_text = re.sub(r"^## ", "# ", d_text, count=1)
            f = work / f"{n:02d}.md"
            f.write_text(d_text, encoding="utf-8")
            files.append(str(f))
        cover = work / "cover.png"
        render_svg(TOOLS / "static" / "cover.svg", cover, 1600)
        metadata = work / "source.xml"
        metadata.write_text(f'<dc:source xmlns:dc="http://purl.org/dc/elements/1.1/">'
                            f'{manuscript_digest(docs)}</dc:source>', encoding="utf-8")
        cmd = [pandoc, *files, "--from", "markdown-smart", "--to", "epub3", "--output", str(temporary),
               "--toc", "--toc-depth=2", split,
               "--epub-metadata", str(metadata),
               "--metadata", f"title={TITLE}", "--metadata", f"subtitle={SUBTITLE}",
               "--metadata", "lang=zh-Hans", "--metadata", f"date={date.today().isoformat()}",
               "--css", str(TOOLS / "static" / "epub.css"),
               "--epub-cover-image", str(cover)]
        subprocess.run(cmd, check=True)
    print(f"epub: {target.relative_to(ROOT)}")
    return target


# ---------------------------------------------------------------- Anki

ANKI_CSS = """
.card { font-family: "PingFang SC", "Microsoft YaHei", "Noto Sans CJK SC", sans-serif;
        font-size: 22px; text-align: center; color: #1d2230; background: #fbfaf7; line-height: 1.5; }
.nightMode.card, .card.nightMode { color: #e9e7e1; background: #1f2229; }
.hint { font-size: 15px; color: #8a8f99; margin-top: 10px; }
.en { font-size: 24px; font-weight: 600; margin: 8px 0; }
.ans { font-size: 22px; font-style: italic; margin: 8px 0; }
.ch, .small { font-size: 14px; color: #8a8f99; margin-top: 12px; }
"""


def _speak(field: str) -> str:
    """Play the natural-voice clip if the note has one, otherwise Anki's own TTS."""
    return (f"{{{{#{field}Audio}}}}{{{{{field}Audio}}}}{{{{/{field}Audio}}}}"
            f"{{{{^{field}Audio}}}}{{{{tts en_US:{field}}}}}{{{{/{field}Audio}}}}")


def anki_timestamp(target: Path) -> int:
    now = int(time.time())
    if not target.is_file():
        return now
    try:
        with zipfile.ZipFile(target) as previous, closing(sqlite3.connect(":memory:")) as conn:
            conn.deserialize(previous.read("collection.anki2"))
            last_mod, = conn.execute("SELECT max(mod) FROM notes").fetchone()
    except (zipfile.BadZipFile, KeyError, sqlite3.Error):
        return now
    # Anki's “if newer” setting compares whole seconds, including immediate rebuilds.
    return max(now, (last_mod or 0) + 1)


def write_anki(package, media: dict[str, Path], target: Path, timestamp: int) -> None:
    # genanki's ZIP writer leaves its temporary database behind and requires copied, renamed media.
    with closing(sqlite3.connect(":memory:")) as conn:
        package.write_to_db(conn.cursor(), timestamp, itertools.count(timestamp * 1000))
        conn.commit()
        database = conn.serialize()
    with atomic_output(target) as temporary, zipfile.ZipFile(temporary, "w") as archive:
        archive.writestr("collection.anki2", database)
        archive.writestr("media", json.dumps(dict(enumerate(media))))
        for i, path in enumerate(media.values()):
            archive.write(path, str(i))


def unique_cards(docs: list[Doc]) -> list[tuple[Doc, Card]]:
    seen: dict[str, tuple[Doc, Card]] = {}
    for doc in docs:
        for card in doc.cards:
            key = strip_md(card.en).lower()
            owner, first = seen.setdefault(key, (doc, card))
            if not first.answer and card.answer:
                seen[key] = owner, Card(first.zh, first.en, card.answer)
    return list(seen.values())


# These revised cards retain the GUIDs of their counterparts in the first deck.
ANKI_PREVIOUS_PROMPTS = {
    ("ch17", "Would a workaround help now, or should we troubleshoot after your meeting?"):
        "Would you like a quick fix now, or a full fix after your meeting?",
    ("ch22", 'Does either monitor say "No signal," or are both screens just black?'):
        'Do they say "No signal," or is the screen just black?',
    ("ch23", "What time did HR approve for us to end their access?"):
        "Is this a planned departure, or do we need to cut off access right away?",
    ("ch08", "So you're still waiting for the code, right?"): "Okay, so no code yet, right?",
    ("ch11", "Do you remember whether you clicked any links in that email?"):
        "Do you remember if you opened anything from that email?",
    ("ch11", "Could I get your employee ID? That'll help me find your account."):
        "Could I get your employee ID? It's just to verify your account.",
    ("ch14", "In classic Outlook, can you click File, then Office Account, and read me the version number?"):
        "In Outlook, can you click File, then Office Account, and read me the version number?",
    ("ch19", "For security, I'm going to call you back on the number in the company directory. Is this a good time?"):
        "For security, I'm going to call you back on the number in the company directory. Is that still your number?",
    ("ch19", "Keep the number on your screen to yourself."): "You'll never need to share a code with me.",
    ("ch20", "If you're allowed to disconnect from the VPN, does the page load any faster without it?"):
        "Does it get any better if you disconnect from the VPN for a minute?",
    ("ch20", "What status does your VPN app show right now?"): "Are you connected to the VPN right now?",
    ("ch21", "Do you need to accept and decline meetings on her behalf?"):
        "Should you be able to see private meetings, or just the regular ones?",
    ("ch21", "Can you hear the others? Can they hear you?"): "Can you hear them, or is it just that they can't hear you?",
    ("ch22", "Can you open Task Manager, sort by Memory, and tell me which app is using the most?"):
        "Can you open Task Manager and tell me what's at the top of the list?",
    ("ch22", "Is it okay if I shut it down and unplug it now?"): "Do you mind if I turn it off right away, just to be safe?",
    ("ch22", "When you try to print, does a message show up, or does the job just sit there?"):
        "Does it say offline, or does nothing come out?",
    ("ch23", "Which shared folders will she need beyond the standard access for her role?"):
        "Is there anyone on the team whose access we can copy?",
    ("ch23", "Who's approved to take over their work email or files?"):
        "Does anyone need to take over their email or files?",
    ("ch23", "Are there any work files stored only on the laptop?"):
        "Before I take it, is there anything on it you still need to save?",
    ("ch24", "Are you traveling right now?"): "Are you traveling right now, or using a VPN?",
    ("ch24", "Is now a good time to revoke your sign-in sessions? You may need to sign back in."):
        "Is it okay if I sign you out of all your sessions? You'll need to sign back in everywhere.",
    ("ch24", "If it turns up, can you bring it to the IT desk before using it?"):
        "Is it okay if we lock it remotely? If it turns up, we can unlock it.",
    ("ch27", "Welcome back! How was your time off?"): "Welcome back! How was the trip?",
    ("ch28", "I have a peanut allergy. Could you check with the kitchen whether this dish contains peanuts or might "
             "come into contact with them during prep?"): "Does this have nuts in it? I'm allergic.",
    ("ch28", "Could we get separate checks?"): "Can we split the check?",
    ("ch29", "Could you make a note that I've already restarted the router twice?"):
        "Could you make a note that I've already reset the router twice?",
    ("ch30", "Would it help to talk through some options, or would you rather I just listen?"):
        "Do you want my take, or do you just need to vent?",
    ("ch31", "How's the noise level at night?"): "How's the noise level, especially at night?",
    ("ch31", "Is there a minimum commitment?"): "Is there a contract, or is it month-to-month?",
}


def build_anki(docs: list[Doc]) -> Path:
    import genanki

    model = genanki.Model(
        1734511003,
        "开口就会问 · 问句卡",
        fields=[{"name": n} for n in ("Chinese", "English", "Answer", "Chapter", "EnglishAudio", "AnswerAudio")],
        templates=[
            {
                "name": "看中文，说问句",
                "qfmt": '<div class="zh">{{Chinese}}</div><div class="hint">用英语怎么问？说出来再翻面</div>',
                "afmt": '{{FrontSide}}<hr id="answer"><div class="en">{{English}}</div>'
                        + _speak("English") + '<div class="ch">{{Chapter}}</div>',
            },
            {
                "name": "看回答，想问句",
                "qfmt": '{{#Answer}}<div class="hint">对方这样回答，你刚才问的是什么？</div>'
                        '<div class="ans">{{Answer}}</div>' + _speak("Answer") + '{{/Answer}}',
                "afmt": '{{FrontSide}}<hr id="answer"><div class="en">{{English}}</div>'
                        + _speak("English") + '<div class="small">{{Chinese}}</div>',
            },
        ],
        css=ANKI_CSS,
    )
    deck = genanki.Deck(1734511002, f"{TITLE} Ask Away")
    clips = existing_clips()
    media: dict[str, Path] = {}

    def sound(text: str) -> str:
        cid = clip_id(tts_text(text), AGENT_VOICE) if text else ""
        if cid not in clips:
            return ""
        name = f"kaikou_{cid}.m4a"
        media[name] = CLIP_DIR / f"{cid}.m4a"
        return f"[sound:{name}]"

    for d, c in unique_cards(docs):
        en, ans = strip_md(c.en), strip_md(c.answer)
        original = ANKI_PREVIOUS_PROMPTS.get((d.key, en), en)
        note = genanki.Note(
            model=model,
            fields=[html.escape(strip_md(c.zh)), html.escape(en), html.escape(ans), html.escape(d.title),
                    sound(c.en), sound(c.answer)],
            tags=[d.key],
            guid=genanki.guid_for(original, d.key),
        )
        deck.add_note(note)
    target = OUT / "kaikou.apkg"
    write_anki(genanki.Package(deck), media, target, anki_timestamp(target))
    print(f"anki: {len(deck.notes)} notes, {len(media)} audio files -> {target.relative_to(ROOT)}")
    return target


# ---------------------------------------------------------------- main

def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("what", nargs="?", default="all", choices=["all", "check", "audio"])
    args = ap.parse_args()
    if args.what == "audio":
        raise SystemExit("Audio now has its own script: uv run tools/audio.py")
    docs = load_book()
    problems = check(docs)
    if args.what == "check" or problems:
        sys.exit(1 if problems else 0)
    print(f"html: {build_html(docs).relative_to(ROOT)}")
    print(f"md:   {build_combined_md(docs).relative_to(ROOT)}")
    build_anki(docs)
    build_epub(docs)


if __name__ == "__main__":
    main()
