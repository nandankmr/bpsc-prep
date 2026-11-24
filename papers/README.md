# BPSC CCE previous papers (official)

Downloaded 24 Nov 2026 from the official BPSC site: https://bpsc.bihar.gov.in/question-booklets/ (Combined Competitive Examinations (CCE), then the exam number, then the stage). Each paper has questions in both English and Hindi. The scanned PDFs have no searchable text.

## Prelims (General Studies, 150 MCQs, 2 h)
| Cycle | File | Note |
|---|---|---|
| 71st (2025) | [prelims/71st-prelims-GS.pdf](prelims/71st-prelims-GS.pdf) | 4 options, ⅓ negative marking |
| 70th (2024) | [prelims/70th-prelims-GS-13Dec2024.pdf](prelims/70th-prelims-GS-13Dec2024.pdf) | Main sitting |
| 70th (2025) | [prelims/70th-prelims-GS-04Jan2025-reexam.pdf](prelims/70th-prelims-GS-04Jan2025-reexam.pdf) | Re-exam held for one centre |
| 69th (2023) | [prelims/69th-prelims-GS.pdf](prelims/69th-prelims-GS.pdf) | Text-searchable |
| 68th (2023) | [prelims/68th-prelims-GS.pdf](prelims/68th-prelims-GS.pdf) | |

## Mains (descriptive)
| Cycle | GS 1 | GS 2 | Essay | General Hindi |
|---|---|---|---|---|
| 71st | [GS1](mains/71st-mains-GS1.pdf) | [GS2](mains/71st-mains-GS2.pdf) | [Essay](mains/71st-mains-Essay.pdf) | [Hindi](mains/71st-mains-General-Hindi.pdf) |
| 70th | [GS1](mains/70th-mains-GS1.pdf) | [GS2](mains/70th-mains-GS2.pdf) | [Essay](mains/70th-mains-Essay.pdf) | [Hindi](mains/70th-mains-General-Hindi.pdf) |
| 69th | [GS1](mains/69th-mains-GS1.pdf) | [GS2](mains/69th-mains-GS2.pdf) | [Essay](mains/69th-mains-Essay.pdf) | [Hindi](mains/69th-mains-General-Hindi.pdf) |
| 68th | [GS1](mains/68th-mains-GS1.pdf) | [GS2](mains/68th-mains-GS2.pdf) | [Essay](mains/68th-mains-Essay.pdf) | [Hindi](mains/68th-mains-General-Hindi.pdf) |

**Not downloaded:**
- Optional-subject papers (pass/fail only; get the one for your subject once you've chosen it)
- The 66th and 67th papers (also on the site)

**Answer keys:** the official final keys are in [answer-keys/](answer-keys/). Each PDF lists every booklet series; ours are 68th A, 69th A, 70th E, 70th re-exam I, 71st E. The answers are also attached to every prelims question in the catalog.

## How to use these
1. **This week:** sit the 71st prelims under timed conditions (2 h) to get a baseline. Don't study for it first.
2. **Read through all 4 mains GS1 papers** (just read, don't answer them). You'll see the same themes repeat, Bihar especially.
3. Later, use them topic-wise: after finishing a topic, find every question on it across these papers.

---

## Searchable catalog (built 24 Nov 2026)
The scans were OCR'd with macOS Vision, using `tools/ocr.swift` (English only). They were then split into individual questions, cleaned against the page images, and tagged by subject and topic.

| Path | What it is |
|---|---|
| [catalog/INDEX.md](catalog/INDEX.md) | Overview: question counts by subject × exam, most-asked topics, OCR caveats |
| [catalog/STUDY-PRIORITY.md](catalog/STUDY-PRIORITY.md) | Syllabus buckets ranked by expected marks per hour (`python3 tools/priority.py`) |
| [catalog/REPEATS.md](catalog/REPEATS.md) | Which questions and themes repeat across years |
| [catalog/by-subject/](catalog/by-subject/) | One file per subject, grouped by topic. Each id links to its PDF page. Use these for topic-wise previous-year practice. |
| `catalog/questions.jsonl` | **1,055 questions**, one JSON object per line. This is the source of truth. The fields are described in [`../tools/TAGGING.md`](../tools/TAGGING.md). |
| `catalog/*.tagged.jsonl` | The per-paper files the catalog is built from |
| `text/` | Raw OCR text per paper |
| `answer-keys/` | Official BPSC final answer keys and their notices. Load them into the catalog with `python3 tools/add_answers.py`, then rebuild. |

Rebuild after editing a `.tagged.jsonl` with `python3 tools/build_catalog.py`. To add a new paper (e.g. the 72nd), OCR it with `tools/ocr.swift`, then tag it to the TAGGING.md scheme.

**Known gaps:**
- The 4 **General Hindi** papers aren't OCR'd, because Vision can't read Hindi. Use the PDFs.
- **90 entries** have an `ocr_note`. Most are mains data-interpretation questions whose table or chart is only in the PDF; a few are prelims figure questions.
- Mains has no official answers. BPSC doesn't publish model answers for written papers.

---

## हिंदी / Hindi (added 24 Nov 2026)
Every BPSC paper prints each question in English and Hindi. The Hindi side was OCR'd with Tesseract (`tools/ocr_hi.sh`; raw text in `text-hi/`), then **paired with its English twin and transcribed from the page images**. Every question in the catalog now carries BPSC's own Hindi (`question_hi`, `options_hi`).

| Path | What it is |
|---|---|
| [catalog/by-subject-hi/](catalog/by-subject-hi/) | **Hindi PYQ bank**: all 1,055 questions in BPSC's own Hindi, by subject (विषय) and topic, with answers hidden (उत्तर देखें) |
| [catalog/glossary.md](catalog/glossary.md) | **467 English → Hindi exam terms** exactly as BPSC printed them, with alternative forms where BPSC used more than one |
| `text-hi/` | Raw Hindi OCR per paper, including the 4 General Hindi papers |

**Known limits:**
- Terms in the glossary sometimes appear in the inflected form they had in the question (e.g. "सतत विकास लक्ष्यों").
- Transcription from images was spot-checked: 4 of 5 entries were exact and 1 had a single-word slip, which is fixed.
- Report any error you find. The source of truth is the page image.

---

## Official syllabus
- [syllabus/cce-syllabus-2025.pdf](syllabus/cce-syllabus-2025.pdf): the official BPSC CCE syllabus (bpsc.bihar.gov.in, dated 10 Apr 2025), including every optional subject
- [syllabus/gs-syllabus-official.md](syllabus/gs-syllabus-official.md): the General Studies part, verbatim English
- [syllabus/SYLLABUS-MAP.md](syllabus/SYLLABUS-MAP.md): **every syllabus item mapped to our docs and plan weeks, with gaps and fixes**

