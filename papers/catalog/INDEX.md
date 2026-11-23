# BPSC CCE question catalog

**1055 questions** from the official 68th–71st papers (prelims GS plus mains GS1, GS2 and Essay). Source of truth: `questions.jsonl` (one JSON per line; the schema is in `../../tools/TAGGING.md`). Rebuild with `python3 tools/build_catalog.py`.

P = Prelims, M = Mains. The 70th prelims counts both sittings (Dec 2024 and the Jan 2025 re-exam).

| Subject | 68th P | 69th P | 70th P | 71st P | 68th M | 69th M | 70th M | 71st M | Total |
|---|---|---|---|---|---|---|---|---|---|
| [History](by-subject/History.md) | 35 | 41 | 77 | 33 | 9 | 9 | 9 | 11 | 224 |
| [Geography](by-subject/Geography.md) | 19 | 19 | 36 | 17 | 3 | 7 | 7 | 3 | 111 |
| [Polity](by-subject/Polity.md) | 9 | 14 | 26 | 14 | 13 | 12 | 14 | 9 | 111 |
| [Economy](by-subject/Economy.md) | 20 | 15 | 37 | 15 | 5 | 3 | 0 | 6 | 101 |
| [General Science](by-subject/General-Science.md) | 29 | 21 | 51 | 26 | 0 | 0 | 0 | 0 | 127 |
| [Science & Tech](by-subject/Science-and-Tech.md) | 5 | 9 | 7 | 6 | 8 | 8 | 8 | 9 | 60 |
| [Environment](by-subject/Environment.md) | 4 | 7 | 4 | 11 | 1 | 1 | 2 | 1 | 31 |
| [Current Affairs](by-subject/Current-Affairs.md) | 19 | 14 | 43 | 18 | 4 | 3 | 4 | 6 | 111 |
| [Mental Ability](by-subject/Mental-Ability.md) | 10 | 10 | 19 | 10 | 21 | 20 | 21 | 20 | 131 |
| [Essay](by-subject/Essay.md) | 0 | 0 | 0 | 0 | 12 | 12 | 12 | 12 | 48 |

**Bihar-specific:** 164 questions (16%)

## Most-asked topics

| Subject | Topic | Questions |
|---|---|---|
| Mental Ability | Data Interpretation | 82 |
| History | Freedom Movement | 11 |
| Current Affairs | Sports | 10 |
| Current Affairs | Awards | 9 |
| Mental Ability | Coding-Decoding | 7 |
| Polity | Panchayati Raj | 7 |
| Essay | Regional Proverb | 7 |
| Science & Tech | Space Missions | 6 |
| Polity | Fundamental Rights | 5 |
| History | Champaran Satyagraha | 5 |
| History | Quit India Movement | 5 |
| History | Constitutional Development | 5 |
| History | Indian National Congress | 5 |
| Economy | Bihar Agriculture | 5 |
| History | Tribal Movements | 5 |
| History | Revolt of 1857 | 5 |
| Mental Ability | Direction Sense | 4 |
| Mental Ability | Missing Number | 4 |
| Economy | Bihar Economy | 4 |
| History | Freedom Movement in Bihar | 4 |
| Current Affairs | Appointments | 4 |
| History | Ancient Bihar | 4 |
| Mental Ability | Number Series | 4 |
| Geography | Bihar Rivers | 4 |
| Polity | Basic Structure Doctrine | 4 |
| Geography | Monsoon | 4 |
| Mental Ability | Blood Relations | 3 |
| Current Affairs | G20 Summit | 3 |
| Economy | Foreign Trade | 3 |
| Polity | Directive Principles | 3 |
| Polity | Finance Commission | 3 |
| History | Modern India | 3 |
| Geography | Rivers | 3 |
| Geography | Minerals of Bihar | 3 |
| General Science | Sound | 3 |
| General Science | Medicinal Chemistry | 3 |
| General Science | Human Body | 3 |
| General Science | Plant Physiology | 3 |
| General Science | Plant Morphology | 3 |
| Geography | Minerals | 3 |

## OCR caveats (90)

- [📄 71st-prelims-GS.pdf, page 4](../prelims/71st-prelims-GS.pdf#page=4): grid figure given as row lists in question text; verified against page image
- [📄 71st-prelims-GS.pdf, page 12](../prelims/71st-prelims-GS.pdf#page=12): percentage in option A partly obscured by watermark; read as 15%
- [📄 71st-prelims-GS.pdf, page 40](../prelims/71st-prelims-GS.pdf#page=40): printed 'a time circuit' (possibly 'live circuit'); kept as printed
- [📄 70th-prelims-GS-13Dec2024.pdf, page 32](../prelims/70th-prelims-GS-13Dec2024.pdf#page=32): figure not captured (rectangle PQRS with internal lines, seen on page image)
- [📄 70th-prelims-GS-13Dec2024.pdf, page 46](../prelims/70th-prelims-GS-13Dec2024.pdf#page=46): figure transcribed from page image; number placement in crosses should be verified
- [📄 70th-prelims-GS-04Jan2025-reexam.pdf, page 4](../prelims/70th-prelims-GS-04Jan2025-reexam.pdf#page=4): figure not captured; options as printed
- [📄 70th-prelims-GS-04Jan2025-reexam.pdf, page 40](../prelims/70th-prelims-GS-04Jan2025-reexam.pdf#page=40): figure (Venn diagram with numbers 7, 3, 8, 10, 13, 12) not captured as a diagram
- [📄 68th-prelims-GS.pdf, page 8](../prelims/68th-prelims-GS.pdf#page=8): Stem reads 'tax industries' as printed in the paper; possibly a printing error.
- [📄 71st-mains-GS1.pdf, page 8](../mains/71st-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 8](../mains/71st-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 8](../mains/71st-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 8](../mains/71st-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 8](../mains/71st-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 6](../mains/71st-mains-GS1.pdf#page=6): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 6](../mains/71st-mains-GS1.pdf#page=6): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 6](../mains/71st-mains-GS1.pdf#page=6): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 6](../mains/71st-mains-GS1.pdf#page=6): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 6](../mains/71st-mains-GS1.pdf#page=6): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 12](../mains/71st-mains-GS1.pdf#page=12): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 12](../mains/71st-mains-GS1.pdf#page=12): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 12](../mains/71st-mains-GS1.pdf#page=12): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 12](../mains/71st-mains-GS1.pdf#page=12): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 12](../mains/71st-mains-GS1.pdf#page=12): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 10](../mains/71st-mains-GS1.pdf#page=10): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 10](../mains/71st-mains-GS1.pdf#page=10): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 10](../mains/71st-mains-GS1.pdf#page=10): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 10](../mains/71st-mains-GS1.pdf#page=10): data table/chart not captured in question text; see pdf page
- [📄 71st-mains-GS1.pdf, page 10](../mains/71st-mains-GS1.pdf#page=10): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 6](../mains/70th-mains-GS1.pdf#page=6): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 7](../mains/70th-mains-GS1.pdf#page=7): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 7](../mains/70th-mains-GS1.pdf#page=7): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 7](../mains/70th-mains-GS1.pdf#page=7): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 7](../mains/70th-mains-GS1.pdf#page=7): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 5](../mains/70th-mains-GS1.pdf#page=5): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 5](../mains/70th-mains-GS1.pdf#page=5): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 5](../mains/70th-mains-GS1.pdf#page=5): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 5](../mains/70th-mains-GS1.pdf#page=5): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 5](../mains/70th-mains-GS1.pdf#page=5): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 6](../mains/70th-mains-GS1.pdf#page=6): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 10](../mains/70th-mains-GS1.pdf#page=10): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 10](../mains/70th-mains-GS1.pdf#page=10): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 10](../mains/70th-mains-GS1.pdf#page=10): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 11](../mains/70th-mains-GS1.pdf#page=11): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 11](../mains/70th-mains-GS1.pdf#page=11): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 8](../mains/70th-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 8](../mains/70th-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 8](../mains/70th-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 9](../mains/70th-mains-GS1.pdf#page=9): data table/chart not captured in question text; see pdf page
- [📄 70th-mains-GS1.pdf, page 9](../mains/70th-mains-GS1.pdf#page=9): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 5](../mains/69th-mains-GS1.pdf#page=5): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 5](../mains/69th-mains-GS1.pdf#page=5): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 5](../mains/69th-mains-GS1.pdf#page=5): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 6](../mains/69th-mains-GS1.pdf#page=6): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 6](../mains/69th-mains-GS1.pdf#page=6): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 4](../mains/69th-mains-GS1.pdf#page=4): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 4](../mains/69th-mains-GS1.pdf#page=4): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 4](../mains/69th-mains-GS1.pdf#page=4): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 4](../mains/69th-mains-GS1.pdf#page=4): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 4](../mains/69th-mains-GS1.pdf#page=4): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 8](../mains/69th-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 8](../mains/69th-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 8](../mains/69th-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 8](../mains/69th-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 8](../mains/69th-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 7](../mains/69th-mains-GS1.pdf#page=7): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 7](../mains/69th-mains-GS1.pdf#page=7): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 7](../mains/69th-mains-GS1.pdf#page=7): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 7](../mains/69th-mains-GS1.pdf#page=7): data table/chart not captured in question text; see pdf page
- [📄 69th-mains-GS1.pdf, page 7](../mains/69th-mains-GS1.pdf#page=7): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 5](../mains/68th-mains-GS1.pdf#page=5): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 5](../mains/68th-mains-GS1.pdf#page=5): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 5](../mains/68th-mains-GS1.pdf#page=5): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 6](../mains/68th-mains-GS1.pdf#page=6): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 6](../mains/68th-mains-GS1.pdf#page=6): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 4](../mains/68th-mains-GS1.pdf#page=4): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 4](../mains/68th-mains-GS1.pdf#page=4): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 4](../mains/68th-mains-GS1.pdf#page=4): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 4](../mains/68th-mains-GS1.pdf#page=4): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 4](../mains/68th-mains-GS1.pdf#page=4): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 4](../mains/68th-mains-GS1.pdf#page=4): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 8](../mains/68th-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 8](../mains/68th-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 8](../mains/68th-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 8](../mains/68th-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 8](../mains/68th-mains-GS1.pdf#page=8): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 6](../mains/68th-mains-GS1.pdf#page=6): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 7](../mains/68th-mains-GS1.pdf#page=7): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 7](../mains/68th-mains-GS1.pdf#page=7): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 7](../mains/68th-mains-GS1.pdf#page=7): data table/chart not captured in question text; see pdf page
- [📄 68th-mains-GS1.pdf, page 7](../mains/68th-mains-GS1.pdf#page=7): data table/chart not captured in question text; see pdf page
