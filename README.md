<div align="center">
  <img src="assets/kanz-al-tahqiq-hero.jpg" alt="An illuminated open manuscript resting beneath warm light on a dark teal desk" width="100%" />

  <h1>Kanz al-Taḥqīq · كنز التحقيق</h1>
  <p><strong>A carefully arranged study library for classical texts, translations, notes, and teaching materials.</strong></p>
  <p>العربية · English · മലയാളം</p>

  <p>
    <a href="#the-collection">Explore the collection</a> ·
    <a href="#contribute">Contribute</a> ·
    <a href="#ai-agent-navigation-and-tooling">AI navigation</a> ·
    <a href="#sources-and-editorial-notes">Sources &amp; editorial notes</a>
  </p>

  <p>
    <a href="https://github.com/NavarMP/Kanz-al-Tahqiq"><img alt="GitHub stars" src="https://img.shields.io/github/stars/NavarMP/Kanz-al-Tahqiq?style=flat-square&amp;logo=github&amp;label=stars"></a>
    <a href="https://github.com/NavarMP/Kanz-al-Tahqiq/network/members"><img alt="GitHub forks" src="https://img.shields.io/github/forks/NavarMP/Kanz-al-Tahqiq?style=flat-square&amp;label=forks"></a>
    <a href="https://github.com/NavarMP/Kanz-al-Tahqiq/watchers"><img alt="GitHub watchers" src="https://img.shields.io/github/watchers/NavarMP/Kanz-al-Tahqiq?style=flat-square&amp;label=watchers"></a>
    <a href="https://github.com/NavarMP/Kanz-al-Tahqiq/commits/main"><img alt="Latest commit" src="https://img.shields.io/github/last-commit/NavarMP/Kanz-al-Tahqiq?style=flat-square&amp;label=updated"></a>
    <a href="https://github.com/NavarMP/Kanz-al-Tahqiq/issues"><img alt="Open issues" src="https://img.shields.io/github/issues/NavarMP/Kanz-al-Tahqiq?style=flat-square&amp;label=issues"></a>
  </p>
</div>

> **In brief:** Kanz al-Taḥqīq is a public, growing collection of classical Islamic study texts and related learning materials. It brings together Arabic originals, translations, structured study notes, and speeches in lightweight files that readers can search, copy, compare, and improve.

<p align="center"><em>Preserve the text. Make the path through it clearer. Keep the sources close.</em></p>

## Contents

- [The project](#the-project)
- [Vision and mission](#vision-and-mission)
- [The collection](#the-collection)
- [How the materials are prepared](#how-the-materials-are-prepared)
- [Why Markdown](#why-markdown)
- [Repository map](#repository-map)
- [Contribute](#contribute)
- [AI-agent navigation and tooling](#ai-agent-navigation-and-tooling)
- [Open collaboration and licensing](#open-collaboration-and-licensing)
- [Analytics](#analytics)
- [Sources and editorial notes](#sources-and-editorial-notes)
- [Maintainer](#maintainer)
- [Quick links](#quick-links)

## The project

Kanz al-Taḥqīq (كنز التحقيق) is a text-first study archive for readers who want to engage closely with classical works and the ideas around them. Its current collection spans **the Qurʾān, adhkār and awrād, fiqh, logic, Arabic grammar, morphology (*ṣarf*), rhetoric (*balāghah*), *taṣawwuf*, and classical *khuṭab***, alongside explanatory notes, public-speaking scripts, formal debates, articles, dialogues, poetry, and devotional songs. Arabic is kept central, with English and Malayalam editions where available.

The aim is practical: make useful material easier to find, read, search, quote, compare, teach, and revise. A source text, its translation, and a learner's commentary are different things; the repository keeps those layers identifiable and links to references wherever the records provide them.

This is a **digital study aid**, not a scholarly institution, a substitute for a qualified teacher, or a source of personal religious rulings. Some files are working translations, OCR drafts, or machine-assisted text and are labelled accordingly. Please read each document's own scope and source notes before relying on it.

## Vision and mission

### Vision

Build a dependable, multilingual study library where classical texts remain readable in their original form and become easier to approach through careful translation, explanation, and responsible digital organization.

### Mission

- Preserve and organize useful source texts in accessible, searchable formats.
- Place translations and study aids beside the works they explain, while keeping their status clear.
- Make editorial decisions and source references visible, so readers can verify rather than merely trust.
- Welcome careful contributions from students, translators, editors, teachers, and readers.
- Improve access without presenting an unfinished transcription or translation as a definitive edition.

### Future missions

These are directions for the project, not dated promises:

1. **Stronger provenance:** record author, edition, publisher, page references, source URL, and rights information for every text where these can be verified.
2. **Scholarly review:** invite qualified readers to review transcription, vocalization, translation, and teaching notes, and record review status in the documents.
3. **More connected study paths:** expand translations, glossaries, indexes, cross-references, and examples where source rights and review capacity permit.
4. **Better discovery:** make it easier to navigate the library by subject, work, language, and editorial status.
5. **Durable access:** keep the collection portable, accessible, and easy to reuse in teaching and research once licensing is clarified.

## The collection

The repository currently contains **524 Markdown documents** (**501** across the main content directories) spanning ten study vaults under `Texts/` and seven prose, oratory, literary, and game collections, primarily across **Arabic, English, and Malayalam** (with an Urdu naʿt).

| Area | Work and materials | Languages and notes |
|---|---|---|
| **Qurʾān** | [Qurʾān index](Texts/quran/README.md), [Sūrah index](Texts/quran/INDEX.md), [604-page Medina Muṣḥaf index](Texts/quran/PAGES.md), [114 surah files](Texts/quran/surahs/), and [complete single-file edition](Texts/quran/Quran-Complete.md) | Uthmani text derived from the Tanzil Project across 6,236 āyāt with Medina page markers and an automated integrity verifier. |
| **Adhkār & Awrād** | [Compendium overview](Texts/Adhkar-wa-Awrad/README.md) and [master index](Texts/Adhkar-wa-Awrad/INDEX.md) across 12 thematic folders | 69 vocalized Arabic Markdown files covering daily litanies, canonical *rātibs*, *aḥzāb*, *ṣalawāt*, Qurʾānic and prophetic *duʿāʾs*, and seasonal *awrād*. |
| **Fiqh** | [Fatḥ al-Muʿīn — Arabic text](Texts/Fiqh/fath-al-muin/fath-al-muin.md), [Malayalam translation](Texts/Fiqh/fath-al-muin/fath-al-muin-ml.md), [Arabic–Malayalam study notes](Texts/Fiqh/fath-al-muin/Notes/Fath-al-Muin-Study-Note-Ar-Ml.md), and [rare-vocabulary glossary](Texts/Fiqh/fath-al-muin/Notes/Fath-al-Muin-Glossary-Ar-Ml-En.md) | The available text covers the introduction and prayer material through the funeral prayer. The Arabic vocalization is automatically generated; the Malayalam translation is marked as a preliminary machine translation. |
| **Logic (*Manṭiq*)** | [Taṣrīḥ al-Manṭiq — Arabic](Texts/Mantiq/tasrih-al-mantiq/Tasrih-al-mantiq.md), [English](Texts/Mantiq/tasrih-al-mantiq/Tasrih-al-Mantiq-En.md), and [Malayalam](Texts/Mantiq/tasrih-al-mantiq/Tasrih-al-Mantiq-ml.md), with [Arabic](Texts/Mantiq/tasrih-al-mantiq/Notes/tasrih-al-mantiq-note.md), [English](Texts/Mantiq/tasrih-al-mantiq/Notes/Tasrih-al-Mantiq-note-En.md), and [Malayalam](Texts/Mantiq/tasrih-al-mantiq/Notes/Tasrih-al-Mantiq-note-Ml.md) study guides, [24 chapter notes](Texts/Mantiq/tasrih-al-mantiq/Notes/Chapters/00-index.md), glossaries, trees, tables, and quiz banks | The guides map the text, explain its topics, and include tables, diagrams, and examples. The English guide describes how it compares the supplied text with a 2019 fourth edition from Jamia Islamia Hind. |
| **Arabic grammar (*Naḥw*)** | [Alfiyyah Ibn Mālik](Texts/Nahw/alfiyyah/alfiyyah-ibn-malik.md), [Malayalam edition](Texts/Nahw/alfiyyah/alfiyyah-ibn-malik-ml.md), [82 chapter index](Texts/Nahw/alfiyyah/chapters/README.md), and [study sheet and chapters for *Sharḥ al-Khulāṣah al-Alfiyyah*](Texts/Nahw/alfiyyah/Sharh/Sharh-alfiyyah-by-makhdumayn.md) with [shawāhid](Texts/Nahw/alfiyyah/Sharh/shawahid-sharh-al-makhdumayn.md) | Includes Arabic chapter splits and a structured summary/extraction of the Makhdūm commentary edition alongside verse collation tooling. |
| **Arabic morphology (*Ṣarf*)** | [Ṣarf library index](Texts/Sarf/README.md), [Mīzān](Texts/Sarf/mizan/mizan.md), [Ajnās al-Ṣughrā](Texts/Sarf/ajnas-al-sughra/ajnas-al-sughra.md), [Ajnās al-Kubrā](Texts/Sarf/ajnas-al-kubra/ajnas-al-kubra.md), [Zanjān](Texts/Sarf/zanjan/zanjan-al-matn.md), [shared aids](Texts/Sarf/sarf-auxiliary/mabadi-ilm-al-sarf.md), and [Source Coverage Ledger](Texts/Sarf/SOURCE_COVERAGE.md) | First-pass OCR working transcriptions and structural visual checks accompanied by source scans; most pages still await full line-by-line collation. |
| **Arabic rhetoric (*Balāghah*)** | [Al-Balāghah al-Wāḍiḥah](Texts/Balagha/Balaghat-al-wadhihah/balagha-al-wadhihah.md), [680-unit poetic shawāhid index](Texts/Balagha/Balaghat-al-wadhihah/poems/README.md), and [Qawāʿid al-Balāghah](Texts/Balagha/qawaid-al-balagha/qawaid-al-balagha.md) | Arabic rhetorical manuals paired with categorized poetic evidence across *al-Bayān*, *al-Maʿānī*, *al-Badīʿ*, and selected *qaṣāʾid*. |
| **Taṣawwuf & Classical *Khuṭab*** | [Hidāyat al-Adhkiyāʾ](Texts/Tasawwuf/Adhkiyah/README.md) ([Arabic](Texts/Tasawwuf/Adhkiyah/hidayat-al-adhkiya.md), [Malayalam](Texts/Tasawwuf/Adhkiyah/hidayat-al-adhkiya-ml.md), [index](Texts/Tasawwuf/Adhkiyah/INDEX.md), [study aids](Texts/Tasawwuf/Adhkiyah/study/trilingual-lexicon.md)) and [Dīwān Khuṭab Ibn Nubātah](Texts/khutuba/khutuba-al-nubatiyah.md) | *Hidāyat al-Adhkiyāʾ* is a repaired reading edition of 188 couplets pending full scholarly collation; *Khuṭab Ibn Nubātah* is vocalized Arabic transcribed from a 2012 Kuwait edition. |
| **Scholarly favorites vault** | [Rawḍat al-Farāʾid](Texts/favorite/README.md) (`01_ayat.md`–`08_fawaid_lataif.md`) | Curated collections of Qurʾānic āyāt, aḥādīth, poems, scholar passages, biographies, canonical books, supplications, and linguistic gems. |
| **Articles — English** | [Lessons from Hijrah: Embracing Change for a Better Future](Articles/English/lessons-from-hijrah.md) | Essay published in *Insight Magazine* (Alathurpadi Dars Students Association). |
| **Articles — Malayalam** | [ഹദീസിലെ ശൈഖാനി](Articles/Malayalam/hadithile-sheikhani.md), [അല്ലാഹു മൊറാലിറ്റിക്കെതിരോ?](Articles/Malayalam/allahu-moralitykkethiro.md), [റിവേഴ്സ് ഗിയറിൽ ഓടുന്ന so-called ‘പുരോഗമനം’](Articles/Malayalam/reverse-gear-progress.md), [ലോകകപ്പ്: ബഹിഷ്കരിക്കേണ്ടവർ തോളിലേറ്റുന്നു](Articles/Malayalam/world-cup-boycott.md), and [ഖദീജ ബീവി (റ): ലോക കാരുണ്യരുടെ പാതി](Articles/Malayalam/khadija-beevi.md) | Essays published in *Darshanam Magazine* and *Al-Asr* (Alathurpadi Dars Students Association). |
| **Speeches and oratory** | [Master Orator's Compendium](speech/MASTER_ORATORY_INTRO_OUTRO_COMPENDIUM.md), [Spirituality Is Far from Wahhabism — English](speech/English/spirituality-wahhabism.md), [group version](speech/English/spirituality-wahabism-group.md), [AI-assisted draft](speech/English/spirituality-wahhabism-chatgpt.md), [Sufism Is Love — Malayalam](speech/Malayalam/sufism-is-love.md), [opening address](speech/Malayalam/opening-speech-soul-pain-and-light.md), [Man is Not a Political Animal but a Spiritual One](speech/Malayalam/manushyan-rashtreeya-jeeviyalla-aathmeeya-jeeviyanu.md), [Da'wah: Medium and Message](speech/Malayalam/dawah-medium-and-message.md), [Nature and Spiritual Responsibility](speech/Malayalam/prakrithi-duranthangalum-aatmeeya-bodhyavum.md), and [Tawbah Naṣūḥah — Arabic speech with Malayalam meanings](speech/Arabic/tawbah-nasuhah.md) | Public-speaking and reflective material on spirituality, *taṣawwuf*, daʿwah, and religious life, plus trilingual intro/outro sheets. Citations appear in the individual pieces. |
| **Debate (*Munāḍharah*)** | [Arabic — AI: Blessing or Threat? (FOR Team)](debate/arabic/ai-blessing-or-threat/MASTER-PACK.md) ([overview](debate/arabic/ai-blessing-or-threat/README.md)) and [Malayalam — AI: Existential Threat (AGAINST Team)](debate/malayalam/AI-blessing-or-threat/MASTER-PACK.md) | Scholastic Munāḍharah packs: timed stage scripts, logical syllogisms, cross-examination question banks, rebuttal matrices, and verified evidence. |
| **Dialogues, poetry, songs & games** | [Arabic Ḥiwār dialogues](Conversation/Arabic/saudi-finance-after-war-ar.md), [AI Kālam (Malayalam poem)](Poem/Malayalam/ai-kaalam.md), [Song & Nasheed archive](Song/README.md), and [Word Fight Arabic](games/word-fight/arabic/README.md) | Dramatic Arabic dialogues (with companion PDFs), vernacular poetry, devotional Arabic/Urdu lyrics, and competitive Arabic morphology games. |
| **Editorial, AI & formatting standards** | [Agent Instructions](AGENTS.md), [LLM Index](llms.txt), [Editorial Skill](SKILL.md), [Copilot Instructions](.github/copilot-instructions.md), [Master Prompt Engineering Playbook](PROMPT_MASTER_SHEET.md), [Transliteration Master Sheet](TRANSLITERATION_MASTER_SHEET.md), [Transliteration Linter](scripts/lint_transliteration.py), and [DOCX Multilingual Compiler](scripts/markdown_to_docx.py) | Operational rules, curated LLM index, 15 prompt templates, ALA-LC-compatible transliteration standard (Unicode NFC), validation scripts, and `.agents/skills/` tooling. |

### A study path

The materials are intended to support a simple sequence: read the text, consult a translation if available, use the notes to clarify structure and terminology, then follow the citations back to their sources.

```mermaid
flowchart LR
    accTitle: A study path through the collection
    accDescr: Read a source text, consult a translation and study notes, then check citations before teaching or improving the material.
    A["Source text"] --> B["Translation, where available"]
    B --> C["Study notes and examples"]
    C --> D["Check citations and edition details"]
    D --> E["Teach, discuss, and improve"]
```

## How the materials are prepared

The repository brings together several kinds of work. They should not be read as though they all have the same editorial status.

| Layer | What it means here |
|---|---|
| **Source text** | A text transcribed or reproduced from a cited source where that source is recorded. Check the individual file for edition and completeness details. |
| **Translation** | A rendering into another language. A translation may be preliminary or machine-assisted; its document should say so. |
| **Study note** | Explanatory material that organizes terms, chapters, examples, and references. It is commentary for learning, not part of the classical text. |
| **Speech or essay** | A presentation or reflective draft. Its arguments and sources belong to that piece and should be assessed as such. |

Where a document does not yet identify an edition, translation method, or reviewer, that is a documentation gap—not a claim that the item has been verified. Corrections and source records are welcome through the contribution process below.

## Why Markdown

Markdown is the library's working format because it keeps the material light, portable, and easy to improve:

- **Readable as plain text:** works in GitHub, a browser, and ordinary text editors without special software.
- **Easy to search and copy:** readers can find a term, quote a passage, or extract a section without fighting a scanned page or locked document.
- **Good for Arabic and multilingual text:** UTF-8 text, headings, tables, links, and right-to-left HTML markers can live together in one editable file.
- **Clear structure:** headings and lists create a usable table of contents; tables and code blocks help organize examples and terminology.
- **Useful version history:** Git can show what changed, when, and why, making correction and review more transparent.
- **Friendly to research tools and AI agents:** plain text can be indexed and processed with less friction than image-only pages. This helps discovery; it does **not** make generated summaries or translations authoritative.
- **Flexible and low-overhead:** contributors can suggest small fixes as well as larger translations without needing a publishing platform.

Where Markdown has limits—complex page layout, print typography, or exact manuscript facsimiles—companion formats may still be useful. Markdown is a practical base layer, not a replacement for scholarly editions.

## Repository map

<details>
<summary>Expand the folder layout</summary>

```text
Kanz-al-Tahqiq/
├── README.md                              # Public collection overview & contributor guide
├── AGENTS.md                              # Operational instructions for AI coding agents
├── llms.txt                               # Curated LLM / MCP discovery index
├── SKILL.md                               # Scholarly editorial skill (synced with .agents/skills/kanz-al-tahqiq/)
├── PROMPT_MASTER_SHEET.md                 # 15 ingestion & formatting prompt templates (synced copy)
├── TRANSLITERATION_MASTER_SHEET.md        # Authoritative Arabic–English transliteration matrix (synced copy)
├── test_verses.py                         # 26-verse shawāhid corpus fixture
├── Texts/
│   ├── README.md                          # Classical study library index (Arabic)
│   ├── quran/                             # 114 surahs/, Quran-Complete.md, INDEX.md, PAGES.md, scripts/
│   ├── Adhkar-wa-Awrad/                   # 12 devotional folders, INDEX.md, scripts/
│   ├── Fiqh/fath-al-muin/                 # Fatḥ al-Muʿīn Arabic, preliminary Malayalam, Notes/
│   ├── Mantiq/tasrih-al-mantiq/           # Taṣrīḥ al-Manṭiq (Ar/En/Ml) & Notes/ (including Chapters/)
│   ├── Nahw/alfiyyah/                     # Alfiyyah Ibn Mālik, chapters/, Sharh/, scripts/
│   ├── Sarf/                              # Mīzān, Ajnās (Ṣughrā/Kubrā), Zanjān, sarf-auxiliary/, SOURCE_COVERAGE.md
│   ├── Balagha/                           # Balaghat-al-wadhihah/ (+ poems/) & qawaid-al-balagha/
│   ├── Tasawwuf/Adhkiyah/                 # Hidāyat al-Adhkiyāʾ, chapters/, study/, Sharh/, scripts/
│   ├── khutuba/                           # Dīwān Khuṭab Ibn Nubātah
│   └── favorite/                          # Curated scholarly favorites vault (01–08)
├── Articles/
│   ├── English/                           # English articles (e.g. Insight Magazine)
│   └── Malayalam/                         # Malayalam articles (Darshanam, Al-Asr)
├── speech/
│   ├── MASTER_ORATORY_INTRO_OUTRO_COMPENDIUM.md
│   ├── Arabic/                            # Arabic speech scripts & intro/outro sheet
│   ├── English/                           # English speech versions & intro/outro sheet
│   └── Malayalam/                         # Malayalam speeches & intro/outro sheet
├── debate/
│   ├── arabic/ai-blessing-or-threat/      # Arabic Munāḍharah pack (FOR Team)
│   └── malayalam/AI-blessing-or-threat/   # Malayalam Munāḍharah pack (AGAINST Team) + DOCX/PDF
├── Conversation/Arabic/                   # Dramatic Arabic dialogues (Ḥiwār) & PDFs
├── Poem/Malayalam/                        # Malayalam poetry (ai-kaalam.md)
├── Song/                                  # Nasheed & Urdu Naʿt archive
├── games/word-fight/arabic/               # Word Fight Arabic rules & verb sheet
├── scripts/                               # lint_transliteration.py & markdown_to_docx.py
├── .github/copilot-instructions.md        # Concise IDE / Copilot quick reference
└── .agents/skills/
    ├── kanz-al-tahqiq/                    # Editorial skill, references/, examples/, scripts/
    └── kanz-vocal-arts/                   # Optional TTS & audio mastering pipeline
```

</details>

## Contribute

Contributions can improve transcription, translation, references, formatting, navigation, and study notes. A careful correction with a clear source is more useful than a large untraceable rewrite.

1. **Look at the surrounding files.** Follow their folder structure, language labels, and source-note style.
2. **Open an issue for substantial work.** Describe the work, language, source or edition, and kind of review it needs. This helps avoid duplicated effort.
3. **Make a focused change.** Keep the original text, translation, and commentary distinguishable. Preserve Arabic spelling and right-to-left handling unless the change is specifically correcting them.
4. **Document provenance.** Include author, title, edition, publisher, page or section, and a stable URL where available. Say when a translation or vocalization is machine-assisted or still awaiting review.
5. **Check rights before submitting.** Do not add a modern edition, translation, scan, or other protected material unless you have permission or a clear legal basis to share it.
6. **Open a pull request.** Summarize what changed, cite the evidence, identify any uncertain readings, and note whether specialist review is still needed.

Small fixes—typos, broken links, missing metadata, and clear source corrections—can go straight to a pull request. Start with [GitHub Issues](https://github.com/NavarMP/Kanz-al-Tahqiq/issues/new).

### Useful contribution types

- Verify text against a named edition and record page references.
- Review Arabic transcription, vocalization, or Malayalam and English translations.
- Add a glossary, index, cross-reference, or carefully sourced example.
- Improve heading structure, accessibility, links, or right-to-left rendering.
- Report an error with the file path, passage, proposed correction, and source.

## AI-agent navigation and tooling

Contributors and AI coding assistants working in this repository can navigate directly to the file tailored to their task:

- **[AGENTS.md](AGENTS.md):** Operational contract for coding agents—directory routing, layer boundaries, synchronized file pairs, verification commands, and PR hygiene.
- **[llms.txt](llms.txt):** Curated plain-text index guiding LLMs and MCP tools to primary texts, standards, and scripts.
- **[SKILL.md](SKILL.md)** *(synchronized with [.agents/skills/kanz-al-tahqiq/SKILL.md](.agents/skills/kanz-al-tahqiq/SKILL.md))*:** Detailed scholarly editorial rules for RTL wrappers, *Tashkīl*, citations (Quran.com, Sunnah.com, Shamela.ws, Al-Diwan, AdabWorld), 5-column glossaries, Mermaid trees, quiz banks, and speeches/debates.
- **[.github/copilot-instructions.md](.github/copilot-instructions.md):** Concise IDE / GitHub Copilot quick reference.
- **[TRANSLITERATION_MASTER_SHEET.md](TRANSLITERATION_MASTER_SHEET.md) & [PROMPT_MASTER_SHEET.md](PROMPT_MASTER_SHEET.md):** Authoritative romanization matrix and 15 ingestion/formatting prompt templates.
- **[Kanz Vocal Arts Skill](.agents/skills/kanz-vocal-arts/SKILL.md):** Optional TTS synthesis and FFmpeg audio mastering pipeline.
- **Automated Verification Scripts:** Run `scripts/lint_transliteration.py`, `.agents/skills/kanz-al-tahqiq/scripts/validate_markdown_rtl.py`, `.agents/skills/kanz-al-tahqiq/scripts/validate_citations.py`, `.agents/skills/kanz-al-tahqiq/scripts/check_verse_meter.py`, and domain-specific checkers under `Texts/*/scripts/` (see `AGENTS.md` for baseline notes).

## Open collaboration and licensing

The repository is **public and open to contributions**. However, there is currently no `LICENSE` file. Public visibility on GitHub does not by itself grant permission to reuse or redistribute the repository's original material.

This collection includes historical works, edition-specific text, translations, notes, and speech drafts, and the rights can differ from one layer to another. Please check the source notes and do not assume a blanket reuse license. A formal open-source or open-content license should be added only after the maintainer has reviewed the rights for the material it would cover.

Until then, treat the repository as publicly viewable with reuse rights **not yet specified**. Contributors should include only material they have the right to share. If you can help document editions or rights, please open an issue.

## Analytics

### Repository activity

The badges at the top report live GitHub stars, forks, watchers, open issues, and the last commit. They update as GitHub records change; they are activity signals, not measures of scholarly quality or review.

### Collection snapshot

| Measure | Current snapshot |
|---|---:|
| Total Markdown documents (excluding `.git/`) | 524 |
| Content Markdown documents across collection trees | 501 |
| Study vaults under `Texts/` | 10 — Qurʾān, Adhkār & Awrād, Fiqh, Manṭiq, Naḥw, Ṣarf, Balāghah, Taṣawwuf, Khuṭab, Favorites |
| Languages represented | 3 primary (Arabic, English, Malayalam) + Urdu naʿt |
| Top-level content directories | 8 — `Texts`, `Articles`, `speech`, `debate`, `Conversation`, `Poem`, `Song`, `games` |
| Python utility and verification scripts | 38 |

Counts describe the current repository layout and will change as the collection grows. Source coverage, review status, and edition completeness are tracked locally in files such as [`Texts/Sarf/SOURCE_COVERAGE.md`](Texts/Sarf/SOURCE_COVERAGE.md) rather than in a single central ledger across all directories.

## Sources and editorial notes

Source information is recorded in the documents when known. The following references are explicitly used or described in the current collection:

### Texts and editions

- *The Holy Qurʾān*: Uthmani script derived from the [Tanzil Project](https://tanzil.net) (Creative Commons Attribution 3.0), organized with 604-page Medina Muṣḥaf markers in [Texts/quran/README.md](Texts/quran/README.md).
- *Fatḥ al-Muʿīn*: [Shamela, book 11327](https://shamela.ws/book/11327). Its file identifies the base text of *Qurrat al-ʿAyn* using [Islamic Portal 360](https://fiqh.islamicportal360.com/en/book/9011327/).
- *Taṣrīḥ al-Manṭiq*: the English study guide says it compares the supplied Arabic text with the fourth edition from Jamia Islamia Hind, dated 15 May 2019. The supplied Arabic file itself does not include a full bibliographic record.
- *Alfiyyah Ibn Mālik*: the poem file does not yet identify a source edition. Its separate [study sheet for *Sharḥ al-Khulāṣah al-Alfiyyah*](Texts/Nahw/alfiyyah/Sharh/Sharh-alfiyyah-by-makhdumayn.md) identifies the commentary's shaykhs as Zayn al-Dīn al-Kabīr al-Makhdūmī and his son ʿAbd al-ʿAzīz al-Makhdūmī, and names a revised edition from Capital International Books, Calicut, compiled and arranged by Muḥammad Sālim al-Burhānī. Please help add a verified source record for the poem itself.
- *Ṣarf working texts* (*Mīzān*, *Ajnās al-Ṣughrā*, *Ajnās al-Kubrā*, *Zanjān*): OCR working transcriptions mapped to source PDF scans in [Texts/Sarf/SOURCE_COVERAGE.md](Texts/Sarf/SOURCE_COVERAGE.md); most pages remain uncollated.
- *Hidāyat al-Adhkiyāʾ*: 188 couplets by Shaykh Zayn al-Dīn al-Makhdūm I, maintained as a repaired reading edition against attached print scans and digital cross-checks in [Texts/Tasawwuf/Adhkiyah/README.md](Texts/Tasawwuf/Adhkiyah/README.md).
- *Dīwān Khuṭab Ibn Nubātah*: transcribed from the 2012 Kuwait Ministry of Awqaf edition (*Silsilat al-Rawāfid*, ed. Yāsir Muḥammad Khayr al-Miqdād), noted in [Texts/khutuba/khutuba-al-nubatiyah.md](Texts/khutuba/khutuba-al-nubatiyah.md).

### Research and speech references

- The logic notes cite the *Stanford Encyclopedia of Philosophy* on [medieval theories of the syllogism](https://plato.stanford.edu/entries/medieval-syllogism/), [Porphyry](https://plato.stanford.edu/entries/porphyry/), and [Ibn Sina](https://plato.stanford.edu/entries/ibn-sina/).
- The speeches cite sources inline, including the [Qur'an](https://quran.com/), [Sunnah.com](https://sunnah.com/), [Ibn ʿAṭāʾ Allāh's *al-Ḥikam*](https://www.themathesontrust.org/papers/islam/ibnataallah-hikam.pdf), and literary sources such as [Folger Shakespeare Library](https://www.folger.edu/explore/shakespeares-works/the-merchant-of-venice/) and the [Poetry Foundation](https://www.poetryfoundation.org/poems/45536/ode-intimations-of-immortality-from-recollections-of-early-childhood).
- Prefer the references inside each document for passage-level citations, translation details, and context; this README is only an overview.

## Maintainer

**Muḥammed Navār** — founder and maintainer · [GitHub profile](https://github.com/NavarMP)

The repository history currently credits the project to this maintainer. Additional contributors are welcome and should be credited through GitHub's contribution history and document acknowledgements where appropriate.

## Quick links

- [Browse all files](https://github.com/NavarMP/Kanz-al-Tahqiq/tree/main)
- [Read the study texts](Texts/)
- [Read the articles](Articles/)
- [Read the speeches](speech/)
- [Read the debates](debate/)
- [AI agent instructions (AGENTS.md)](AGENTS.md)
- [LLM discovery index (llms.txt)](llms.txt)
- [Editorial skill guide (SKILL.md)](SKILL.md)
- [Copilot quick reference](.github/copilot-instructions.md)
- [Master Prompt Engineering Playbook](PROMPT_MASTER_SHEET.md)
- [Arabic-English Transliteration Master Sheet](TRANSLITERATION_MASTER_SHEET.md)
- [Open an issue or suggest a source](https://github.com/NavarMP/Kanz-al-Tahqiq/issues/new)
- [View pull requests](https://github.com/NavarMP/Kanz-al-Tahqiq/pulls)
- [Project maintainer: Muḥammed Navār](https://github.com/NavarMP)
- **Telegram / other community channel:** no verified project channel is currently linked in this repository. If one is established, add its official URL here.

<div align="center">
  <sub>Careful texts. Visible sources. Shared study.</sub>
</div>
