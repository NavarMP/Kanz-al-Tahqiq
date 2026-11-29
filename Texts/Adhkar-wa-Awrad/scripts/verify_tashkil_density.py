#!/usr/bin/env python3
"""Report word-level Arabic vocalization coverage across repository Markdown.

This is a triage aid, not a proofreader: a word with a haraka may still have
incorrect or incomplete vocalization. Do not add marks automatically based on
this report; check the reading against its source.
"""

from __future__ import annotations

import re
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[3]
ARABIC_TOKEN = re.compile(
    r"[\u0621-\u064A\u066E-\u06D3\u06FA-\u06FC\u0750-\u077F\u08A0-\u08C9]"
    r"[\u0621-\u064A\u066E-\u06D3\u06FA-\u06FC\u0750-\u077F\u08A0-\u08C9"
    r"\u064B-\u065F\u0670\u06D6-\u06ED\u08D3-\u08FF]*"
)
HARAKAT = re.compile(r"[\u064B-\u0652\u0670\u06D6-\u06ED\u08D3-\u08FF]")
FENCED_CODE = re.compile(r"```.*?```|~~~.*?~~~", re.DOTALL)
INLINE_CODE = re.compile(r"`[^`]*`")
HTML_TAG = re.compile(r"<[^>]+>")
URL = re.compile(r"https?://\S+")


def arabic_words(markdown: str) -> list[str]:
    """Return Arabic tokens from prose, excluding code, tags, and bare URLs."""
    text = FENCED_CODE.sub(" ", markdown)
    text = INLINE_CODE.sub(" ", text)
    text = HTML_TAG.sub(" ", text)
    text = URL.sub(" ", text)
    return ARABIC_TOKEN.findall(text)


def check_file(path: Path) -> tuple[int, int]:
    words = arabic_words(path.read_text(encoding="utf-8"))
    unmarked = sum(not HARAKAT.search(word) for word in words)
    return len(words), unmarked


def main() -> int:
    files = sorted(path for path in BASE_DIR.rglob("*.md") if ".git" not in path.parts)
    reports: list[tuple[float, int, int, Path]] = []
    total_words = total_unmarked = 0

    for path in files:
        words, unmarked = check_file(path)
        if words == 0:
            continue
        total_words += words
        total_unmarked += unmarked
        reports.append((unmarked / words, unmarked, words, path))

    print(f"Arabic vocalization coverage in {BASE_DIR}")
    print("Coverage means a token contains at least one haraka; it does not assess correctness or completeness.")
    print(f"Files with Arabic text: {len(reports)}")
    print(f"Arabic tokens: {total_words:,}; tokens with no haraka: {total_unmarked:,} ({total_unmarked / total_words:.1%})")
    print("\nFiles ordered by number of unmarked tokens:")

    for ratio, unmarked, words, path in sorted(reports, key=lambda row: row[1], reverse=True):
        if unmarked == 0:
            continue
        rel_path = path.relative_to(BASE_DIR)
        print(f"{ratio:6.1%}  {unmarked:6,}/{words:<7,}  {rel_path}")

    print("\nFiles ordered by unmarked-token share:")
    for ratio, unmarked, words, path in sorted(reports, reverse=True):
        if unmarked == 0:
            continue
        rel_path = path.relative_to(BASE_DIR)
        print(f"{ratio:6.1%}  {unmarked:6,}/{words:<7,}  {rel_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
