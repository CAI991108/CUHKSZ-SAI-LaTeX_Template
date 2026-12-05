<div align="center">

<img src="assets/sai-letterhead.png" alt="CUHK-Shenzhen · School of Artificial Intelligence" width="100%">

# SAI LaTeX Template

**CUHK-Shenzhen School of Artificial Intelligence · bilingual LaTeX template**

*中文 / English · XeLaTeX · reproducible build · figure / table / code / citation / appendix examples*

[![License: MIT](https://img.shields.io/badge/License-MIT-2ea44f?style=flat-square)](LICENSE)
[![Engine: XeLaTeX](https://img.shields.io/badge/engine-XeLaTeX-008080?style=flat-square&logo=latex&logoColor=white)](#-quick-start)
[![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-0078D4?style=flat-square)](#-quick-start)
[![Fonts](https://img.shields.io/badge/fonts-Noto%20CJK%20vendored-c2185b?style=flat-square)](fonts/LICENSE.txt)
[![Distribution](https://img.shields.io/badge/distribution-TeX%20Live%20%7C%20MiKTeX-3D6117?style=flat-square)](https://www.tug.org/texlive/)
[![template](https://github.com/CAI991108/CUHKSZ-SAI-LaTeX_Template/actions/workflows/template.yml/badge.svg)](https://github.com/CAI991108/CUHKSZ-SAI-LaTeX_Template/actions/workflows/template.yml)
[![windows-miktex](https://github.com/CAI991108/CUHKSZ-SAI-LaTeX_Template/actions/workflows/windows-miktex.yml/badge.svg)](https://github.com/CAI991108/CUHKSZ-SAI-LaTeX_Template/actions/workflows/windows-miktex.yml)

[简体中文](README.md) · **English**

</div>

---

A bilingual LaTeX template for **CUHK-Shenzhen School of Artificial Intelligence (SAI)**:

- `main-zh.tex` (Chinese) and `main-en.tex` (English), sharing `styles/sai-report.sty`;
- `metadata.tex`: title, subtitle, author, student ID, course, instructor, date, logo and keywords;
- a compilable example report: abstract, table of contents, seven sections, figure, tables, long table, code, citations and appendix;
- cross-reference macros, five table column types and an optional split front matter, so a report
  does not have to rebuild them in its own directory;
- build tooling: environment setup, entry-point discovery, biber, log gate (including undefined
  references and duplicated words) and bilingual parity check;
- vendored Noto CJK fonts, so a clean clone builds offline.

## Quick start

### 1 · Get the template

External users (**release mirror**, v1.0+):

```bash
git clone https://github.com/CAI991108/CUHKSZ-SAI-LaTeX_Template.git
cd CUHKSZ-SAI-LaTeX_Template
```

> The public repository is a release mirror; releases are pushed from the source
> (see [`PROVENANCE.md`](PROVENANCE.md)).

### 2 · Install a TeX distribution

| Platform | Command |
| --- | --- |
| Windows | `winget install --id MiKTeX.MiKTeX` |
| macOS | `brew install --cask mactex-no-gui` |
| Debian / Ubuntu | `sudo apt install texlive-xetex texlive-lang-chinese texlive-latex-extra texlive-fonts-extra` |
| Fedora | `sudo dnf install texlive-scheme-full` |
| Arch | `sudo pacman -S texlive-most texlive-langchinese` |

### 3 · Install packages and Pygments

Windows:

```powershell
.\scripts\setup-miktex.ps1
# or, when the execution policy blocks .ps1 files:
.\scripts\setup.cmd
```

macOS / Linux:

```bash
chmod +x scripts/*.sh
./scripts/setup-texlive.sh
```

> Skip this step if your distribution already has `xelatex`, `ctex`, `minted` (or the
> `listings` fallback), `biblatex` and `biber`. Both scripts are idempotent and only add
> what is missing.

### 4 · Build

```bash
./scripts/build.sh --all          # macOS / Linux
.\scripts\build.ps1 -All          # Windows
```

The PDFs are written to `tmp/main-zh.pdf` and `tmp/main-en.pdf`.

- The default builds every `main-*.tex`; `--doc main-en` builds one; `--clean` empties
  the output directory first; `--outdir build` writes elsewhere.
- When a document has a bibliography, the script runs `biber` after the first pass and
  then adds two XeLaTeX passes.
- Log gate: any non-zero count of errors, `Overfull`/`Underfull` boxes,
  `Missing character` or undefined references/citations fails the build.
  `ignored error:` lines (the known longtable page-split recovery message) are excluded.
- Text check: the English sources are scanned for words that were accidentally doubled
  (`the the`). The check needs `python3` and is skipped, with a warning, when it is missing.

Open the template directory as the workspace; the default recipe is
`latexmk (xelatex + biber)` and writes to `tmp/`.

## What to edit first

| Change | File |
| --- | --- |
| Title, subtitle, author, student ID, course, instructor, date, logo, keywords | [`metadata.tex`](metadata.tex) (ZH/EN blocks) |
| Optional: `\SAIReportTerm`, `\SAIReportAY`, `\SAIReportType`, `\SAIReportDateLong`, `\SAIReportTitleSize` | [`metadata.tex`](metadata.tex); empty by default |
| Abstract | `frontmatter/zh/abstract.tex` / `frontmatter/en/abstract.tex` |
| Section prose | `sections/zh/*.tex` / `sections/en/*.tex` |
| Add or remove sections | the `\input` lines in `main-zh.tex` / `main-en.tex` |
| Tables | `tables/zh/*.tex` / `tables/en/*.tex` |
| Code | `code/*.py`, included with `\inputminted` |
| Figures | `figures/`, included with `\includegraphics` |
| References | [`references.bib`](references.bib) |
| Page, header, footer, fonts | [`styles/sai-report.sty`](styles/sai-report.sty) (advanced; most reports never touch it) |

For a first report, usually only the fields in `metadata.tex` and the example prose in
`sections/` need to change. **Do not** edit the title, author or course inside
`styles/sai-report.sty`; those belong to `metadata.tex`.

## Directory layout

```
CUHKSZ-SAI-LaTeX_Template/   # repository root in the public mirror
├── main-zh.tex · main-en.tex           # ZH/EN entry points: \input sections, bibliography, appendix
├── metadata.tex                        # the one metadata file to edit
├── styles/sai-report.sty               # shared style: fonts, page, header/footer, title page, table/code helpers
├── frontmatter/{zh,en}/abstract.tex    # abstract and keywords
├── sections/{zh,en}/                   # seven sections + appendix, structurally identical
│   ├── 01-introduction.tex
│   ├── 02-related-work.tex
│   ├── 03-method.tex
│   ├── 04-implementation.tex
│   ├── 05-evaluation.tex
│   ├── 06-discussion.tex
│   ├── 07-conclusion.tex
│   └── appendix.tex
├── tables/{zh,en}/                     # formal table + longtable
├── code/example.py                     # code example (minted / listings)
├── figures/                            # example figure (with regenerable TikZ source)
├── references.bib                      # biblatex / biber
├── docs/xelatex-notes.md               # XeLaTeX pitfalls and verification checklist
├── assets/sai-letterhead.png           # SAI letterhead
├── fonts/                              # vendored Noto CJK + the OFL licence
├── scripts/
│   ├── setup-miktex.ps1 · setup-texlive.sh    # packages + Pygments
│   ├── build.ps1 · build.sh                   # build + log gate + biber
│   └── check-parity.py                        # ZH/EN structural comparison
├── .github/                            # public-mirror CI (template.yml, windows-miktex.yml) + dependabot
├── .vscode/settings.json               # LaTeX Workshop recipe
├── CONTRIBUTING.md · NOTICE.md         # release checklist + licence notices
├── .gitattributes · .gitignore · LICENSE
└── tmp/                                # build output (ignored)
```

## Keeping the two languages in sync

- The two entry points share `metadata.tex`, `styles/`, `references.bib`, `figures/`
  and `tables/`; language-specific prose lives in `sections/zh/` and `sections/en/`.
- Keep the same `section` / `subsection` order, the same `\label` keys and the same
  `\cite` / `\ref` keys on both sides. The prose may differ; the structure must not.
- Before committing, run:

  ```bash
  python3 scripts/check-parity.py
  ```

  It compares heading levels, label order, the cite/ref multisets, the keys used by
  `\secref`/`\figref`/`\tabref`/`\appref`/`\secsref`, and the number of figures,
  tables and longtables. CI runs it too.
- If you change one language first, keep the other side structurally complete;
  otherwise the parity check fails.
- Figure/table numbers, section order and citation keys must match in both languages.

## Typography conventions

- **Figures.** Use `figure` + `\includegraphics` + `\caption` + `\label`, then
  `\figsource{...}` after the caption.
- **Cross-references.** Use `\secref{...}`, `\figref{...}`, `\tabref{...}`,
  `\appref{...}` and `\secsref{...}{...}`. The whole phrase becomes one link, and the
  wording follows the language: "Figure 3" in English, "图 3" in Chinese. Writing
  `Figure~\ref{...}` by hand still works but is no longer needed.
- **Tables.** Use `table` + `\formaltable` + `tabularx` for formal tables;
  `booktabs` for results; `longtable` with `\endhead` for tables that break across
  pages. Do not put only an `\hline` in `\endfoot`. Five column types are available:
  `Y` (wraps to fill), `B` (3.2 cm), `N` (1.5 cm) and the fixed-width `L{..}` /
  `C{..}`.
- **Title page.** Each field is printed as a label and a value; `\SAIReportDateLong`
  overrides the date shown there without touching the footer. A long title can be broken
  with `\\` and scaled with `\SAIReportTitleSize`.
- **Code.** The default is `minted`, which needs `-shell-escape` and Pygments; the build
  scripts handle both. If the environment blocks shell-escape (some Overleaf plans), add
  `plaincode` to the style options: `\usepackage[plaincode]{styles/sai-report}`; code
  blocks then use `listings` and Pygments is not needed. See `code/example.py` and
  `sections/*/04-implementation.tex`.
- **Citations.** `biblatex` numeric + `biber`; write `\cite{key}`; the entry points call
  `\printbibliography`.
- **Appendix.** Use `\section{...}` after `\appendix`; the example is "Supplementary
  Material".
- **Page.** A4, 170mm × 241mm text block, 11pt; title page + header logo + footer with
  date, page number and course.
- **Build output.** `tmp/` is disposable; do not commit it. `make clean` or `--clean`
  empties it.

## Style options

The entry points load `styles/sai-report` with options; all are optional.

| Option | Effect |
| --- | --- |
| `cjk` | Load ctex and the vendored Noto CJK fonts (Chinese documents). |
| `nologo` | Suppress the letterhead; the top margin shrinks. |
| `plaincode` | Use `listings` instead of `minted` (no shell-escape, no Pygments). |
| `links` | Colour internal, citation and url links. The default hides borders. |
| `splitfrontmatter` | Abstract on its own page, contents limited to two levels, bibliography on a new page. |

```latex
\usepackage[cjk,splitfrontmatter,links]{styles/sai-report}
```

`splitfrontmatter` changes pagination, so it is off by default: a document written for
v1.1 keeps its page numbers until you opt in.

## Licence

The template code and documentation are MIT; the vendored fonts are under SIL OFL 1.1;
the SAI letterhead is outside the MIT grant. See [`LICENSE`](LICENSE),
[`fonts/LICENSE.txt`](fonts/LICENSE.txt), [`NOTICE.md`](NOTICE.md) and
[`assets/README.md`](assets/README.md).
