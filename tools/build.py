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
import json
import re
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date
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


def strip_md(s: str) -> str:
    s = re.sub(r"\*\*(.+?)\*\*", r"\1", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"\1", s)
    s = s.replace("`", "")
    return s.strip()


def tts_text(s: str) -> str:
    """English text to speak: drop Chinese glosses, Markdown and slashes."""
    s = GLOSS_RE.sub("", strip_md(s))
    s = re.sub(r"\s+/\s+", ". ", s)
    s = re.sub(r"\[[^\]]*\]", "", s)
    s = re.sub(r"▒+", "something", s)
    s = "".join(ch for ch in s if not CJK_RE.match(ch))
    return re.sub(r"\s+", " ", s).strip()


def parse_table(lines: list[str]) -> list[list[str]]:
    rows = []
    for ln in lines:
        ln = ln.strip()
        if not ln.startswith("|"):
            break
        cells = [c.strip() for c in ln.strip("|").split("|")]
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
            continue
        rows.append(cells)
    return rows


def load_doc(path: Path, kind: str) -> Doc:
    text = path.read_text(encoding="utf-8")
    lines = text.splitlines()
    first = lines[0] if lines else ""
    if not first.startswith("# "):
        raise SystemExit(f"{path}: first line must be a level-1 heading")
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
        if ln.startswith("#### "):
            last_h4 = ln[5:].strip()
        m = SAY_RE.match(ln)
        if m:
            doc.says.append(m.group(1).strip())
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
            while j < len(lines) and not lines[j].strip().startswith("|"):
                j += 1
            rows = parse_table(lines[j:])
            for cells in rows[1:]:
                if len(cells) >= 2:
                    ans = cells[2] if len(cells) > 2 else ""
                    if ans in ("—", "-", "–"):
                        ans = ""
                    doc.cards.append(Card(cells[0], cells[1], ans))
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
CLIP_DIR = OUT / "audio" / "clips"
# Table columns whose English is a wrong or awkward example: never voiced (same list as the web page).
SILENT_HEADS = re.compile(r"错误|直译|别这么问|追责|别扭|需要判断|IT 的叫法")
QUOTE_RE = re.compile(r'"([^"一-鿿]*[A-Za-z][^"一-鿿]*)"')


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
    h = int(hashlib.md5(f"{key}-{n}".encode()).hexdigest(), 16)
    voice = USER_VOICES[h % len(USER_VOICES)]
    want = "f" if who in FEMALE_NAMES else "m" if who in MALE_NAMES else voice[1]
    if voice[1] != want:
        pool = [v for v in USER_VOICES if v[1] == want]
        voice = pool[h % len(pool)]
    return voice


def norm_key(text: str) -> str:
    """Loose key for matching page text to a clip (same rule as normKey() in the page)."""
    return re.sub(r"[^a-z0-9']+", " ", text.lower()).strip()


def clip_id(text: str, voice: str) -> str:
    return hashlib.sha1(f"{voice}|{VOICE_SPEED}|{text}".encode()).hexdigest()[:12]


def speakable(text: str) -> bool:
    return bool(re.search(r"[A-Za-z]{2,}", text)) and not CJK_RE.search(text)


def agent_texts(doc: Doc) -> list[str]:
    """Everything the page lets you tap in this document, apart from dialog lines."""
    out: list[str] = []
    lines = doc.text.splitlines()
    in_code = False
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith("```"):
            in_code = not in_code
            i += 1
            continue
        if in_code or ln.startswith("# ") or TURN_RE.match(ln) or "<summary>" in ln:
            i += 1
            continue
        m = SAY_RE.match(ln)
        if m:
            out.append(tts_text(m.group(1)))
            i += 1
            continue
        if ln.strip().startswith("|"):
            j = i
            while j < len(lines) and lines[j].strip().startswith("|"):
                j += 1
            rows = parse_table(lines[i:j])
            heads = rows[0] if rows else []
            for cells in rows[1:]:
                for c, cell in enumerate(cells):
                    head = heads[c] if c < len(heads) else ""
                    plain = strip_md(cell)
                    if speakable(plain):
                        if not SILENT_HEADS.search(head):
                            out.append(tts_text(plain))
                    else:
                        out += [tts_text(q) for q in QUOTE_RE.findall(plain)]
            i = j
            continue
        out += [tts_text(q) for q in QUOTE_RE.findall(re.sub(r"`[^`]*`", "", ln))]
        i += 1
    return [t for t in dict.fromkeys(out) if t]


def voiced_lines(docs: list[Doc]) -> list[tuple[str, str]]:
    """Every (text, voice) pair that gets its own clip."""
    jobs: list[tuple[str, str]] = []
    for d in docs:
        jobs += [(t, AGENT_VOICE) for t in agent_texts(d)]
        for n, dl in enumerate(d.dialogs):
            uv = user_voice(d.key, n, dialog_user(dl))
            for t in dl.turns:
                text = tts_text(t.text)
                if text:
                    jobs.append((text, AGENT_VOICE if t.role == "agent" else uv))
    return list(dict.fromkeys(jobs))


def existing_clips() -> set[str]:
    return {p.stem for p in CLIP_DIR.glob("*.m4a")} if CLIP_DIR.exists() else set()


# ---------------------------------------------------------------- checks

def check(docs: list[Doc]) -> int:
    problems = 0
    print(f"{'file':<34} {'say':>4} {'dlg':>4} {'turn':>5} {'card':>5}")
    for d in docs:
        nturns = sum(len(x.turns) for x in d.dialogs)
        print(f"{d.path.name:<34} {len(d.says):>4} {len(d.dialogs):>4} {nturns:>5} {len(d.cards):>5}")
        warn = []
        if d.kind == "chapter":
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
            if not re.match(r"^第 \d+ 章　", d.title):
                warn.append("title should look like '第 N 章　标题'")
        if d.kind == "appendix" and not re.match(r"^附录 [A-Z]　", d.title):
            warn.append("title should look like '附录 X　标题'")
        for c in d.cards:
            if not c.zh or not c.en:
                warn.append(f"empty card cell: {c}")
            if CJK_RE.search(GLOSS_RE.sub("", c.en)):
                warn.append(f"Chinese in English card column: {c.en}")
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


def render_doc(d: Doc, md, clips: set[str]) -> str:
    lines = d.text.splitlines()[1:]  # drop the H1, rendered separately
    out: list[str] = []
    dcount = 0
    i = 0
    while i < len(lines):
        ln = lines[i]
        m = SAY_RE.match(ln)
        if m:
            raw = m.group(1).strip()
            gloss = ""
            gm = re.search(r"（[^）]*）\s*$", raw)
            if gm:
                gloss = gm.group(0).strip()
                raw = raw[: gm.start()].rstrip()
            attr = html.escape(tts_text(raw), quote=True)
            item = f'- <span class="say" data-say="{attr}">{raw}</span>'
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
            uv = user_voice(d.key, dcount - 1, dialog_user(d.dialogs[dcount - 1]))
            while i < len(lines) and TURN_RE.match(lines[i]):
                tm = TURN_RE.match(lines[i])
                role = "agent" if tm.group(1) == "Agent" else "user"
                who = "Alex" if role == "agent" else (tm.group(2) or "User")
                text = tm.group(3).strip()
                spoken = tts_text(text)
                cid = clip_id(spoken, AGENT_VOICE if role == "agent" else uv)
                clip_attr = f' data-clip="{cid}"' if cid in clips else ""
                block.append(
                    f'<p class="turn {role}" data-say="{html.escape(spoken, quote=True)}"{clip_attr}>'
                    f'<span class="who">{html.escape(who)}</span>'
                    f'<span class="line">{inline_md(md, text)}</span></p>')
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
    body = re.sub(r'(<h2[^>]*>记忆卡片</h2>\s*<div class="table-wrap">)<table>', r'\1<table class="cards">', body)
    return body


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
    import markdown

    md = markdown.Markdown(extensions=["extra", "sane_lists"], output_format="html")
    audio_index = {}
    for f in sorted((OUT / "audio").glob("*.m4a")) if (OUT / "audio").exists() else []:
        key, kind = f.stem.split("-", 1)
        audio_index.setdefault(key, {})[kind] = f"audio/{f.name}"
    clips = existing_clips()
    clip_index = {}
    for d in docs:
        for t in agent_texts(d):
            cid = clip_id(t, AGENT_VOICE)
            if cid in clips:
                clip_index.setdefault(norm_key(t), cid)
    sections = []
    for d in docs:
        body = render_doc(d, md, clips)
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
               .replace("/*NAV*/[]", json.dumps(nav, ensure_ascii=False))
               .replace("/*AUDIO*/{}", json.dumps(audio_index, ensure_ascii=False))
               .replace("/*CLIPS*/{}", json.dumps(clip_index, ensure_ascii=False, separators=(",", ":"))))
    print(f"clips: {len(clip_index)} tappable lines and "
          f"{page.count('data-clip=')} dialog lines use natural-voice clips")
    OUT.mkdir(exist_ok=True)
    target = OUT / "index.html"
    target.write_text(page, encoding="utf-8")
    for name in ("sw.js", "manifest.webmanifest", "icon.svg"):
        shutil.copy2(TOOLS / "static" / name, OUT / name)
    # PNG icons (Android home screen, iOS) are rendered from the SVG, not kept in the repository
    for size in (192, 512):
        render_svg(TOOLS / "static" / "icon.svg", OUT / f"icon-{size}.png", size)
    (OUT / ".nojekyll").write_text("", encoding="utf-8")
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
        body = re.sub(r"^(#{1,5}) ", lambda m: "#" + m.group(1) + " ", d.text, flags=re.M)
        chunks.append(body.strip() + "\n")
    target = OUT / f"{TITLE}.md"
    target.write_text("\n\n".join(chunks), encoding="utf-8")
    return target


# ---------------------------------------------------------------- EPUB

def epub_markdown(d: Doc, part: str | None) -> str:
    """Markdown for pandoc: parts become level-1 headings and everything else moves down a level."""
    out: list[str] = []
    if part:
        out += [f"# {part}", ""]
    lines = d.text.splitlines()
    for i, ln in enumerate(lines):
        if re.match(r"^#{1,5} ", ln):
            ln = "#" + ln
        ln = re.sub(r"^- 🔊 ", "- ", ln)
        ln = ln.replace('<details markdown="1">', "<details>")
        m = TURN_RE.match(ln)
        if m:  # show speaker names the way the web book does
            ln = f"> **{'Alex' if m.group(1) == 'Agent' else (m.group(2) or 'User')}:** {m.group(3)}"
        out.append(ln)
        # each dialog turn is its own paragraph inside the quote
        if m and i + 1 < len(lines) and TURN_RE.match(lines[i + 1]):
            out.append(">")
    return "\n".join(out) + "\n"


def build_epub(docs: list[Doc]) -> Path | None:
    pandoc = shutil.which("pandoc")
    if not pandoc:
        print("epub: skipped (pandoc not found)")
        return None
    work = CACHE / "epub"
    if work.exists():
        shutil.rmtree(work)
    work.mkdir(parents=True)
    files, current = [], None
    for n, d in enumerate(docs):
        part = part_of(d) or None
        heading = part if part and part != current else None
        current = part or current
        if d.kind == "intro":
            heading = d.title
            d_text = epub_markdown(d, None)
            d_text = re.sub(r"^## ", "# ", d_text, count=1, flags=re.M)  # the preface stays a top-level entry
        else:
            d_text = epub_markdown(d, heading)
        f = work / f"{n:02d}.md"
        f.write_text(d_text, encoding="utf-8")
        files.append(str(f))
    target = OUT / f"{TITLE}.epub"
    cover = work / "cover.png"
    render_svg(TOOLS / "static" / "cover.svg", cover, 1600)
    cmd = [pandoc, *files, "--from", "markdown", "--to", "epub3", "--output", str(target),
           "--toc", "--toc-depth=2", "--split-level=2",
           "--metadata", f"title={TITLE}", "--metadata", f"subtitle={SUBTITLE}",
           "--metadata", "lang=zh-CN", "--metadata", f"date={date.today().isoformat()}",
           "--css", str(TOOLS / "static" / "epub.css"),
           "--epub-cover-image", str(cover)]
    subprocess.run(cmd, check=True)
    shutil.rmtree(work)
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
    media_dir = CACHE / "anki-media"
    if media_dir.exists():
        shutil.rmtree(media_dir)
    media_dir.mkdir(parents=True)
    media: list[str] = []

    def sound(text: str) -> str:
        cid = clip_id(tts_text(text), AGENT_VOICE) if text else ""
        if cid not in clips:
            return ""
        name = f"kaikou_{cid}.m4a"
        dest = media_dir / name
        if not dest.exists():
            shutil.copy2(CLIP_DIR / f"{cid}.m4a", dest)
            media.append(str(dest))
        return f"[sound:{name}]"

    seen = set()
    for d in docs:
        for c in d.cards:
            en = strip_md(c.en)
            if en.lower() in seen:
                continue
            seen.add(en.lower())
            ans = strip_md(c.answer)
            note = genanki.Note(
                model=model,
                fields=[html.escape(strip_md(c.zh)), html.escape(en), html.escape(ans), html.escape(d.title),
                        sound(en), sound(ans)],
                tags=[d.key],
                guid=genanki.guid_for(en, d.key),
            )
            deck.add_note(note)
    target = OUT / "kaikou.apkg"
    genanki.Package(deck, media_files=media).write_to_file(str(target))
    shutil.rmtree(media_dir)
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
    if args.what == "check":
        sys.exit(1 if problems else 0)
    print(f"html: {build_html(docs).relative_to(ROOT)}")
    print(f"md:   {build_combined_md(docs).relative_to(ROOT)}")
    build_anki(docs)
    build_epub(docs)


if __name__ == "__main__":
    main()
