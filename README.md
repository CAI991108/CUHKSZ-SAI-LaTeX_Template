<div align="center">

<img src="assets/sai-letterhead.png" alt="香港中文大学（深圳）· 人工智能学院" width="100%">

# SAI 通用 LaTeX 模板

**香港中文大学（深圳）人工智能学院 · 中英双语通用模板**

*中文 / English · XeLaTeX · 可复现构建 · 图 / 表 / 代码 / 引用 / 附录示例*

[![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f?style=flat-square)](LICENSE)
[![Engine: XeLaTeX](https://img.shields.io/badge/engine-XeLaTeX-008080?style=flat-square&logo=latex&logoColor=white)](#-快速开始)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-0078D4?style=flat-square)](#-快速开始)
[![Fonts](https://img.shields.io/badge/fonts-Noto%20CJK%20%E5%86%85%E7%BD%AE-c2185b?style=flat-square)](fonts/LICENSE.txt)
[![Distribution](https://img.shields.io/badge/distribution-TeX%20Live%20%7C%20MiKTeX-3D6117?style=flat-square)](https://www.tug.org/texlive/)
[![template](https://github.com/CAI991108/CUHKSZ-SAI-LaTeX_Template/actions/workflows/template.yml/badge.svg)](https://github.com/CAI991108/CUHKSZ-SAI-LaTeX_Template/actions/workflows/template.yml)
[![windows-miktex](https://github.com/CAI991108/CUHKSZ-SAI-LaTeX_Template/actions/workflows/windows-miktex.yml/badge.svg)](https://github.com/CAI991108/CUHKSZ-SAI-LaTeX_Template/actions/workflows/windows-miktex.yml)

**简体中文** · [English](README.en.md)

</div>

---

**香港中文大学（深圳）人工智能学院 (SAI)** 的中英双语 LaTeX 模板：

- `main-zh.tex`（中文）与 `main-en.tex`（英文），共享同一套
  `styles/sai-report.sty`；
- `metadata.tex`：题目、副标题、作者、学号、课程、教师、日期、logo、关键词；
- 可编译的示例报告：摘要、目录、7 个正文章节、图、表、长表、代码、引用、附录；
- 交叉引用宏、5 种表格列型、可选的拆分前置页，报告目录里不用再自己造一遍；
- 构建工具：环境安装、自动发现入口、biber、日志门禁（含未定义引用与重复词）、
  双语结构检查；
- 内置 Noto CJK 字体，干净 clone 后离线可复现。

## 快速开始

### 1 · 拿到模板

外部用户（**发布镜像**，v1.0 起）：

```bash
git clone https://github.com/CAI991108/CUHKSZ-SAI-LaTeX_Template.git
cd CUHKSZ-SAI-LaTeX_Template
```

> 公开仓库是发布镜像，发布时从源推送（见 [`PROVENANCE.md`](PROVENANCE.md)）。

### 2 · 安装 TeX 发行版

| 平台 | 命令 |
| --- | --- |
| Windows | `winget install --id MiKTeX.MiKTeX` |
| macOS | `brew install --cask mactex-no-gui` |
| Debian / Ubuntu | `sudo apt install texlive-xetex texlive-lang-chinese texlive-latex-extra texlive-fonts-extra` |
| Fedora | `sudo dnf install texlive-scheme-full` |
| Arch | `sudo pacman -S texlive-most texlive-langchinese` |

### 3 · 安装宏包与 Pygments

Windows：

```powershell
.\scripts\setup-miktex.ps1
# 或者，遇到 PowerShell 执行策略限制时：
.\scripts\setup.cmd
```

macOS / Linux：

```bash
chmod +x scripts/*.sh
./scripts/setup-texlive.sh
```

> 如果发行版已经装好 `xelatex`、`ctex`、`minted`（或 `listings` fallback）、`biblatex`、`biber`，可以跳过这一步。
> 两个脚本都是幂等的，只补缺失项。

### 4 · 编译

```bash
./scripts/build.sh --all          # macOS / Linux
.\scripts\build.ps1 -All          # Windows
```

PDF 输出到 `tmp/main-zh.pdf` 与 `tmp/main-en.pdf`。

- 默认构建全部 `main-*.tex`；`--doc main-en` 只编一份；`--clean` 先清空输出目录；
  `--outdir build` 换输出目录。
- 文档有参考文献时，脚本会在第一遍后自动运行 `biber`，再补两遍 XeLaTeX。
- 日志门禁：`errors`、`Overfull/Underfull`、`Missing character`、未定义引用/引用文献
  四项任一非零，构建返回非零。`ignored error:`（longtable 分页的已知重载报错）不计入错误。
- 文字检查：扫描英文源里的重复词（如 `the the`）。需要 `python3`，缺失时只警告、跳过。

把模板目录作为工作区打开；默认 recipe 是 `latexmk (xelatex + biber)`，输出到 `tmp/`。

## 第一次使用改哪里

| 想改什么 | 改哪里 |
| --- | --- |
| 题目、副标题、作者、学号、课程、教师、日期、logo、关键词 | [`metadata.tex`](metadata.tex)（中英分块） |
| 可选：`\SAIReportTerm`、`\SAIReportAY`、`\SAIReportType`、`\SAIReportDateLong`、`\SAIReportTitleSize` | [`metadata.tex`](metadata.tex)，默认留空 |
| 摘要 | `frontmatter/zh/abstract.tex` / `frontmatter/en/abstract.tex` |
| 正文章节 | `sections/zh/*.tex` / `sections/en/*.tex` |
| 增加或删除章节 | `main-zh.tex` / `main-en.tex` 里的 `\input` 行 |
| 表格 | `tables/zh/*.tex` / `tables/en/*.tex` |
| 代码 | `code/*.py`，在章节里用 `\inputminted` 引入 |
| 图 | `figures/`，用 `\includegraphics` 引入 |
| 参考文献 | [`references.bib`](references.bib) |
| 页面、页眉页脚、字体 | [`styles/sai-report.sty`](styles/sai-report.sty)（高级；多数人不用改） |

第一次使用时，通常只需要改 `metadata.tex` 的字段，再把 `sections/` 里的示例正文替换掉。
**不要**在 `styles/sai-report.sty` 里改题目、作者或课程——它们只属于 `metadata.tex`。

## 目录结构

```
CUHKSZ-SAI-LaTeX_Template/   # 公开镜像仓库根目录
├── main-zh.tex · main-en.tex           # 中英入口：\input 章节、打印参考文献与附录
├── metadata.tex                        # 唯一需要改的元数据文件
├── styles/sai-report.sty               # 共享样式：字体、页面、页眉页脚、标题页、表格/代码辅助
├── frontmatter/{zh,en}/abstract.tex    # 摘要与关键词
├── sections/{zh,en}/                   # 7 个正文章节 + 附录，中英同构
│   ├── 01-introduction.tex
│   ├── 02-related-work.tex
│   ├── 03-method.tex
│   ├── 04-implementation.tex
│   ├── 05-evaluation.tex
│   ├── 06-discussion.tex
│   ├── 07-conclusion.tex
│   └── appendix.tex
├── tables/{zh,en}/                     # formal table + longtable
├── code/example.py                     # 代码示例（minted / listings）
├── figures/                            # 示例图（含可重生成的 TikZ 源）
├── references.bib                      # biblatex / biber
├── docs/xelatex-notes.md               # XeLaTeX 踩坑与验证清单
├── assets/sai-letterhead.png           # 学院抬头 logo
├── fonts/                              # 内置 Noto CJK + OFL 许可全文
├── scripts/
│   ├── setup-miktex.ps1 · setup-texlive.sh    # 装宏包 + Pygments
│   ├── build.ps1 · build.sh                   # 编译 + 日志门禁 + biber
│   └── check-parity.py                        # 中英结构比对
├── .github/                            # 公开镜像 CI（template.yml、windows-miktex.yml）+ dependabot
├── .vscode/settings.json               # LaTeX Workshop recipe
├── CONTRIBUTING.md · NOTICE.md         # 发布检查清单 + 许可说明
├── .gitattributes · .gitignore · LICENSE
└── tmp/                                # 构建产物（已忽略）
```

## 中英双版如何同步

- 两个入口共享 `metadata.tex`、`styles/`、`references.bib`、`figures/` 和 `tables/`；
  语言相关的正文分别在 `sections/zh/` 与 `sections/en/`。
- 两边保持相同的 `section` / `subsection` 顺序、相同的 `\label`、相同的 `\cite`
  与 `\ref`；文字可以不同，结构必须一致。
- 提交前运行：

  ```bash
  python3 scripts/check-parity.py
  ```

  它会比对标题层级、label 顺序、cite/ref 多重集、`\secref`/`\figref`/`\tabref`/
  `\appref`/`\secsref` 用到的 key、图/表/长表数量。CI 也会跑。
- 只改一种语言时，另一边至少保留同样的结构；否则 parity 检查会失败。
- 图表编号、章节顺序与引用键在两边必须相同；不要一边加图、另一边忘了加。

## 排版约定

- **图。** 用 `figure` + `\includegraphics` + `\caption` + `\label`，并在 caption 后
  用 `\figsource{...}` 写来源。
- **交叉引用。** 用 `\secref{...}`、`\figref{...}`、`\tabref{...}`、`\appref{...}`
  与 `\secsref{...}{...}`。整句变成一个链接，措辞随语言变：英文印 “Figure 3”，
  中文印 “图 3”。手写 `Figure~\ref{...}` 仍然可用，但已经不需要。
- **表。** 普通表用 `table` + `\formaltable` + `tabularx`；结果表可以用 `booktabs`；
  跨页表用 `longtable`，用 `\endhead` 重复表头，不要给 `\endfoot` 只放一个
  `\hline`。可用列型 5 个：`Y`（占满自动换行）、`B`（3.2cm）、`N`（1.5cm），
  以及定宽的 `L{..}` / `C{..}`。
- **标题页。** 每个字段印成「标签 + 值」；`\SAIReportDateLong` 只改标题页的日期，
  不影响页脚。长标题可以用 `\\` 指定断点，用 `\SAIReportTitleSize` 调字号。
- **代码。** 默认用 `minted`，需要 `-shell-escape` 与 Pygments；构建脚本已经传好参数。
  如果环境不允许 shell-escape（例如部分 Overleaf 套餐），加载样式时加 `plaincode`，
  改用 `listings`，不需要 Pygments：`\usepackage[cjk,plaincode]{styles/sai-report}`。
  示例见 `code/example.py` 与 `sections/*/04-implementation.tex`。
- **引用。** `biblatex` numeric + `biber`；正文写 `\cite{key}`，入口里已经调用
  `\printbibliography`。
- **附录。** 在 `\appendix` 之后写 `\section{...}`；示例是“补充材料”。
- **页面。** A4，版心 170mm × 241mm，11pt；标题页 + 页眉 logo + 页脚日期/页码/课程。
- **构建产物。** `tmp/` 是临时目录，不要提交；`make clean` 或 `--clean` 会清掉。

## 样式选项

入口文件加载 `styles/sai-report` 时传选项，全部可选。

| 选项 | 作用 |
| --- | --- |
| `cjk` | 加载 ctex 与内置 Noto CJK 字体（中文文档）。 |
| `nologo` | 不印页眉信头，上边距相应缩小。 |
| `plaincode` | 用 `listings` 代替 `minted`（不需要 shell-escape 与 Pygments）。 |
| `links` | 给内部链接、引用与 URL 上色；默认隐藏边框。 |
| `splitfrontmatter` | 摘要独立成页、目录只到两级、参考文献另起一页。 |

```latex
\usepackage[cjk,splitfrontmatter,links]{styles/sai-report}
```

`splitfrontmatter` 会改变分页，所以默认关闭：为 v1.1 写的文档在显式打开之前，页码不变。

## 许可

模板代码与文档使用 MIT；内置字体的许可是独立的 SIL OFL 1.1；学院 logo 不在 MIT 范围内。
完整说明见 [`LICENSE`](LICENSE)、[`fonts/LICENSE.txt`](fonts/LICENSE.txt)、
[`NOTICE.md`](NOTICE.md) 与 [`assets/README.md`](assets/README.md)。
