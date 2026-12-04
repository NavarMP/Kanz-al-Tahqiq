# Contributing to *Kanz al-Taḥqīq* (`CONTRIBUTING.md`)

Thank you for helping improve **Kanz al-Taḥqīq**! Because this is an openly evolving, beginner-led, AI-assisted Islamic study library, **your corrections, source checks, and cleanup help are urgently needed**.

You do **not** need to know Git or programming to contribute.

---

## Before You Contribute

Please read:
1. [DISCLAIMER.md](DISCLAIMER.md) — understand the project's AI-assisted status and Sharīʿah caution.
2. [LICENSING.md](LICENSING.md) — content is licensed under **CC BY-NC-SA 4.0** and scripts under **GPL-3.0**. Do **not** upload copyrighted modern books, paid translations, or scanned editions without permission.
3. [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) — uphold respectful *adab* and source honesty.

---

## How Anyone Can Contribute (Two Paths)

### Path A: No Coding / No Git Required (Easiest for Scholars, Teachers & Readers)

1. **Report an Error or Duplicate via GitHub Issues (1 minute):**
   - Go to [**Issues → New Issue**](https://github.com/NavarMP/Kanz-al-Tahqiq/issues/new/choose).
   - Pick the matching form:
     - *Report a Sharīʿah, Textual, or AI Error*
     - *Report Duplicate, Conflicting, or Redundant Files*
     - *Submit Source Provenance or Scholarly Review*
     - *Propose a New Text, Translation, or Improvement*
   - Include the file name, the mistaken passage, and (if possible) the correct reading with a book/edition reference.
2. **Fix a Typo Directly in Your Browser:**
   - Open any Markdown file on GitHub and click the **pencil icon (Edit this file)** at the top right.
   - GitHub will automatically create a fork for you, let you edit the text, and guide you to click **Propose changes → Create pull request**.
   - **Nothing changes in the main repository until the maintainer reviews and approves your Pull Request.**

---

### Path B: Git & Pull Request Workflow (For Technical Contributors)

1. **Fork** the repository on GitHub (`NavarMP/Kanz-al-Tahqiq`).
2. **Clone** your fork locally and create a focused branch:
   ```bash
   git checkout -b fix/fath-al-muin-typo
   ```
3. **Follow editorial rules** in [SKILL.md](SKILL.md) and [`.github/copilot-instructions.md`](.github/copilot-instructions.md):
   - Keep classical source text, translations, and study notes clearly separated.
   - Preserve Arabic vocalization (*tashkīl*) and Unicode NFC normalization.
   - Wrap Arabic blocks in `<div dir="rtl" lang="ar">...</div>` and inline Arabic in `<span dir="rtl" lang="ar">...</span>`.
   - Use verified citations (`Quran.com`, `Sunnah.com`, exact `Shamela.ws` book IDs).
4. **Run local checks** before pushing:
   ```bash
   python3 test_verses.py
   python3 .agents/skills/kanz-al-tahqiq/scripts/check_verse_meter.py --check-all
   python3 .agents/skills/kanz-al-tahqiq/scripts/validate_citations.py
   python3 .agents/skills/kanz-al-tahqiq/scripts/validate_markdown_rtl.py
   python3 scripts/lint_transliteration.py path/to/your-edited-file.md
   ```
5. **Open a Pull Request (PR)** targeting `main` and complete the PR checklist.

---

## Strict Rules for AI-Assisted Contributions

- **Mandatory Disclosure:** If you used an AI tool (ChatGPT, Claude, Gemini, etc.) to draft or translate text in a PR, you **must** check the AI disclosure box in the Pull Request template and clearly label the file as unverified/AI-assisted.
- **No Unchecked Citations:** Never submit AI-generated Qur'an verses, *ḥadīth* texts, *isnād* gradings, or *fiqh* rulings without checking them word-for-word against an authentic source.
- **Small, Focused PRs:** One clear fix or one verified section per PR is much easier and safer to review than massive AI-generated bulk rewrites.

---

## What Happens After You Open a Pull Request?

1. Automated GitHub Actions checks run on your PR (citations, RTL formatting, verse meter, transliteration, governance checks).
2. The maintainer (`@NavarMP`) reviews the exact diff line by line.
3. Once approved and checks pass, your contribution is merged—and GitHub permanently credits you in the repository's contributor history!
