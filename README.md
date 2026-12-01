# 开口就会问 · Ask Away

一本专门练"英语提问"的书：从 IT 服务台开始，一直练到工作和生活中的各种场合。讲解用中文，所有能说出口的句子都用英文。

- 32 章正文 + 10 个附录
- 网页版电子书：点击带朗读标记的例句、表格或对话就能听发音，有跟读和接话练习，手机、电脑都能看
- Anki 卡组：看中文说问句，看回答想问句
- 跟读音频（m4a）：每章有跟读版、对话版、接话版

仓库里只放书稿和生成工具。网页版、EPUB、Anki 卡组和音频都能用下面两条命令重新生成，所以不提交；部署到 GitHub Pages 时，由 GitHub Actions 自动生成。

## 生成

从一份只有书稿和工具的源码开始，准备以下工具。

- uv。项目在 `.python-version` 指定 Python 版本，在 `uv.lock` 锁定 Python 包。uv 会按需下载解释器并在项目中建立 `.venv/`。 [uv 安装说明](https://docs.astral.sh/uv/getting-started/installation/)
- Pandoc 和可显示简体中文的字体，用来生成 EPUB 和封面。macOS 可以使用系统自带的苹方。 [Pandoc 安装说明](https://pandoc.org/installing.html)
- macOS 自带的 `afconvert`，或 Linux 的 `ffmpeg`。第一次构建需要联网下载语音模型，推荐备好 `curl`。Ubuntu 24.04 的系统依赖为 `curl ffmpeg pandoc fonts-noto-cjk`。

```bash
uv sync --locked
uv run --locked tools/audio.py
uv run --locked tools/build.py
uv run --locked tools/verify.py
```

- `audio.py` 用本地 Kokoro 模型生成单句录音和章节音轨，放在 `ebook/audio/`。第一次需要合成全书。以后修改书稿，可以复用发音和声音都没有变化的句子。
- `build.py` 检查书稿，然后生成 `ebook/index.html`、`ebook/开口就会问.epub`、`ebook/kaikou.apkg` 和 `ebook/开口就会问.md`。单独生成文字版时可以先跑这个脚本，网页和卡组会使用可用的设备语音。没有 Pandoc 时会跳过 EPUB。
- `verify.py` 检查全套成品，包括网页中的录音链接、章节音轨清单、EPUB 目录和练习答案，以及 Anki 数据库和随卡嵌入的录音。只检查书稿可以运行 `uv run --locked tools/build.py check`。

## 怎么读

**网页版（推荐）**

- 部署到 GitHub Pages 后，手机或电脑打开一次网页并完成缓存，就能离线阅读正文。手机还可以添加到主屏幕。出门前想完整听某章，可以先下载该章的 m4a。
- 在本机直接打开 `ebook/index.html` 可以阅读全书并使用设备语音。要听配套录音，在仓库根目录运行 `uv run --locked python -m http.server --bind localhost --directory ebook`，再在浏览器打开本机书页。 [本机书页](http://localhost:8000)

**朗读**：网页版播放的是预先生成的自然语音（开源语音模型 [Kokoro](https://github.com/hexgrad/kokoro)）。个别句子没有录音时，会改用设备自带的语音。Android 可以在"设置 → 系统 → 语言 → 文字转语音"里下载更多英语语音；Windows 上用 Edge 浏览器打开，能用到更自然的在线语音。

**Anki**：`kaikou.apkg` 是 [Anki](https://apps.ankiweb.net/)（一款免费的记忆卡片软件）的卡组文件。Windows、macOS 上装 Anki 桌面版，双击这个文件就能导入；Android 上装 AnkiDroid，在应用里选"导入"，再选这个文件。卡片带着同样的自然语音录音。

**EPUB**：`开口就会问.epub` 可以用任何电子书阅读器打开，比如 Android 上的 Google Play 图书、Moon+ Reader，Windows 上的 Calibre 或 Thorium。EPUB 里只有文字，没有点读、跟读和接话练习；练习答案放在可以展开的框里，有的阅读器会直接显示出来。

**音频**：`ebook/audio/` 里是每章的 m4a 音频（跟读版、对话版、接话版），网页版每章开头也有下载按钮；`ebook/audio/clips/` 是网页版和 Anki 用的单句录音。

## 部署到 GitHub Pages

推送到 GitHub 后：

1. 打开仓库的 Settings → Pages，把 Source 选成 "GitHub Actions"。
2. 书稿、生成工具、锁文件、Python 版本或工作流的修改推送到 `main` 后，工作流会生成并校验全套成品。CI 按朗读文本和声音复用单句 WAV，只有缺少的句子需要合成。读音、章节播放顺序及制作工具都相同时，还会直接复用已编码的音频。两层缓存均不可用时，工作流会从头生成。
3. EPUB 和 Anki 卡组还会作为构建产物（artifact）上传：在仓库的 Actions 页面点开某一次运行，最下面的 Artifacts 里有 `kaikou-epub-and-anki`，下载解压就是这两个文件。也可以在 Actions 页面手动运行这个 workflow。

私有仓库使用 Pages 需要支持该功能的方案。发布前请在仓库设置中确认网站的访问范围。 [GitHub Pages 说明](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages)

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
  verify.py         核对网页版、音频、EPUB 和 Anki 成品
  template.html     网页版的外壳
  static/           图标（icon.svg）、EPUB 封面（cover.svg）、manifest、service worker、EPUB 样式
                    PNG 图标和封面图在生成时用 resvg 从 SVG 渲染，不提交
```

## 参考

录音用的是 Kokoro-82M 语音模型（Apache-2.0 许可）。

本书借鉴了 Adrian Wallwork 的 *Telephone and Helpdesk Skills*（Springer, 2014）和 Mike Halsey 的 *The IT Support Handbook*（Apress, 2024）中的方法，以及几项二语习得和社会心理学研究，详见附录 J。书中所有对话、例句和练习都是新写的。仓库里不包含这两本书的任何内容。
