#!/usr/bin/env python3
"""
audit_repo_health.py - Governance, Duplication, and Link Audit for Kanz al-Taḥqīq.

Provides:
1. `--check-governance`: Ensures required licensing, disclaimer, and community files exist.
2. `--summary`: Reports exact duplicate files, matching basenames across directories,
   content files lacking local disclaimers, and broken relative links in root docs.
"""

import argparse
import hashlib
import os
import re
import sys
from collections import defaultdict
from pathlib import Path

REQUIRED_GOVERNANCE_FILES = [
    "README.md",
    "LICENSE",
    "LICENSE-CODE",
    "LICENSING.md",
    "DISCLAIMER.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SUPPORT.md",
    ".gitignore",
    ".github/CODEOWNERS",
    ".github/PULL_REQUEST_TEMPLATE.md",
]

ROOT_DOCS = [
    "README.md",
    "LICENSING.md",
    "DISCLAIMER.md",
    "CONTRIBUTING.md",
    "CODE_OF_CONDUCT.md",
    "SUPPORT.md",
]

CONTENT_DIRS = [
    "Texts",
    "Articles",
    "speech",
    "debate",
    "Poem",
    "Song",
    "Conversation",
]

DISCLAIMER_MARKERS = (
    "DISCLAIMER.md",
    "AI-Assisted",
    "ai-assisted",
    "preliminary machine translation",
    "Unverified",
    "Source-Verified",
)

MARKDOWN_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#[^)]*)?\)")


def sha256_file(path: Path) -> str:
    """Return the SHA-256 hex digest of a file."""
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def check_governance(repo_root: Path) -> int:
    """Verify all required governance and safety files exist and are non-empty."""
    missing = []
    empty = []
    for rel_path in REQUIRED_GOVERNANCE_FILES:
        target = repo_root / rel_path
        if not target.is_file():
            missing.append(rel_path)
        elif target.stat().st_size == 0:
            empty.append(rel_path)

    if missing or empty:
        if missing:
            print("Missing required governance files:")
            for item in missing:
                print(f"  - {item}")
        if empty:
            print("Empty governance files:")
            for item in empty:
                print(f"  - {item}")
        return 1

    print(f"Governance check passed ({len(REQUIRED_GOVERNANCE_FILES)} files present).")
    return 0


def find_broken_root_links(repo_root: Path) -> list[tuple[str, str]]:
    """Return (doc, target) pairs for broken relative file links in root docs."""
    broken = []
    for doc_name in ROOT_DOCS:
        doc_path = repo_root / doc_name
        if not doc_path.is_file():
            continue
        text = doc_path.read_text(encoding="utf-8", errors="replace")
        for match in MARKDOWN_LINK_RE.finditer(text):
            target = match.group(1).strip()
            if not target or target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            resolved = (doc_path.parent / target).resolve()
            if not resolved.exists():
                broken.append((doc_name, target))
    return broken


def iter_content_markdown(repo_root: Path):
    """Yield Markdown file paths inside content directories."""
    for folder in CONTENT_DIRS:
        base = repo_root / folder
        if not base.is_dir():
            continue
        for root, _, files in os.walk(base):
            for name in sorted(files):
                if name.endswith(".md"):
                    yield Path(root) / name


def print_summary(repo_root: Path) -> int:
    """Print an advisory audit of duplicates, name collisions, disclaimer coverage, and links."""
    content_files = list(iter_content_markdown(repo_root))
    by_hash: dict[str, list[str]] = defaultdict(list)
    by_name: dict[str, list[str]] = defaultdict(list)
    missing_disclaimer = 0

    for path in content_files:
        rel = path.relative_to(repo_root).as_posix()
        by_hash[sha256_file(path)].append(rel)
        by_name[path.name].append(rel)
        content = path.read_text(encoding="utf-8", errors="replace")
        if not any(marker in content for marker in DISCLAIMER_MARKERS):
            missing_disclaimer += 1

    exact_dupes = [paths for paths in by_hash.values() if len(paths) > 1]
    name_collisions = {
        name: paths
        for name, paths in by_name.items()
        if len(paths) > 1 and name.lower() != "readme.md"
    }
    broken_links = find_broken_root_links(repo_root)

    print("=== Kanz al-Taḥqīq Repository Health Summary ===")
    print(f"Content Markdown files scanned: {len(content_files)}")
    print(f"Exact duplicate file groups:    {len(exact_dupes)}")
    print(f"Shared non-README filenames:    {len(name_collisions)}")
    print(f"Content files without banner:   {missing_disclaimer}")
    print(f"Broken relative links in docs:  {len(broken_links)}")

    if exact_dupes:
        print("\nExact duplicates (identical bytes):")
        for group in exact_dupes[:15]:
            print(f"  - {', '.join(group)}")

    if broken_links:
        print("\nBroken relative links in root docs:")
        for doc_name, target in broken_links:
            print(f"  - {doc_name} -> {target}")
        return 1

    return 0


def main() -> int:
    """Parse CLI arguments and run selected repository health checks."""
    parser = argparse.ArgumentParser(description="Audit Kanz al-Taḥqīq governance and repository health.")
    parser.add_argument("--check-governance", action="store_true", help="Fail if core governance files are missing")
    parser.add_argument("--summary", action="store_true", help="Print repository duplication, link, and disclaimer audit")
    args = parser.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    exit_code = 0

    if args.check_governance:
        exit_code = max(exit_code, check_governance(repo_root))

    if args.summary or not args.check_governance:
        exit_code = max(exit_code, print_summary(repo_root))

    return exit_code


if __name__ == "__main__":
    sys.exit(main())
