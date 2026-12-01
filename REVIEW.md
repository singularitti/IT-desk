# Review instructions

These instructions are for a reviewer (most likely another AI agent) who is asked to check everything in this repository: the code, the book text, the generated web e-book, EPUB, Anki deck, images and audio. Read the whole file before starting.

## 1. What this project is

《开口就会问》 (*Ask Away*) is a self-study book that trains one skill: **asking questions in English**. The reader is a native Mandarin speaker who works on an **internal corporate IT service desk in the US**, serving employees by phone, Teams, a walk-up counter and email/tickets. Their English is fine for explaining things, but they freeze when they have to *start* a question. The book starts at the service desk and then widens to the rest of working and daily life.

- **Explanations** are in Chinese. **Every sentence meant to be spoken** (examples, dialogs, drills, flashcards, templates) is in English.
- The **English** should be natural American workplace speech.
- The **Chinese** should read like an experienced colleague talking, not like a textbook or an AI.

Output formats, all generated from the Markdown in `book/`:

| Output | Made by | Where |
|---|---|---|
| Web e-book (single HTML file, works offline, installable as a PWA) | `tools/build.py` | `ebook/index.html` + `ebook/sw.js`, `manifest.webmanifest`, icons |
| EPUB (text only) | `tools/build.py` via pandoc | `ebook/开口就会问.epub` |
| Anki deck with audio | `tools/build.py` via genanki | `ebook/kaikou.apkg` |
| Combined Markdown | `tools/build.py` | `ebook/开口就会问.md` |
| Sentence clips | `tools/audio.py` (Kokoro TTS) | `ebook/audio/clips/<id>.m4a` |
| Chapter tracks (shadowing, dialog, reply) | `tools/audio.py` | `ebook/audio/chNN-{shadow,dialog,reply}.m4a` |

The book contains 32 chapters (00–31), 10 appendices (A–J) and a preface. Run `uv run --locked tools/build.py check` for the current exercise and card counts and `uv run --locked tools/audio.py --list` for the number of recordings.

## 2. The ideas behind the content

Judge the book against these intentions. Do not argue them away; report places where the book fails to carry them out.

1. **Why questions are hard.** Many Mandarin yes/no questions keep the statement order and add 吗. Many English yes/no questions begin with an auxiliary, so the speaker chooses the opening before the rest of the sentence. Chapter 1 explains this, and it is the root idea of the whole book. Second-language research (Pienemann et al. 1988; Spada & Lightbown 1999) shows that questions are learned in stages. "Statement + rising tone" is an early stage that natives also use, so it can serve as a legitimate fallback.
2. **Make the start automatic.** A question is split into four parts: 垫话 (filler/lead-in), 开头 (opener), 正题 (content) and 收尾 (tail). Lead-ins and openers are memorised chunks, so only the content has to be built live (ch3). Chapters 4–5 contrast habits, completed events, experience up to now, and requests. The verb construction, subject and intended meaning determine the opener.
3. **Three ways to ask, plus a fallback.**
   - 直接问 (direct)
   - 委婉问 (indirect: "Can you tell me…" + statement order)
   - 句尾问 (statement + ", right?")
   - Either/or questions "Is it A or B?" are a separate, easy-to-answer form.
   - 卡壳时换个简单问法: when a question falls apart mid-sentence, step down to a simpler form instead of freezing.
4. **Service-desk method.**
   - The call flow (ch12).
   - **SCOPE IT** (Symptom, Change, Occurrence, People & places, Error, Impact, Tried), asked 从宽到窄 (broad to narrow), plus 排除法 ("Does it work if you…?") (ch13).
   - 让用户描述他看到的: ask what users see, not what they conclude (ch14).
   - Read-back and closing (ch15).
   - Four channels (ch16), difficult users (ch17), asking colleagues (ch18).
   - Seven workplace IT scenario chapters (ch19–25).
5. **Politeness and pragmatics.**
   - "Can/Could" is the default with coworkers.
   - 先问，再说原因: ask first, give the short reason after.
   - 别问得像在追责: blame-free questions.
   - No "May I know", "Kindly", "Do you understand?" or "What's your problem?".
6. **Beyond the desk** (ch26–31): meetings, small talk with follow-up questions (Huang et al. 2017), errands, calling someone else's support line, deeper questions, and a method to prepare questions for any new situation.
7. **Speaking practice first.**
   - Every chapter has 跟我读 (shadowing), 练一练 (exercises with folded answers), a dialog, 常见错误, 上班试试 (a small task for the workday) and 记忆卡片 (flashcards).
   - The web book adds tap-to-hear, a shadowing mode and 接话练习 (the user's lines play and the learner speaks Alex's line before hearing the model).
   - A 摸底录音 (baseline recording) in ch0 is repeated in ch31.
8. **Safety rule, absolute.** The agent (Alex) never asks for a password or an MFA code. Identity checks are 按公司规定, for example employee ID plus manager's name, or a callback to the directory number.

The writing rules, fixed terminology, names and Markdown syntax are in `book/STYLE.md`. That file is the standard to review against. Key points:

- **No invented method names.** The book's author was explicitly unhappy with coined, gimmicky Chinese terms (e.g. "吗搬家", "时间开关", "跑道模型", "幽灵通话"). Only the fixed terms listed in STYLE.md may be used.
- **AI-sounding Chinese.** Avoid AI/translationese patterns: repeated "不是……而是……", "让我们", "本质上", "底层逻辑", stacked parallelism, dash-heavy sentences, slogan-like summaries.
- **您 and 你.** Flashcards where Alex talks to an employee use 您; with coworkers, friends and in daily life, 你.
- **Gender.** Alex's recorded voice is female (Chinese: 她). Every user name implies a gender and the recorded voice must match it (see §5).

## 3. Repository map: source vs generated

Committed (source):

- `book/`: the manuscript. `intro.md` (preface/home page), `chapters/00–31`, `appendices/A–J`, `STYLE.md`.
- `tools/build.py`: checks the manuscript (`uv run tools/build.py check`) and builds HTML, EPUB, Anki deck and combined Markdown.
- `tools/audio.py`: voices every speakable line with Kokoro and builds the chapter tracks.
- `tools/verify.py`: validates the generated web book, audio inventory, EPUB and Anki package against the manuscript.
- `tools/template.html`: the web e-book shell (CSS + JS).
- `tools/static/`: the app icon (`icon.svg`), the EPUB cover (`cover.svg`), PWA manifest, service worker, EPUB CSS. PNG versions are not committed: `build.py` renders `ebook/icon-192.png`, `ebook/icon-512.png` and the EPUB cover PNG from the SVGs with resvg (the `resvg-py` package), using the system's fonts.
- `.github/workflows/pages.yml`: CI that runs both scripts, uploads the EPUB and Anki deck as an artifact, and deploys `ebook/` to GitHub Pages.
- `.python-version`, `pyproject.toml`, `uv.lock`: interpreter and locked dependencies, managed by uv.
- `README.md`, `REVIEW.md`, `LICENSE`.

Never committed (generated or downloaded; all reproducible):

- `ebook/`: all outputs.
- `.cache/kokoro/`: the Kokoro model files (~350 MB).
- `.cache/kokoro-wav/`: one WAV per voiced sentence, a speed-up cache.
- `.venv/`: the uv environment.

The two reference books the author supplied are copyrighted PDFs in `~/Downloads/temp/`. They must never be copied into the repository. You may read them to check that the book does not reproduce their text:
- Wallwork, *Telephone and Helpdesk Skills*
- Halsey, *The IT Support Handbook*

## 4. Rules for your environment

The author is careful about their machine. Follow these strictly.

- **Stay inside the repository.** Do not install system software (no Homebrew, no pip, no global npm) and do not change anything outside the current repository checkout. The only exception is uv's own cache, which uv manages.
- **Python:** use `uv` only. `uv run …` uses the project environment in `.venv/`, using the interpreter pinned by `.python-version`. Do not use `/usr/bin/python3`, and do not create other environments.
  - A tool you need only for reviewing (e.g. a speech-to-text model) is a large download. Ask the author first. If approved, use a throwaway uv environment, e.g. `uv run --with <package> …`, and do not add it to `pyproject.toml` unless asked.
- **Already installed by the author, not by this project:**
  - `uv`
  - `pandoc` (EPUB)
  - System fonts for the cover text: PingFang SC on macOS; CI installs `fonts-noto-cjk`.
  - `ffmpeg` (Linux/CI encoding; also available on this Mac)
  - macOS tools: `afconvert`, `afinfo`
  - `node` (handy for `node --check` on the page JavaScript)
- **Downloads the commands make by themselves:**
  - `uv run` installs the locked PyPI packages into `.venv/`.
  - `tools/audio.py` downloads `kokoro-v1.0.onnx` and `voices-v1.0.bin` from the kokoro-onnx GitHub release into `.cache/kokoro/` the first time.
- **Rebuilding generated editions**
  - Start in a fresh source checkout to test a cold build. Keep completed audit reports, transcripts and their input manifests when clearing build caches.
  - Rebuild with `uv run --locked tools/audio.py`, then `uv run --locked tools/build.py`. Run `uv run --locked tools/audio.py --list` to count missing sentence recordings before a local build.
- **Git.** Do not commit generated files, do not push, and do not change git history. Only commit if the author asks.
- **Default mode is report-only.** Do not edit files unless the author asks you to fix things. If you are asked to fix:
  - follow `book/STYLE.md`;
  - run `uv run tools/build.py check` (it must end with `warnings=0`);
  - run `uv run tools/audio.py` if any spoken English changed;
  - run `uv run --locked tools/build.py` and `uv run --locked tools/verify.py`.

## 5. What to check

### 5.1 Code

- **`tools/build.py`**
  - Parsing: 🔊 lines, dialog turns (`> **Agent:**` / `> **User (Name):**`), flashcard tables, headings.
  - The `check()` rules.
  - HTML rendering: dialogs, `<details markdown="1">`, table wrapping.
  - The EPUB preprocessing: parts as level-1 headings, chapters demoted, dialog turns split into paragraphs, speaker names shown.
  - The Anki model: two card templates, audio fields with a fallback to Anki's `{{tts}}`, stable GUIDs.
- **Audio and page text.** Inspect the speech elements produced by `SpeechMarkup` and `speech_lines()`. Every tappable example and dialog turn has its spoken form in `data-say`. With a full audio build it also has an exact `data-clip` for that text, punctuation and voice. Check that incorrect English in silent table columns and inline code has no play control.
  - Run `uv run --locked tools/verify.py` to check all clip references and Anki media.
  - Check that a declarative question and the same words spoken as a statement still point to distinct recordings.
- **Voices.** `user_voice()` must give every dialog a voice that matches the speaker's gender, using `FEMALE_NAMES` and `MALE_NAMES`. Verify every dialog (snippet below).
- **`tools/audio.py`**
  - Caching by clip id.
  - Stale clips are removed.
  - The track timing: shadowing pause = 1.2 × sentence + 1 s; reply track = beep, then a pause of 1.3 × the line + 1.5 s, then the model line.
  - The `afconvert`/`ffmpeg` branches.
  - Temporary files are cleaned up.
- **`tools/template.html`**
  - Routing and saved reading position.
  - Search.
  - Tap-to-hear with natural clips, and the fallback to `speechSynthesis` on `file://` or when a clip is missing.
  - Shadowing mode, dialog playback, reply practice: pause, next and stop must all work and leave no audio playing.
  - Settings persistence (`localStorage` wrapped in try/catch).
  - Dark mode; phone layout at 375 px with no horizontal scroll and wide tables stacked as cards.
  - Prev/next buttons aligned with the text column on wide screens.
  - Accessibility basics (labels, focus, contrast).
- **`tools/static/sw.js`**
  - Network first with a cache fallback.
  - Range requests skipped.
  - Only 200 responses cached.
- **`.github/workflows/pages.yml`**
  - Action versions.
  - Permissions.
  - The WAV cache follows the set of spoken clip IDs. The encoded audio cache also tracks the chapter playlists, encoder and production code. An exact encoded-audio hit skips generation and still runs the complete-edition verifier.
  - Check the runner's FFmpeg, Pandoc and CJK font dependencies and test its supported EPUB split option.
  - The artifact upload.
  - The Pages deploy.

  Check the workflow history for the revision under review. A local build and a deployment of an earlier revision are separate results.

### 5.2 Book text

Check every chapter and appendix.

- **English correctness and naturalness**
  - US workplace register.
  - No British forms where American is intended: "dead battery" not "flat", "check the box" not "tick", "Ma'am" not "Madam".
  - Deliberately wrong examples live in 常见错误, in table columns headed 错误 / 直译 / 别这么问 / 追责 / 需要判断, and in exercise prompts. Only flag them if the corrected version beside them is wrong.
- **Claims about English**
  - Inverted questions are already questions; only declarative questions depend on the rising tone.
  - Rising wh-questions can sound friendly; a stressed, high wh-word is an echo question.
  - Answers to negative questions follow the facts.
  - Indirect questions take statement order.
  - Subject questions take no *do* ("What did happen?" is emphatic, not neutral).
  - Did vs have, especially in American usage.
- **IT accuracy**
  - Windows 11 UI.
  - Classic vs new Outlook ("Work Offline" exists only in classic).
  - New Teams menus.
  - Microsoft Authenticator number matching: a stray push cannot be approved by just tapping.
  - Quick Assist.
  - OneDrive and SharePoint behaviour.
  - Remote lock and wipe.
  - Phishing response: sign out sessions, user changes the password themselves, report the email.
- **Security**
  - No model line ever asks for a password or a code.
  - No advice tells users to do something unsafe.
- **Chinese**
  - Natural phrasing and no invented method names (see STYLE.md).
  - Chinese glosses match the English exactly.
  - 您/你 used consistently.
  - 他/她 match the person; Alex is 她.
- **Exercises**
  - Every folded answer answers its exercise.
  - Numbering and option lists agree.
- **Cross-references**
  - Every "第 N 章" and "附录 X" points to a chapter or appendix that covers that topic.
  - Ch31 repeats ch0's ten baseline prompts and ch2's rubric word for word.
- **Flashcards**
  - The Chinese column matches the English.
  - Column 3 is a plausible reply to that exact question.
- **References in appendix J**
  - Authors, titles, years, journals.
  - The book must not copy text from the two reference books.

### 5.3 Audio

You may not be able to listen directly. Use what you can:

- `afinfo` or `ffprobe` for durations and formats.
- Comparing clip lists against the text.
- If the author approves, a speech-to-text model in a throwaway uv environment, to check that clips say what the text says, especially IT terms, numbers and spellings.

Check:

- Every dialog's user voice has the gender of the user's name, and Alex is always `af_heart`.
- Names that are spoken in the audio match the text.
- Clips exist for all 🔊 lines, dialog turns and English flashcard cells.
- The chapter tracks have sensible lengths and pauses.
- Mispronounced or garbled items: ticket numbers like INC0012345, email addresses, "Wi-Fi", "SharePoint", "Authenticator", spelled letters, URLs like neverssl.com.
- Known limitation, not a bug: TTS intonation can be flat on declarative questions, and the book says so (ch2, ch10).

### 5.4 Images and generated documents

- **Icon and cover:**
  - `tools/static/icon.svg` should read clearly at 32–96 px: a question bubble with a reply bubble behind it.
  - `tools/static/cover.svg` (1600×2400) shows an IT service desk workstation (ticket queue, chat, headset, keyboard, mug). No text may overflow its shape. Render it with `uv run python -c "import resvg_py; open('cover.png','wb').write(bytes(resvg_py.svg_to_bytes(svg_path='tools/static/cover.svg', width=800)))"` and look at it; delete the PNG afterwards.
  - The cover depends on system fonts, so it looks slightly different on Linux CI (Noto) than on macOS (PingFang, Avenir Next).
- **Web book:** check `ebook/index.html` in a narrow and a wide viewport, light and dark. Serve it with `uv run python -m http.server --directory ebook` so the clips work.
- **EPUB:**
  - Unzip and check `nav.xhtml` (preface, 5 parts, 32 chapters, appendices).
  - The XHTML must be well formed (`xmllint --noout`).
  - Tables, dialogs and `<details>` must render.
  - If the author agrees, run `epubcheck` in a throwaway environment.
- **Anki deck:**
  - It is a zip containing `collection.anki2` (SQLite) and a `media` map.
  - Check note count, fields, that audio filenames exist, and that both card templates generate as intended (the "看回答，想问句" card only exists when column 3 is filled).

Useful snippet, a voice and gender audit of all dialogs:

```bash
uv run python - <<'EOF'
import sys; sys.path.insert(0, "tools")
import build
for d in build.load_book():
    for n, dl in enumerate(d.dialogs):
        who = build.dialog_user(dl)
        print(d.key, n + 1, who, build.user_voice(d.key, n, who))
EOF
```

## 6. Decisions already made (do not reopen them)

- **Voice.** Kokoro-82M runs locally. The agent voice is `af_heart` (American female). User voices are drawn from American and British voices only, so there are no Australian, Indian or Irish accents. Clips are AAC at 32 kbps.
- **Fixed characters and setting.** Alex is the agent and the company is Brightline, on Windows 11 and Microsoft 365. Employee IDs look like "40-28-17" and tickets like INC0012345.
- **What is committed.** `ebook/` is not committed; GitHub Pages builds it in CI. The EPUB is not committed; CI uploads it as an artifact.
- **Intentional choices:**
  - In ch27, the male speaker Ryan says "My husband…". This is intended and already recorded.
  - Chinese full stops after quoted English sentences are left as they are.
  - The four-part model, the three ways of asking, SCOPE IT, and the 32-chapter structure stay.

## 7. Known open items

- An uncached CI run synthesizes the full book. Consult the status of the matching commit for the build and deployment results.
- The repository is private. GitHub Pages on a private repo needs a paid plan, and the published site is public.
- `.git` still holds unreachable objects from an earlier local commit that included generated files. They were never pushed. `git gc` would reclaim the space, but only with the author's consent.

## 8. How to report

Group findings by area (code, English, Chinese, IT accuracy, security, exercises and cross-references, audio, generated files). Within each group, put the most important first. For every finding give:

1. `file:line`, or the clip id / output file.
2. Severity: **error** (wrong, misleading or unsafe), **issue** (unnatural, inconsistent, likely to confuse), or **nit**.
3. The evidence: quote the text, or show the command and its output.
4. A concrete fix: replacement text or a code change.

Separate what you verified from what you suspect. End with a short overall judgement and the three most important fixes.
