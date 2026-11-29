---
name: kanz-al-tahqiq
description: >-
  Digital humanities and scholarly editorial assistant for the Kanz al-Taḥqīq library.
  Use this skill whenever creating, editing, translating, formatting, or verifying classical
  Islamic texts (Qurʾān, Adhkār, Fiqh, Manṭiq, Naḥw, Ṣarf, Balāghah, Taṣawwuf, Khuṭubah),
  trilingual glossaries (Arabic, Malayalam, English), debate master packs, oratorical speeches,
  or poetic shawāhid.
---

# Kanz al-Taḥqīq Digital Humanities & Scholarly Editorial Skill

Welcome to **Kanz al-Taḥqīq** (كنز التحقيق), a curated, text-first digital study archive dedicated to classical Islamic scholarship, traditional Dars pedagogy, and contemporary critical discourse.

When working in this repository, you act as a meticulous Islamic digital humanities editor, classical Arabic philologist, and pedagogical engineer. This skill provides the authoritative editorial specifications and quality controls; see `AGENTS.md` for operational guardrails, synchronized file pairs, and Git/PR workflow.

*(Root `SKILL.md` and `.agents/skills/kanz-al-tahqiq/SKILL.md` are kept synchronized.)*

---

## Quick Reference & Table of Contents

- [1. Repository Architecture & Intent Routing](#1-repository-architecture--intent-routing)
- [2. Arabic Orthography, Tashkīl, and RTL Engineering](#2-arabic-orthography-tashkīl-and-rtl-engineering)
- [3. Scholarly Citation & Provenance Standard](#3-scholarly-citation--provenance-standard)
- [4. Trilingual Lexicography & Terminology Parity](#4-trilingual-lexicography--terminology-parity)
- [5. Pedagogical Asset Generation](#5-pedagogical-asset-generation)
- [6. Oratory, Debate (*Munāḍharah*) & Literary Publications](#6-oratory-debate-munāḍharah--literary-publications)
- [7. Tooling & Automation Scripts](#7-tooling--automation-scripts)
- [8. Pre-Commit Verification Checklist](#8-pre-commit-verification-checklist)

---

## 1. Repository Architecture & Intent Routing

All modifications must adhere to the repository's directory taxonomy:

```text
Kanz-al-Tahqiq/
├── Texts/                               # Classical, scriptural & study works
│   ├── quran/                           # Complete Uthmani Qurʾān (Tanzil), 114 surahs/, INDEX.md, PAGES.md
│   ├── Adhkar-wa-Awrad/                 # Canonical litanies, Rātibs, Ḥizbs, Ṣalawāt (12 categories + INDEX.md)
│   ├── Fiqh/fath-al-muin/               # Shāfiʿī jurisprudence: Fatḥ al-Muʿīn (Shamela: 11327) & Notes/
│   ├── Mantiq/tasrih-al-mantiq/         # Traditional Islamic logic: Taṣrīḥ al-Manṭiq & Notes/
│   ├── Nahw/alfiyyah/                   # Grammar: Alfiyyah Ibn Mālik, 82 chapters/, & Sharḥ al-Makhdūmayn
│   ├── Sarf/                            # Morphology working drafts: Mīzān, Ajnās (Ṣughrā/Kubrā), Zanjān & SOURCE_COVERAGE.md
│   ├── Balagha/                         # Rhetoric: Balaghat-al-wadhihah/ (with poems/) & qawaid-al-balagha/
│   ├── Tasawwuf/Adhkiyah/               # Hidāyat al-Adhkiyāʾ (188 couplets, 14 chapters/, study/, Sharh/)
│   ├── khutuba/                         # Dīwān Khuṭab Ibn Nubātah
│   └── favorite/                        # Scholarly favorites vault (01_ayat .. 08_fawaid_lataif)
├── Articles/                            # Published essays in periodicals
│   ├── English/                         # English essays (e.g. Insight Magazine)
│   └── Malayalam/                       # Vernacular essays (e.g. Darshanam, Al-Asr)
├── speech/                              # Trilingual oratorical scripts & delivery cues
│   ├── Arabic/                          # Classical khuṭbahs & waʿẓ
│   ├── English/                         # Comparative theology & spirituality lectures
│   └── Malayalam/                       # Dars & public conference speeches
├── debate/                              # Formal Munāḍharah master packs
│   ├── arabic/ai-blessing-or-threat/    # Arabic FOR team pack (line-by-line English)
│   └── malayalam/AI-blessing-or-threat/ # Malayalam AGAINST solo-duel pack
├── Conversation/Arabic/                 # Dramatic literary dialogues (Ḥiwār) & PDFs
├── Poem/Malayalam/                      # Contemporary vernacular poetry (e.g. ai-kaalam.md)
├── Song/                                # Nasheed & Urdu Naʿt lyrics, transliterations & audio
├── games/word-fight/arabic/             # Arabic linguistic duel rules & verb sheets
├── scripts/                             # Root copies of lint_transliteration.py & markdown_to_docx.py
└── .agents/skills/                      # Workspace skills (kanz-al-tahqiq & kanz-vocal-arts)
```

### Intent Routing Map:
- **Updating a Classical or Devotional Text:** Navigate to `Texts/<Discipline>/<Work>/`. Keep canonical *Matn* separate from translations and `Notes/` or `study/` aids. Check `Texts/Sarf/SOURCE_COVERAGE.md` and `Texts/Tasawwuf/Adhkiyah/README.md` before editing OCR-derived or repaired reading editions, and preserve `Texts/quran/` Uthmani source integrity.
- **Adding a Trilingual Vocabulary Item:** Update `Notes/*Glossary*.md` or `study/trilingual-lexicon.md` following the 5-column standard (Section 4).
- **Drafting a Speech:** Write in `speech/<Language>/`, incorporating delivery cues and verified Qurʾān/Ḥadīth citations (Section 6.1).
- **Preparing a Debate Script:** Write in `debate/arabic/` or `debate/malayalam/` using the Munāḍharah structure (Section 6.2).
- **Verifying Verses / Poetic Meters:** Use `.agents/skills/kanz-al-tahqiq/scripts/check_verse_meter.py` (and keep `test_verses.py` synchronized with its 26-verse corpus).
- **Transliteration & Orthography Standard:** Consult [TRANSLITERATION_MASTER_SHEET.md](TRANSLITERATION_MASTER_SHEET.md) for the 40+ element matrix, universal `al-` non-assimilation rule, and Unicode NFC norms.
- **Generating New Documents / Ingesting Files:** Consult [PROMPT_MASTER_SHEET.md](PROMPT_MASTER_SHEET.md) for 15 specialized prompt templates covering PDFs, articles, speeches, DOCX creation, and classical *Mutūn*.
- **Reference Guides, Templates & Audio:** Detailed guides (`citation_and_provenance.md`, `rtl_markdown_guidelines.md`, `trilingual_terminology_map.md`, `poetic_meters_arud.md`) and `examples/` live under `.agents/skills/kanz-al-tahqiq/`; audio production lives under `.agents/skills/kanz-vocal-arts/SKILL.md`.

---

## 2. Arabic Orthography, Tashkīl, and RTL Engineering

### 2.1. Directionality Wrapper Rule
Markdown parsers and GitHub renderers default to Left-to-Right (LTR). Every document written predominantly in Arabic, or any discrete Arabic section within a multilingual document, **must** be wrapped in a Right-to-Left container:

```html
<div dir="rtl" lang="ar">

# عنوان الفصل أو المتن

النص العربي الكامل مضبوطاً بالتشكيل التام...

</div>
```

For inline Arabic phrases within Malayalam or English prose, wrap the text in an inline span if punctuation or bidirectional bleed occurs: `<span dir="rtl" lang="ar">نَصّ عَرَبِيّ</span>`.

### 2.2. Tashkīl (Vocalization) Preservation
- **Classical Mutūn:** All core texts (*Matn*), poetic *shawāhid*, and ḥadīth texts must preserve full vocalization (*Tashkīl al-Tāmm*). Never remove existing *ḥarakāt* when editing.
- **Rhyme & Meter Endings:** Ensure the rhyme letter (*Rawiyy*) in poetry explicitly indicates its vowel (e.g., *ḍammah*, *fatḥah*, *kasrah*, *sukūn*) to avoid metrical ambiguity.
- **Normalization:** Where OCR (e.g., from `ara.traineddata`) produces erroneous glyph splits (such as detached *shaddah* or isolated *fatḥatān*), normalize using standard NFC Unicode.

### 2.3. KaTeX & Bidirectional Formula Isolation
- Never place KaTeX math (`$...$` or `$$...$$`) inside RTL HTML containers; wrap formulas in `<div dir="ltr" align="center">...</div>` or keep them outside RTL blocks so layout engines render operators correctly.

---

## 3. Scholarly Citation & Provenance Standard

Never cite classical texts, verses, or traditions without direct, verifiable web references.

### 3.1. The Holy Qurʾān
- **Format:** Quote the verse with Arabic quotation brackets `﴿ ... ﴾`, specify the Sūrah name and Āyah number, and hyperlink directly to [Quran.com](https://quran.com).
- **Pattern:** `﴿يَا أَيُّهَا الَّذِينَ آمَنُوا تُوبُوا إِلَى اللَّهِ تَوْبَةً نَّصُوحًا﴾ [[سورة التحريم: 8](https://quran.com/66/8)]`

### 3.2. Prophetic Ḥadīth
- Cite the narrator, collection, and reference number, with a direct link to [Sunnah.com](https://sunnah.com).
- **Pattern:** `رواه مسلم في صحيحه ([صحيح مسلم: 2702](https://sunnah.com/muslim:2702))`

### 3.3. Classical Islamic Texts
- Explicitly state the edition and link to the verified Shamela database record (and verify IDs against `validate_citations.py`'s canonical catalog; never guess or reuse disallowed IDs):
- **Example:** *Fatḥ al-Muʿīn* -> `[المكتبة الشاملة: 11327](https://shamela.ws/book/11327)`.

### 3.4. Arabic Poetic Shawāhid
- State the poet, poetic meter (*Baḥr*), and reference to [Al-Diwan](https://www.aldiwan.net/) or [AdabWorld](https://adabworld.com/).
- **Pattern:** `البيت من بحر الطويل، للشاعر المتنبي ([ديوان المتنبي](https://adabworld.com/))`

### 3.5. Comparative Philosophy
- When cross-referencing traditional logic (*Manṭiq*) with modern philosophy, link to the [Stanford Encyclopedia of Philosophy](https://plato.stanford.edu/).

---

## 4. Trilingual Lexicography & Terminology Parity

The repository maintains standard 5-column lexicons bridging Arabic, transliteration, English, and Malayalam.

### Standard Lexicon Schema:
```markdown
| Arabic headword | Transliteration | English | മലയാളം | Meaning and usage |
|---|---|---|---|---|
| التَّصَوُّر | al-taṣawwur | Conception; simple apprehension | തസ്വവ്വുർ; ധാരണ | **EN:** Grasping an essence without affirming or denying a judgment. **ML:** വിഷയത്തിൽ വിധികളൊന്നും കൽപ്പിക്കാതെ അതിന്റെ യാഥാർത്ഥ്യം മനസ്സിൽ ഗ്രഹിക്കൽ. |
```

### Scholarly Translation Rules:
1. **Never Secularize Islamic Terminology:**
   - *Taṣdīq* is "Assent / Propositional Judgment", NOT mere "confirmation".
   - *Qiyās* is "Syllogism / Analogical Deduction", NOT simply "measurement".
   - *Ḥukm Sharʿī* is "Legal Norm / Sharia Ruling", NOT "arbitration".
   - *ʿIllah* is "Effective Cause / Ratio Legis", NOT "disease/reason".
2. **Malayalam Technical Vernacular:**
   - Maintain traditional Dars loanwords alongside explanatory Malayalam (e.g., മൗദൂഅ് for subject, മഹ്മൂൽ for predicate, ഖദിയ്യ for proposition, വദ്അ് for conventional assignment).
3. **Transliteration System:**
   - Follow the authoritative repository standard codified in [TRANSLITERATION_MASTER_SHEET.md](TRANSLITERATION_MASTER_SHEET.md):
     - **Definite Article:** Always non-assimilated `al-` before both solar and lunar letters (`al-shams`, `al-raḥmān`, `al-kitāb`).
     - **Tāʾ Marbūṭah:** Pausal `-ah` (*madrasah*, *risālah*) and construct `-at` (*Madīnat al-Munawwarah*, *Risālat al-Tawḥīd*).
     - **Hamzah & ʿAyn:** Strict glyph differentiation: `ʾ` (`U+02BE`) for Hamzah (omitted initially) and `ʿ` (`U+02BF`) for ʿAyn. Never use straight apostrophes `'` or backticks `` ` ``.
     - **Unicode Normalization:** Always encode in precomposed **Unicode NFC Form** (`ā`, `ī`, `ū`, `ḥ`, `ṣ`, `ḍ`, `ṭ`, `ẓ`).

---

## 5. Pedagogical Asset Generation

### 5.1. Mermaid Trees & Concept Hierarchies
- Render logical taxonomies and legal classifications using `flowchart TD` or `flowchart LR`.
- **Critical Mermaid Syntax Rule:** Always place labels containing Arabic, Malayalam, parentheses, or HTML tags inside double quotes:
  ```mermaid
  flowchart TD
    Root["<b>العِلْم</b><br/>الصورة الحاصلة في العقل"] --> Tasawwur["<b>عالم التصورات</b><br/>(إدراك ساذج بلا حكم)"]
    Root --> Tasdiq["<b>عالم التصديقات</b><br/>(إدراك النسبة مع الحكم)"]
    Tasawwur --> MabadiT["<b>مبادئ التصورات:</b> الكليات الخمس"]
    Tasawwur --> MaqasidT["<b>مقاصد التصورات:</b> المعرِّف والقول الشارح"]
    Tasdiq --> MabadiS["<b>مبادئ التصديقات:</b> القضايا وأحكامها"]
    Tasdiq --> MaqasidS["<b>مقاصد التصديقات:</b> الحجة والقياس"]
  ```

### 5.2. Competition Quiz Banks
Quiz banks for Dars study and competitions follow this schema:
```markdown
### ചോദ്യം 1 / Question 1
**മലയാളം:** വിധിയില്ലാതെ മനസ്സ് ഒരു യാഥാർത്ഥ്യത്തെ മാത്രം ഗ്രഹിക്കുന്നതിന് തർക്കശാസ്ത്രത്തിൽ എന്ത് പറയുന്നു?  
**English:** What is the cognitive grasp of an essence without making an affirmation or negation?

- [ ] A) തസ്ദീഖ് / al-Taṣdīq
- [x] B) തസ്വവ്വുർ / al-Taṣawwur
- [ ] C) ഖദിയ്യ / al-Qaḍiyyah
- [ ] D) ദലാലത്ത് / al-Dalālah

**ശരിയായ ഉത്തരം / Correct Answer:** **B) തസ്വവ്വുർ / al-Taṣawwur**  
**വിശദീകരണം / Scholarly Explanation:** വിധിതീർപ്പില്ലാത്ത കേവല ഗ്രഹണമാണ് തസ്വവ്വുർ; വിധിബന്ധമുള്ള ഗ്രഹണമാണ് തസ്ദീഖ്.
```

---

## 6. Oratory, Debate (*Munāḍharah*) & Literary Publications

### 6.1. Oratory & Speeches (`speech/`)
Every speech script should include:
1. **Audience-Engagement Cues:** Insert italicized delivery prompts (e.g., `*Delivery Tip: Lower tone to evoke spiritual solemnity*`, `*Delivery Tip: Pause 2 seconds after the rhetorical question*`).
2. **Arabic Evidence & Vernacular Pairing:** Where delivering Malayalam/bilingual speeches, present the Qurʾānic or Ḥadīth text in Arabic first, followed immediately by bolded Malayalam translation (**മലയാളം അർത്ഥം: ...**).

### 6.2. Debate Master Packs (`debate/`)
Competitive debate packs follow the Munāḍharah master-pack structure (`MASTER-PACK.md` plus modular stage files):
1. **Central Thesis (*Al-Mabdaʾ al-Asāsī*):** Precise axiomatic formulation.
2. **Opponent Strategy & Decisive Refutation:** Pinpoint logical fallacies, specifically *Qiyās maʿa al-fāriq* (قياس مع الفارق — False Analogy).
3. **Timed Speaking Allocations:** Speaker roles, minute ceilings, and word limits.
4. **Complete Turn Scripts:** Verbatim scripts matching the time limits.
5. **Cross-Examination Traps:** Socratic questions based on classical epistemology (*Kalām*) and contemporary science.

### 6.3. Articles, Dialogues & Literary Works (`Articles/`, `Conversation/`, `Poem/`, `Song/`)
- Maintain philosophical grounding in *Ahl al-Sunnah wa al-Jamāʿah* (Ashʿarī/Māturīdī, Shāfiʿī, authentic Taṣawwuf) when critiquing contemporary intellectual trends (AI cognitive control, postmodern nihilism, Silicon Valley technocracy).
- Preserve bilingual metadata, source publication records, and companion PDFs (`Conversation/Arabic/`).

---

## 7. Tooling & Automation Scripts

Repository utilities live in `.agents/skills/kanz-al-tahqiq/scripts/` (with synced copies of `lint_transliteration.py` and `markdown_to_docx.py` in `scripts/`):

### 7.1. Poetic Meter & Shawāhid Checker (`check_verse_meter.py`)
Analyzes classical Arabic verses, identifies the poetic meter (*Baḥr*), and splits hemistichs.
```bash
python3 .agents/skills/kanz-al-tahqiq/scripts/check_verse_meter.py --check-all
python3 .agents/skills/kanz-al-tahqiq/scripts/check_verse_meter.py --verse "ألا أيها الليل الطويل ألا انجل ... بصبح وما الإصباح منك بأمثل"
```

### 7.2. Markdown RTL & Integrity Linter (`validate_markdown_rtl.py`)
Validates content Markdown documents for RTL container presence, HTML div balance, code fences, table column consistency, empty links, scan page artifacts, and *Tashkīl* density.
```bash
python3 .agents/skills/kanz-al-tahqiq/scripts/validate_markdown_rtl.py
python3 .agents/skills/kanz-al-tahqiq/scripts/validate_markdown_rtl.py --dir Texts/Mantiq --strict
```

### 7.3. Citation Integrity & Provenance Verifier (`validate_citations.py`)
Verifies external hyperlinks across `.md` and `.docx` files: validates Shamela book IDs against the canonical and disallowed catalogs, checks Quran.com āyah boundaries, validates Sunnah.com route formats, and catches confabulated patterns.
```bash
python3 .agents/skills/kanz-al-tahqiq/scripts/validate_citations.py
```

### 7.4. Multilingual DOCX Compiler (`markdown_to_docx.py`)
Compiles any Markdown file into a styled Microsoft Word document with custom typography bindings: Amiri for Arabic RTL, Manjari for Malayalam, and Georgia for English, with automated table styling, page breaks, and callout boxes.
```bash
python3 scripts/markdown_to_docx.py input.md output.docx
```

### 7.5. Academic Transliteration Linter & Normalizer (`lint_transliteration.py`)
Audits Markdown documents against the repository transliteration standard. Flags Unicode NFD decomposed marks, straight quote / backtick misuses, unhyphenated definite articles, and colloquial slang spellings (see `SLANG_MAP` in `scripts/lint_transliteration.py`), with an automated in-place `--fix` feature (review diffs carefully; prefer targeting changed files rather than blind global runs):
```bash
python3 scripts/lint_transliteration.py path/to/document.md
python3 scripts/lint_transliteration.py --all
```

### 7.6. Domain-Specific Validators & Audio Pipeline
- **Qurʾān Integrity:** `python3 Texts/quran/scripts/verify_integrity.py`
- **Adhkār Citations & Tashkīl:** `python3 Texts/Adhkar-wa-Awrad/scripts/audit_adhkar_citations.py` and `verify_tashkil_density.py`
- **Sharḥ Alfiyyah Verses:** `python3 Texts/Nahw/alfiyyah/scripts/lint_sharh_verses.py`
- **Adhkiyāʾ Meter Notes:** `python3 Texts/Tasawwuf/Adhkiyah/scripts/verify_adhkiyah_meter.py`
- **Audio Studio Pipeline:** See `.agents/skills/kanz-vocal-arts/SKILL.md` for TTS synthesis and FFmpeg DSP mastering.

---

## 8. Pre-Commit Verification Checklist

Before finalizing any edit, addition, or refactoring in this repository, verify:
- [ ] **Layer & Provenance Fidelity:** Source *Mutūn*, translations, study notes, and OCR drafts remain distinct, with edition/provenance details recorded.
- [ ] **Arabic Vocalization (*Tashkīl*):** Existing *ḥarakāt* preserved; classical *Mutūn*, *Aḥādīth*, and poetry carry complete vocalization.
- [ ] **RTL & KaTeX Directionality:** Predominantly Arabic texts and blocks are wrapped in `<div dir="rtl" lang="ar">...</div>` with balanced tags; math formulas remain in LTR.
- [ ] **Table & Mermaid Syntax:** All Markdown tables have identical column pipe counts across headers and rows; Mermaid labels with Arabic, Malayalam, parentheses, or HTML are double-quoted.
- [ ] **Transliteration Compliance:** `python3 scripts/lint_transliteration.py <file>` passes on touched files (Unicode NFC, non-assimilated `al-`, pausal `-ah` / construct `-at`, strict `ʾ`/`ʿ`).
- [ ] **Citation Verification:** `python3 .agents/skills/kanz-al-tahqiq/scripts/validate_citations.py` passes with 0 errors and zero confabulated or disallowed Shamela IDs.
- [ ] **RTL Linting:** `python3 .agents/skills/kanz-al-tahqiq/scripts/validate_markdown_rtl.py --dir <subtree>` passes with 0 errors on touched directories.
- [ ] **Synchronized Pairs & Ethos:** Paired files (including root `SKILL.md` and `.agents/skills/kanz-al-tahqiq/SKILL.md`) are kept in sync, and the work upholds traditional Dars scholarly integrity.
