# Question catalog: tagging scheme

Each question is one JSON object per line (JSONL), UTF-8, written with `ensure_ascii=False`.

## Fields
| Field | Type | Notes |
|---|---|---|
| `id` | str | `71-P-032` (prelims), `71-M-GS1-2a` (mains: paper + question + sub-part), `71-M-ESSAY-1-2` (essay: section-topic) |
| `exam` | int | 68, 69, 70, 71 |
| `stage` | str | `prelims` / `mains` |
| `paper` | str | `GS` (prelims), `GS1`, `GS2`, `ESSAY` |
| `sitting` | str | Only for the 70th prelims: `2024-12-13` or `2025-01-04` (re-exam). Otherwise omit. |
| `qno` | str | As printed: `32`, `2a`, `4c` |
| `question` | str | Cleaned English text. Fix obvious OCR errors (e.g. `ongof` → `one of`, stray watermark digits like `445`). Never invent content. |
| `options` | obj | `{"A": …, "B": …, "C": …, "D": …}` for prelims; omit for mains |
| `marks` | int | Mains only, if printed |
| `answer` | str | Prelims only. The official final key: `A`–`E`, or `Deleted` if BPSC dropped the question. Added by `tools/add_answers.py`. |
| `answer_note` | str | Prelims only, when present: BPSC's explanation from the final key (usually its reply to an objection) |
| `subject` | str | Exactly one value from the list below |
| `topic` | str | Short, specific, Title Case, e.g. `Freedom Movement`, `Rivers`, `Fundamental Rights`, `Human Body`, `Coding-Decoding`, `Awards` |
| `bihar` | bool | true if the question is about Bihar (history, places, schemes, people, economy) |
| `pdf` | str | Path relative to `papers/`, e.g. `prelims/71st-prelims-GS.pdf` |
| `page` | int | PDF page the English text came from |
| `ocr_note` | str | Only when something is still uncertain after checking the image (e.g. `table/figure not captured`, `option C unreadable`). Otherwise omit. |

## Hindi fields (from BPSC's own bilingual papers)
| Field | Type | Notes |
|---|---|---|
| `question_hi` | str | BPSC's printed Hindi version of the question, cleaned of OCR noise. **Never translate it yourself.** If the Hindi is unreadable even on the page image, leave it out and set `hi_note`. |
| `options_hi` | obj | `{"A": …}`, the Hindi options as printed (numbers and English names may stay as printed) |
| `hi_page` | int | The PDF page the Hindi came from |
| `hi_note` | str | Only when something is uncertain, e.g. `option C partly hidden by watermark` |

**Glossary** (`papers/catalog/glossary.jsonl`): one exam term per line, `{"en": "Indian Councils Act", "hi": "भारतीय परिषद अधिनियम", "alt_hi": [], "subject": "History", "source": ["69-M-GS1-1a"], "basis": "bpsc"}`.
- `basis` is `bpsc` when the term was taken from BPSC's own papers (the preferred source), or `ncert`, `book` or `other` when it was added later from those sources, with a note.
- If BPSC used two Hindi forms, the most frequent one goes in `hi`, and the others go in `alt_hi`.

## `subtopic`: one fixed study bucket per question (use exactly these codes)
These match the syllabus and standard book chapters, and the study-priority ranking is built on them. Pick the bucket you'd **study** to answer the question. A Bihar-specific question goes to the Bihar bucket of its subject.

| Code | Bucket |
|---|---|
| H1 | Ancient India: IVC, Vedic, Mahajanapadas, Maurya, Gupta, post-Gupta, South India |
| H2 | Ancient Bihar and religions: Magadh, Buddhism, Jainism, Nalanda and Vikramashila, Pala |
| H3 | Medieval India: Sultanate, Mughals, Vijayanagara, Marathas, Bhakti/Sufi, Sher Shah |
| H4 | Colonial rule: British expansion, administration, economy, land revenue, education, press, social reform (including Bihar) |
| H5 | 1857 revolt, tribal and peasant movements (Santhal, Birsa, Kunwar Singh, Kisan Sabha outside Bihar context) |
| H6 | National movement 1885–1947: INC, moderates and extremists, Gandhi, constitutional development, partition |
| H7 | Freedom movement in Bihar: Champaran, Kisan Sabha, Non-Cooperation/Quit India in Bihar, JP, Bihar leaders, formation of Bihar |
| H8 | Art and culture: architecture, painting (Madhubani, Patna Kalam), festivals (Chhath), literature, language, GI crafts |
| G1 | Physical geography: earth, rocks, plate tectonics, atmosphere, climate types, oceans |
| G2 | World geography: continents, countries, straits, world rivers, mountains, places |
| G3 | Indian physical geography: physiography, rivers, monsoon/climate, soils, vegetation, latitudes |
| G4 | Indian economic/human geography: agriculture, crops, minerals, industries, transport, ports, population, urbanisation, migration |
| G5 | Bihar geography: physiography, rivers, climate, soils, crops (makhana), minerals, population, urbanisation, migration |
| P1 | Constitution basics: making, preamble, sources, schedules, amendments, basic structure |
| P2 | Fundamental rights, DPSP, fundamental duties |
| P3 | Union executive and Parliament: President, PM, Council of Ministers, Lok/Rajya Sabha, bills, speaker |
| P4 | State executive and legislature: Governor, CM, state legislature (including Bihar) |
| P5 | Judiciary: SC, HC, judicial review, writs, collegium |
| P6 | Panchayati Raj and urban local bodies (73rd/74th) |
| P7 | Constitutional/statutory bodies and federalism: EC, Finance Commission, CAG, centre-state relations, emergency |
| P8 | Politics and governance issues: caste, coalition, criminalisation, reservation, UCC, ONOE, e-governance, Bihar politics |
| E1 | Macro basics: national income, GDP, inflation, fiscal policy, budget, taxation |
| E2 | Money and banking: RBI, banks, monetary policy, financial markets |
| E3 | Planning, reforms, poverty, employment, social sector, central schemes |
| E4 | Indian agriculture and industry: farm policy, MSME, PLI, food processing, infrastructure |
| E5 | External sector: trade, FDI, forex, WTO, trade agreements |
| E6 | Bihar economy: Bihar Economic Survey, budget, GSDP, Bihar agriculture/industry/power, Bihar schemes |
| S1 | Physics |
| S2 | Chemistry |
| S3 | Biology: human body, health, diseases, nutrition, vaccines |
| S4 | Biology: plants, cells, genetics, classification |
| T1 | Space and defence technology |
| T2 | IT, computers, AI, cyber, telecom |
| T3 | Energy, materials, nano, biotech, emerging tech |
| T4 | S&T in development and policy: indigenisation, STEM, technology in Bihar |
| V1 | Ecology and biodiversity: protected areas, species, biosphere reserves |
| V2 | Climate change, pollution, conservation, renewable energy, climate conferences |
| C1 | National current affairs: events, schemes in news, reports and indices, appointments |
| C2 | International current affairs: organisations, summits, conflicts, foreign relations |
| C3 | Awards, sports, persons, books, days |
| C4 | Bihar current affairs: Bihar events, schemes, rankings in news |
| M1 | Arithmetic: percentages, ratio, average, age, profit, time, mensuration, numbers |
| M2 | Reasoning: coding, series, directions, blood relations, ranking, analogy, odd-one-out, Venn, clocks, calendars, figures |
| M3 | Data interpretation: tables and charts (mains GS1 Q7–8) |
| X1 | Essay: philosophical or proverb-based topic |
| X2 | Essay: society, education, women, culture |
| X3 | Essay: economy, agriculture, development |
| X4 | Essay: science, technology, environment |
| X5 | Essay: nation, polity, security, world |

## `subject` values (use exactly these)
- `History`: ancient, medieval, modern, art and culture
- `Geography`: physical, Indian, world, Bihar geography
- `Polity`: constitution, governance, rights, local bodies
- `Economy`: macro, banking, budget, schemes (economic), Bihar economy
- `General Science`: textbook physics, chemistry, biology
- `Science & Tech`: applied/current technology, space, defence, IT, biotech
- `Environment`: ecology, biodiversity, climate, conservation
- `Current Affairs`: events, awards, sports, reports, indices, appointments, recent schemes. Use this only when the question is mainly about a recent event; a static fact goes under its subject.
- `Mental Ability`: arithmetic, reasoning, data interpretation, statistics questions
- `Essay`: mains essay topics only
