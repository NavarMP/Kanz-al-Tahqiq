# AGENTS.md — AI Coding Agent Instructions

Operational contract for AI coding agents working in **Kanz al-Taḥqīq** (`NavarMP/Kanz-al-Tahqiq`), a text-first multilingual Islamic digital humanities archive across Arabic, English, and Malayalam.

## 1. Instruction File Hierarchy (Avoid Duplication)

Read only what your task requires; each documentation file has a distinct role:

| File | Role | Consult When |
|---|---|---|
| `AGENTS.md` *(this file)* | Repository contract, directory routing, sync invariants, validation commands, and Git/PR workflow | Always — before planning or editing |
| [`SKILL.md`](SKILL.md) *(synced with [`.agents/skills/kanz-al-tahqiq/SKILL.md`](.agents/skills/kanz-al-tahqiq/SKILL.md))* | Authoritative scholarly editorial spec: RTL markup, *Tashkīl*, citation formats, 5-column glossaries, Mermaid/quiz schemas, and speech/debate structure | Creating, editing, translating, or formatting library content |
| [`TRANSLITERATION_MASTER_SHEET.md`](TRANSLITERATION_MASTER_SHEET.md) | Authoritative Arabic–English romanization standard (ALA-LC `al-`, pausal `-ah` / construct `-at`, `ʾ` `U+02BE`, `ʿ` `U+02BF`, Unicode NFC) | Writing or normalizing transliterated Arabic |
| [`PROMPT_MASTER_SHEET.md`](PROMPT_MASTER_SHEET.md) | 15 reusable prompt templates for PDF ingestion, text formatting, `.docx` generation, and scholarly editions | Structuring new works or running ingestion workflows |
| [`.agents/skills/kanz-vocal-arts/SKILL.md`](.agents/skills/kanz-vocal-arts/SKILL.md) & [`HOW_TO_USE.md`](.agents/skills/kanz-vocal-arts/HOW_TO_USE.md) | Optional TTS synthesis and FFmpeg DSP mastering pipeline | Generating or mastering audio deliverables |
| [`.github/copilot-instructions.md`](.github/copilot-instructions.md) | Concise IDE/Copilot quick-reference summary | Quick command or rule lookup |
| [`llms.txt`](llms.txt) | Curated LLM/RAG resource map | Discovering key texts, indexes, and tools |
| [`README.md`](README.md) | Public human-facing project overview, vision, licensing status, and collection guide | Context on project mission and contributor guidelines |

## 2. Project Shape & Task Routing

This is **not** a software application with a package manifest or build server; it contains **524 Markdown files** (**501** across content trees), **38 Python scripts**, source PDFs, XML/JSON corpora, and media assets.

- **`Texts/` — Classical, Scriptural & Study Works:**
  - `Texts/quran/`: Complete Uthmani Qurʾān (Tanzil source), `Quran-Complete.md`, `INDEX.md`, `PAGES.md`, 114 `surahs/*.md`, and `scripts/verify_integrity.py`.
  - `Texts/Adhkar-wa-Awrad/`: 12 thematic folders (`01-Daily-Litanies/` through `12-Awqat-al-Ijabah/`), `INDEX.md`, and `scripts/{audit_adhkar_citations.py,verify_tashkil_density.py}`.
  - `Texts/Fiqh/fath-al-muin/`: *Fatḥ al-Muʿīn* Arabic text, preliminary Malayalam translation, and `Notes/` (study note and trilingual glossary).
  - `Texts/Mantiq/tasrih-al-mantiq/`: *Taṣrīḥ al-Manṭiq* (Arabic, English, Malayalam) and `Notes/` (commentaries, glossary, tables, trees, graphs, analytics, examples, crossroads, quick summaries, quiz banks, and `Notes/Chapters/00`–`24`).
  - `Texts/Nahw/alfiyyah/`: *Alfiyyah Ibn Mālik* (`alfiyyah-ibn-malik.md`, `-ml.md`, `alfiyyah-al-jami.md`, `alfiyyah-nasr-taqdir.md`), 82 `chapters/`, `Sharh/` (*Sharḥ al-Makhdūmayn*, `shawahid-sharh-al-makhdumayn.md`, `Sharh/chapters/00`–`22`), and `scripts/lint_sharh_verses.py`.
  - `Texts/Sarf/`: *Mīzān*, *Ajnās al-Ṣughrā*, *Ajnās al-Kubrā*, *Zanjān*, `sarf-auxiliary/`, `README.md`, `SOURCE_COVERAGE.md`, and `IMPLEMENTATION_PLAN.md` (accompanied by source scans `mizan.pdf`, `ajnas.pdf`, `zanjan.pdf`).
  - `Texts/Balagha/`: *al-Balāghah al-Wāḍiḥah* (`Balaghat-al-wadhihah/` + `poems/` thematic suite and `qasaid-mukhtarah/`) and *Qawāʿid al-Balāghah* (`qawaid-al-balagha/`).
  - `Texts/Tasawwuf/Adhkiyah/`: *Hidāyat al-Adhkiyāʾ* (`hidayat-al-adhkiya.md`, `-ml.md`, 14 `chapters/`, `INDEX.md`, `study/`, `Sharh/`, source PDFs, and `scripts/`).
  - `Texts/favorite/`: Curated vaults (`01_ayat.md` through `08_fawaid_lataif.md`).
  - `Texts/khutuba/`: *Dīwān Khuṭab Ibn Nubātah* (`khutuba-al-nubatiyah.md`).
- **Prose, Oratory & Literary Collections:**
  - `Articles/{English,Malayalam}/`: Published essays and periodicals.
  - `speech/{Arabic,English,Malayalam}/` + `speech/MASTER_ORATORY_INTRO_OUTRO_COMPENDIUM.md`: Oratorical scripts with delivery cues.
  - `debate/arabic/ai-blessing-or-threat/` & `debate/malayalam/AI-blessing-or-threat/`: Timed *Munāḍharah* packs (`MASTER-PACK.md`, stage files `00`–`06`, plus compiled `.docx`/`.pdf`).
  - `Conversation/Arabic/`: Dramatic dialogues (*Ḥiwār*) with companion PDFs.
  - `Poem/Malayalam/`: Vernacular poetry (`ai-kaalam.md`).
  - `Song/{Nasheed,Urdu}/`: Devotional lyrics, transliterations, and audio.
  - `games/word-fight/arabic/`: Arabic linguistic competition sheets.
- **Root Utilities & Tests:**
  - `scripts/{lint_transliteration.py,markdown_to_docx.py}`
  - `test_verses.py` (26-verse *shawāhid* fixture paired with `.agents/skills/kanz-al-tahqiq/scripts/check_verse_meter.py`).
  - `ara.traineddata` (Arabic Tesseract OCR training data — keep untouched).

## 3. Non-Negotiable Editorial & Religious-Source Guardrails

Follow [`SKILL.md`](SKILL.md) and [`TRANSLITERATION_MASTER_SHEET.md`](TRANSLITERATION_MASTER_SHEET.md) without inventing or silently altering established conventions:

1. **Preserve Layer Boundaries:** Never merge translations, commentary, study guides, AI-assisted drafts, or OCR working transcriptions into canonical source texts (*Matn*). Keep preliminary, machine-assisted, OCR-derived, or uncollated status explicitly documented (see [`Texts/Sarf/SOURCE_COVERAGE.md`](Texts/Sarf/SOURCE_COVERAGE.md) and [`Texts/Tasawwuf/Adhkiyah/README.md`](Texts/Tasawwuf/Adhkiyah/README.md)).
2. **Preserve Scriptural & Classical Text Integrity:**
   - Do **not** alter Qurʾānic Uthmani orthography in `Texts/quran/` outside its generator workflow, and do **not** strip existing *Tashkīl* (*ḥarakāt*), rhyme vowels (*Rawiyy*), or NFC normalization anywhere.
   - Do **not** secularize Islamic technical terms (e.g., *Taṣdīq*, *Qiyās*, *Ḥukm Sharʿī*, *ʿIllah*). Keep traditional Malayalam Dars terminology intact.
   - Maintain *Ahl al-Sunnah wa al-Jamāʿah* theological grounding where applicable in essays and debates as documented in `SKILL.md`.
3. **Zero Confabulated Citations:**
   - Qurʾān citations use `﴿ ... ﴾` and valid `https://quran.com/<surah>/<ayah>` links.
   - Ḥadīth citations use verified `https://sunnah.com/<collection>:<number>` (or canonical introduction/book) links.
   - Classical works use verified `https://shamela.ws/book/<id>` entries; check `.agents/skills/kanz-al-tahqiq/scripts/validate_citations.py` (`SHAMELA_CANONICAL_CATALOG` and `SHAMELA_DISALLOWED_IDS`) and never reuse or guess an ID.
4. **RTL, Math & Mermaid Safety:**
   - Wrap predominantly Arabic files and discrete Arabic blocks in `<div dir="rtl" lang="ar">...</div>`, and inline mixed-script Arabic phrases in `<span dir="rtl" lang="ar">...</span>` when bidirectional bleed can occur.
   - Keep KaTeX/math formulas outside RTL containers (in LTR blocks).
   - Enclose Mermaid node labels containing Arabic, Malayalam, HTML tags, or parentheses in double quotes (`["..."]`).
5. **Strict Transliteration Encoding:**
   - Use Unicode **NFC** precomposed characters (`ā`, `ī`, `ū`, `ḥ`, `ṣ`, `ḍ`, `ṭ`, `ẓ`), universal non-assimilated `al-`, pausal `-ah` / construct `-at`, `ʾ` (`U+02BE`) for Hamzah, and `ʿ` (`U+02BF`) for ʿAyn. Never substitute `'`, `’`, `` ` ``, or `‘` for `ʾ`/`ʿ`.
   - Never run `scripts/lint_transliteration.py --fix` globally across untouched files; inspect diffs carefully on targeted files only (the linter flags some valid English tokens such as `al ...` in grammar chapter descriptions).
6. **Provenance, Binary Sources & Licensing:**
   - Retain all existing source `.pdf` scans, `verses_188.json` provenance fields, and `ara.traineddata`.
   - Never commit machine-local `file:///Users/...` URLs; always use portable repository-relative paths.
   - There is **no `LICENSE` file** in the repository. Do not add a license file or upload copyrighted scans/editions without maintainer authorization.

## 4. Synchronized File Pairs (Must Stay Aligned)

When editing any file below, update its counterpart(s) in the same change and verify with `diff -u`:

| Primary Path | Synchronized Counterpart(s) |
|---|---|
| `SKILL.md` | `.agents/skills/kanz-al-tahqiq/SKILL.md` |
| `PROMPT_MASTER_SHEET.md` | `.agents/skills/kanz-al-tahqiq/PROMPT_MASTER_SHEET.md` |
| `TRANSLITERATION_MASTER_SHEET.md` | `.agents/skills/kanz-al-tahqiq/TRANSLITERATION_MASTER_SHEET.md`, `.agents/skills/kanz-al-tahqiq/references/TRANSLITERATION_MASTER_SHEET.md` |
| `scripts/lint_transliteration.py` | `.agents/skills/kanz-al-tahqiq/scripts/lint_transliteration.py` |
| `scripts/markdown_to_docx.py` | `.agents/skills/kanz-al-tahqiq/scripts/markdown_to_docx.py` |
| `test_verses.py` | `CORPUS_VERSES` in `.agents/skills/kanz-al-tahqiq/scripts/check_verse_meter.py` |

## 5. Verification Commands & Baseline Caveats

Run Python with `-B` (`python3 -B ...`) when importing modules so `__pycache__/` artifacts are not left in the working tree.

```bash
# 1. RTL, HTML div balance, code fences, table pipes, and de-pagination checks
python3 -B .agents/skills/kanz-al-tahqiq/scripts/validate_markdown_rtl.py
python3 -B .agents/skills/kanz-al-tahqiq/scripts/validate_markdown_rtl.py --dir <subtree> --strict

# 2. Citation & Shamela/Quran.com/Sunnah.com checks (scans .md and .docx)
python3 -B .agents/skills/kanz-al-tahqiq/scripts/validate_citations.py
python3 -B .agents/skills/kanz-al-tahqiq/scripts/validate_citations.py --dir <subtree> --strict

# 3. Transliteration & Unicode NFC checks (use targeted paths for edits)
python3 -B scripts/lint_transliteration.py path/to/changed.md
python3 -B scripts/lint_transliteration.py --all

# 4. Poetic shawāhid corpus & fixture checks
python3 -B test_verses.py
python3 -B .agents/skills/kanz-al-tahqiq/scripts/check_verse_meter.py --check-all

# 5. Domain-specific verifiers (run when touching the respective subtree)
python3 -B Texts/quran/scripts/verify_integrity.py
python3 -B Texts/Adhkar-wa-Awrad/scripts/audit_adhkar_citations.py
python3 -B Texts/Adhkar-wa-Awrad/scripts/verify_tashkil_density.py
python3 -B Texts/Nahw/alfiyyah/scripts/lint_sharh_verses.py
python3 -B Texts/Tasawwuf/Adhkiyah/scripts/verify_adhkiyah_meter.py
```

**Baseline behavior to keep in mind:**
- `validate_markdown_rtl.py` currently exits non-zero repo-wide due to a pre-existing HTML div mismatch in `Texts/Sarf/IMPLEMENTATION_PLAN.md` (an inline backticked RTL div opener) and ~78 warnings on older/draft files. Use `--dir <subtree>` (and `--strict` for directories you own) to verify your changes cleanly.
- `lint_transliteration.py --all` currently exits non-zero due to pre-existing issues in untouched content files (and omits `.agents/` and `.github/`). Run it directly on every Markdown file you create or modify, and verify root/skill files explicitly.
- Do **not** make sweeping, unrequested edits to unrelated corpus files solely to silence pre-existing baseline warnings.

## 6. Git, Workspace & Pull Request Hygiene

- Never commit `.DS_Store`, `__pycache__/`, `*.pyc`, or temporary audio build artifacts (`temp_build/`, raw TTS outputs).
- Work on a dedicated feature branch; never force-push or merge directly into `main`.
- After your final edit, run all relevant validation scripts, verify relative Markdown links, inspect `git status` and `git diff`, and open a reviewable pull request with a clear summary of changes and exact test results.
