#!/usr/bin/env python3
"""Check the English prose for words that were accidentally doubled.

The LaTeX log gate catches layout problems, not language problems: a bulk
substitution once replaced "w" with "h" throughout a section, and the build
still reported 0 errors, 0 boxes, 0 missing characters.  This check covers the
cheapest half of that gap - a word repeated in a row ("the the", "is is").

Only Latin-script sources are scanned: Chinese prose has no word boundaries,
so a repetition rule would misfire there.

Usage:
    python3 scripts/check-text.py

Exits non-zero and prints "path:line: word word" for every finding.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LANG_DIRS = ("sections", "tables", "frontmatter")

# Words that may legitimately repeat in formal English.
ALLOWED = {("had", "had")}

WORD = r"[A-Za-z][A-Za-z'\-]*"


def strip_latex(line: str) -> str:
    """Drop comments, inline maths and control-sequence names from one line."""
    line = re.sub(r"(?<!\\)%.*$", "", line)
    line = re.sub(r"\$[^$]*\$", " ", line)
    line = re.sub(r"\\[A-Za-z@]+\*?", " ", line)
    line = re.sub(r"\\[^A-Za-z]", " ", line)
    return line


def scan(path: Path) -> list[tuple[int, str, str]]:
    findings: list[tuple[int, str, str]] = []
    for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        line = strip_latex(raw)
        # The lookahead keeps the second word available for the next match,
        # so "is is is" and "This is is a test" are both caught.
        for match in re.finditer(rf"\b({WORD})\s+(?=({WORD})\b)", line):
            first, second = match.group(1), match.group(2)
            if first.lower() != second.lower():
                continue
            if (first.lower(), second.lower()) in ALLOWED:
                continue
            findings.append((number, first, second))
    return findings


def main() -> int:
    args = [a for a in sys.argv[1:] if not a.startswith("-")]
    files: list[Path] = []
    if args:
        files = [Path(a) for a in args]
    else:
        for sub in LANG_DIRS:
            directory = ROOT / sub / "en"
            if directory.is_dir():
                files.extend(sorted(directory.glob("*.tex")))
    if not files:
        print("check-text: no English sources found")
        return 1

    total = 0
    for path in files:
        for number, first, second in scan(path):
            try:
                rel = path.resolve().relative_to(ROOT).as_posix()
            except ValueError:
                rel = path.as_posix()
            print(f'{rel}:{number}: "{first} {second}"')
            total += 1

    if total:
        print(f"check-text: {total} duplicated word(s)")
        return 1
    print(f"check-text: {len(files)} English file(s) clean")
    return 0


if __name__ == "__main__":
    sys.exit(main())
