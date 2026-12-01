# 开口就会问 · Ask Away

一本专门练"英语提问"的书：从 IT 服务台开始，一直练到工作和生活中的各种场合。讲解用中文，所有能说出口的句子都用英文。

- 32 章正文 + 10 个附录
- 网页版电子书：点任何一句英文就能听发音，有跟读模式和接话练习，手机、电脑都能看，断网也能用
- Anki 卡组：看中文说问句，看回答想问句
- 跟读音频（m4a）：每章有跟读版、对话版、接话版

仓库里只放书稿和生成工具。网页版、EPUB、Anki 卡组和音频都能用下面两条命令重新生成，所以不提交；部署到 GitHub Pages 时，由 GitHub Actions 自动生成。

## 生成

需要：

- [uv](https://docs.astral.sh/uv/)。Python 包由 `pyproject.toml` 和 `uv.lock` 管理，要求 Python 3.14，uv 会用你已经装好的那个。第一次运行 `uv run` 时，uv 会自动在仓库里建一个 `.venv/` 并装好依赖（也可以先手动运行 `uv sync`）。
- [pandoc](https://pandoc.org/)，用来生成 EPUB。没有 pandoc 时会跳过这一步。
- macOS 自带的 `afconvert`，或者 `ffmpeg`，用来把录音转成 m4a。

```bash
uv run tools/audio.py
```

```bash
uv run tools/build.py
```

- 第一条用本地的 Kokoro 语音模型生成录音，放在 `ebook/audio/`。macOS 上用系统自带的 `afconvert` 转成 m4a，其他系统用 `ffmpeg`。第一次全部生成大约要 20 分钟；以后改了书稿再跑，只会重新生成改动过的句子。
- 第二条检查书稿格式，然后生成 `ebook/index.html`（网页版）、`ebook/开口就会问.epub`（EPUB）、`ebook/kaikou.apkg`（Anki 卡组）和 `ebook/开口就会问.md`（全书合在一起的 Markdown）。没有先跑第一条也能用，只是网页版会改用设备自带的语音，卡组里也没有录音。
- 只想检查格式：`uv run tools/build.py check`。

## 怎么读

**网页版（推荐）**

- 部署到 GitHub Pages 以后（见下文），用手机或电脑的浏览器打开网址。在手机浏览器的菜单里选"添加到主屏幕"，就能像 App 一样用，离线也能看。
- 在本机看：生成以后直接打开 `ebook/index.html`。这是一个单独的文件，书的全部文字都在里面。不过直接打开本地文件时听不到预先生成的录音，会改用设备自带的语音；想听录音，在仓库根目录运行 `uv run python -m http.server --directory ebook`，再打开 http://localhost:8000。

**朗读**：网页版播放的是预先生成的自然语音（开源语音模型 [Kokoro](https://github.com/hexgrad/kokoro)）。个别句子没有录音时，会改用设备自带的语音。Android 可以在"设置 → 系统 → 语言 → 文字转语音"里下载更多英语语音；Windows 上用 Edge 浏览器打开，能用到更自然的在线语音。

**Anki**：`kaikou.apkg` 是 [Anki](https://apps.ankiweb.net/)（一款免费的记忆卡片软件）的卡组文件。Windows、macOS 上装 Anki 桌面版，双击这个文件就能导入；Android 上装 AnkiDroid，在应用里选"导入"，再选这个文件。卡片带着同样的自然语音录音。

**EPUB**：`开口就会问.epub` 可以用任何电子书阅读器打开，比如 Android 上的 Google Play 图书、Moon+ Reader，Windows 上的 Calibre 或 Thorium。EPUB 里只有文字，没有点读、跟读和接话练习；练习答案放在可以展开的框里，有的阅读器会直接显示出来。

**音频**：`ebook/audio/` 里是每章的 m4a 音频（跟读版、对话版、接话版），网页版每章开头也有下载按钮；`ebook/audio/clips/` 是网页版和 Anki 用的单句录音。

## 部署到 GitHub Pages

推送到 GitHub 后：

1. 打开仓库的 Settings → Pages，把 Source 选成 "GitHub Actions"。
2. 之后每次 `book/` 或 `tools/` 有变化并推送到 `main`，`.github/workflows/pages.yml` 都会重新生成录音、网页版、EPUB 和 Anki 卡组，然后发布网页版。第一次大约要一个小时，因为要录全部句子；模型和录过的句子会被缓存，以后只录改动过的部分。
3. EPUB 和 Anki 卡组还会作为构建产物（artifact）上传：在仓库的 Actions 页面点开某一次运行，最下面的 Artifacts 里有 `kaikou-epub-and-anki`，下载解压就是这两个文件。也可以在 Actions 页面手动运行这个 workflow。

注意：私有仓库要开 GitHub Pages，需要 GitHub Pro 等付费方案，而且网站本身是公开的，任何拿到网址的人都能看。

## 下载了什么，怎么删

生成过程中会下载这些东西，都可以随时删除，删了以后再跑一遍命令就会重新下载：

| 内容 | 位置 | 怎么删 |
|---|---|---|
| Kokoro 模型文件（约 350 MB） | 仓库里的 `.cache/kokoro/` | 删除 `.cache/` 文件夹 |
| 录过的句子（wav，约 430 MB，用来加快下次生成） | 仓库里的 `.cache/kokoro-wav/` | 同上 |
| 生成结果 | 仓库里的 `ebook/` | 删除 `ebook/` 文件夹 |
| Python 包：`markdown`、`genanki`，以及 `kokoro-onnx`、`onnxruntime`、`numpy` 等（完整列表见 `uv.lock`） | 仓库里的 `.venv/`，下载的安装包另存在 uv 的缓存里（`uv cache dir` 可以查看位置） | 删除 `.venv/`；缓存用 `uv cache prune` 清掉不再用的部分 |

`.cache/`、`.venv/` 和 `ebook/` 都在 `.gitignore` 里，不会提交。pandoc、ffmpeg 不是这个项目装的，不用删。

## 目录结构

```
book/
  intro.md          前言（网页版首页）
  chapters/         正文，00–31
  appendices/       附录，A–J
  STYLE.md          写作约定
pyproject.toml      Python 依赖（由 uv 管理，版本锁定在 uv.lock）
REVIEW.md           给审核者（人或 AI）的说明
tools/
  build.py          检查书稿，生成网页版、EPUB、Anki 卡组和合并的 Markdown
  audio.py          用 Kokoro 生成录音
  template.html     网页版的外壳
  static/           图标（icon.svg）、EPUB 封面（cover.svg）、manifest、service worker、EPUB 样式
                    PNG 图标和封面图在生成时用 resvg 从 SVG 渲染，不提交
```

## 参考

录音用的是 Kokoro-82M 语音模型（Apache-2.0 许可）。

本书借鉴了 Adrian Wallwork 的 *Telephone and Helpdesk Skills*（Springer, 2014）和 Mike Halsey 的 *The IT Support Handbook*（Apress, 2024）中的方法，以及几项二语习得和社会心理学研究，详见附录 J。书中所有对话、例句和练习都是新写的。仓库里不包含这两本书的任何内容。
