# Repository instructions

## Project shape

This is a text-first digital humanities archive, not an application with a package build or framework. Most changes are UTF-8 Markdown and companion media. See `README.md` for the public collection overview, `AGENTS.md` for agent operational guardrails, `llms.txt` for curated resource discovery, and `SKILL.md` (synced with `.agents/skills/kanz-al-tahqiq/SKILL.md`) for full editorial specifications.

- `Texts/` holds scriptural, classical, and study works:
  - `Texts/quran/` (114 `surahs/`, `Quran-Complete.md`, `INDEX.md`, `PAGES.md`, Tanzil source + verifier)
  - `Texts/Adhkar-wa-Awrad/` (12 devotional categories, `INDEX.md`, citation/tashkīl scripts)
  - `Texts/Fiqh/fath-al-muin/` (*Fatḥ al-Muʿīn* Arabic text, preliminary Malayalam translation, and `Notes/`)
  - `Texts/Mantiq/tasrih-al-mantiq/` (*Taṣrīḥ al-Manṭiq* Arabic/English/Malayalam editions and `Notes/`)
  - `Texts/Nahw/alfiyyah/` (*Alfiyyah Ibn Mālik*, 82 `chapters/`, `Sharh/` by al-Makhdūmayn, and build/lint scripts)
  - `Texts/Sarf/` (*Mīzān*, *Ajnās al-Ṣughrā*, *Ajnās al-Kubrā*, *Zanjān*, `sarf-auxiliary/`, `SOURCE_COVERAGE.md`, `IMPLEMENTATION_PLAN.md`, and source PDFs — currently OCR working drafts pending collation)
  - `Texts/Balagha/` (*al-Balāghah al-Wāḍiḥah* + `poems/` and *Qawāʿid al-Balāghah*)
  - `Texts/Tasawwuf/Adhkiyah/` (*Hidāyat al-Adhkiyāʾ*, 14 `chapters/`, `study/`, `Sharh/`, source PDFs)
  - `Texts/favorite/` (`01_ayat.md`–`08_fawaid_lataif.md`) and `Texts/khutuba/` (*Dīwān Khuṭab Ibn Nubātah*)
- `Articles/{English,Malayalam}/`, `speech/{Arabic,English,Malayalam}/` (plus `MASTER_ORATORY_INTRO_OUTRO_COMPENDIUM.md`), and `debate/{arabic/ai-blessing-or-threat,malayalam/AI-blessing-or-threat}/` contain essays, stage speeches, and *Munāḍharah* packs.
- `Conversation/Arabic/`, `Poem/Malayalam/`, `Song/{Nasheed,Urdu}/`, and `games/word-fight/arabic/` hold dialogues, poetry, devotional songs, and linguistic games.
- `scripts/` and `.agents/skills/kanz-al-tahqiq/` own scholarly editorial references, templates, and validation/DOCX tooling (`lint_transliteration.py` and `markdown_to_docx.py` are synced between both locations).
- `.agents/skills/kanz-vocal-arts/` owns the optional Markdown-to-audio production pipeline.
- `test_verses.py` is the standalone 26-verse fixture, paired with `.agents/skills/kanz-al-tahqiq/scripts/check_verse_meter.py`.

## Verification commands

There is no package manifest or full application test suite. Run repository checks directly with Python 3 (use `-B` to avoid generating `__pycache__` artifacts):

```bash
# Load the standalone verse fixture & audit indexed poetic shawahid
python3 -B test_verses.py
python3 -B .agents/skills/kanz-al-tahqiq/scripts/check_verse_meter.py --check-all

# Validate RTL containers, div balance, fences, and table pipes (repo or subtree)
python3 -B .agents/skills/kanz-al-tahqiq/scripts/validate_markdown_rtl.py
python3 -B .agents/skills/kanz-al-tahqiq/scripts/validate_markdown_rtl.py --dir Texts/Mantiq --strict

# Validate citations and Shamela/Quran/Sunnah routes across Markdown and DOCX
python3 -B .agents/skills/kanz-al-tahqiq/scripts/validate_citations.py
python3 -B .agents/skills/kanz-al-tahqiq/scripts/validate_citations.py --dir debate --strict

# Lint transliteration, NFC Unicode, ʾ/ʿ homoglyphs, and al- hyphenation
python3 -B scripts/lint_transliteration.py path/to/changed.md
python3 -B scripts/lint_transliteration.py --all

# Domain-specific validators
python3 -B Texts/quran/scripts/verify_integrity.py
python3 -B Texts/Adhkar-wa-Awrad/scripts/audit_adhkar_citations.py
python3 -B Texts/Nahw/alfiyyah/scripts/lint_sharh_verses.py
```

Both `validate_markdown_rtl.py` and `lint_transliteration.py --all` currently report pre-existing errors and warnings in older/draft corpus files; use targeted file paths or `--dir <subtree> --strict` for changed areas rather than silently altering unrelated files.

## Editorial conventions

- Keep source text, translation, study commentary, speeches, and OCR working drafts distinguishable. Do not silently merge a translation, OCR guess, or AI-assisted draft into the classical source.
- Preserve existing Arabic vocalization (`tashkīl`), Qurʾānic Uthmani orthography (`Texts/quran/`), and NFC Unicode. Do not remove *ḥarakāt*, rhyme vowels, or OCR-corrected forms while formatting.
- Wrap predominantly Arabic documents or substantial Arabic sections with `<div dir="rtl" lang="ar">` and close with `</div>`. Keep inline Arabic isolated with `<span dir="rtl" lang="ar">...</span>` when mixed with Malayalam or English, and keep math blocks in LTR containers.
- Mermaid labels containing Arabic, Malayalam, parentheses, or HTML tags must use double-quoted node labels.
- Follow `TRANSLITERATION_MASTER_SHEET.md` for romanization (universal `al-`, pausal `-ah` / construct `-at`, `ʾ` `U+02BE`, `ʿ` `U+02BF`, NFC Unicode) and `.agents/skills/kanz-al-tahqiq/references/trilingual_terminology_map.md` for discipline terminology (do not secularize technical terms).
- Record edition, author/work, publisher, page or section, and stable source URL when known. Mark preliminary, machine-assisted, OCR-derived, or unreviewed text explicitly.
- Qurʾān citations must use Quran.com with valid surah/ayah routes; Ḥadīth citations must use verified Sunnah.com routes; classical texts must use verified Shamela catalog IDs (never guess or reuse disallowed IDs).
- Poetry/*shawāhid* entries should identify the poet and meter and link to a verifiable source. Update both `test_verses.py` and `check_verse_meter.py` when intentionally changing the 26-verse corpus.
- Do not commit `.DS_Store`, `__pycache__/`, `*.pyc`, or machine-local `file:///Users/...` paths. Keep synced file pairs aligned (see `AGENTS.md`).

## Audio work

Audio production is optional and self-contained under `.agents/skills/kanz-vocal-arts/`. Use the unified runner for a complete release:

```bash
python3 .agents/skills/kanz-vocal-arts/scripts/produce_art.py \
  path/to/script.md \
  --genre speech \
  --title "Title" \
  --artist "Kanz al-Taḥqīq"
```
