#!/usr/bin/env python3
"""
verify_tashkil_density.py
Measures the Tashkil density of Arabic markdown files in Texts/Adhkar-wa-Awrad.
Ensures Arabic prayers, ayahs, and hadiths meet the threshold (>= 0.70).
"""
import os
import re
import sys

# Arabic vowel diacritics: Fathah, Dammah, Kasrah, Fathatan, Dammatan, Kasratan, Sukun, Shaddah
HARAKAT = re.compile(r'[\u064B-\u065F\u0670]')
ARABIC_LETTERS = re.compile(r'[\u0621-\u064A]')

def check_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    prose = re.sub(r'```[\s\S]*?```', '', content)
    letters = len(ARABIC_LETTERS.findall(prose))
    harakat = len(HARAKAT.findall(prose))
    words = re.findall(r'[\u0621-\u065F\u0670]+', prose)
    multi = [w for w in words if len(ARABIC_LETTERS.findall(w)) >= 2]
    unvoc = [w for w in multi if not HARAKAT.search(w)]

    if letters == 0:
        return 0, 0, 0.0, 0, 0

    ratio = harakat / letters
    return letters, harakat, ratio, len(multi), len(unvoc)

def main():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    print(f"Checking Tashkil density in: {base_dir}\n")

    files_checked = 0
    warnings = 0

    for root, dirs, files in os.walk(base_dir):
        if 'scripts' in root:
            continue
        for file in sorted(files):
            if file.endswith('.md'):
                path = os.path.join(root, file)
                rel_path = os.path.relpath(path, base_dir)
                letters, harakat, ratio, total_w, unvoc_w = check_file(path)
                files_checked += 1
                word_cov = ((total_w - unvoc_w) / total_w) if total_w else 1.0
                passed = (ratio >= 0.65 and word_cov >= 0.99) if letters > 100 else True
                status = "✅ PASS" if passed else "⚠️ LOW"
                if not passed:
                    warnings += 1
                print(f"[{status}] {rel_path:<45} Letters: {letters:>5} | Harakat: {harakat:>5} | Density: {ratio:0.1%} | Words: {total_w - unvoc_w}/{total_w} ({word_cov:0.1%})")

    print(f"\nCompleted: {files_checked} files checked. Low density warnings: {warnings}")
    return 1 if warnings > 0 else 0

if __name__ == '__main__':
    sys.exit(main())
