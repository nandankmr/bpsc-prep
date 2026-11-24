# Current-affairs digest design (Fable, 24 Nov 2026)

*Adopted with changes: about 16 pages and about 60 items (not 24 pages and 80 items). The binding rules are in `CLAUDE.md`. This file holds the reasoning and the layout mock-ups.*

Basis: the brief, 32 sampled C1–C4 questions from `papers/catalog/questions.jsonl`, the H6 topic doc and `tools/doc.css`. **All mock-up data below is invented** (names, numbers, places, "20XX"); only the layout is the point.

**The core idea.** The exam asks for one token per fact: a name, a place, a number, a rank, a date. So the unit of the digest is a **question-shaped fact**, not a news story. Every item is written so that the bold token is the answer to the likely MCQ, the wrong options a setter would use sit beside it, and one line ties it to static syllabus. Prose is reserved for the 3–4 issues a month that can become a mains answer.

## 1. Structure of a monthly digest (cap: 24 A4 pages, 70–80 items)

| # | Section | Pages | Items | Why here |
|---|---|---|---|---|
| 0 | Cover: **Top 20 of the month** + revision tracker | 1 | (20 repeats) | The 20 one-liners a reader with 15 minutes must get. First retrieval cue. |
| 1 | **Bihar** | 3 | 12–14 | First, although only 12% of MCQs: no national PDF covers it, it also feeds the mains Bihar questions, and page 2 gets the freshest attention. Over-sample it. |
| 2 | **Awards, sports, people** (awards, books, sports, appointments, obituaries, days) | 4 | 24–26 | 32% of MCQs, almost pure table material. Cheap pages, high yield. |
| 3 | **National** (schemes, bills, indices, reports, science/space/defence, GI tags) | 5 | 20–22 | 31%. |
| 4 | **International** (summits, hosts, exercises, heads of state, world bodies) | 3 | 14–16 | 26%. |
| 5 | **Mains briefs**: 3–4 issues, one page each (one always Bihar) | 4 | 3–4 | The only prose. Kept apart so prelims readers can skip and mains readers can find it. |
| 6 | **Recall**: 25 MCQs, Look-back quiz, "What changed" box, answers | 4 | — | Retrieval last, answers on a separate page. |

Opinions behind this:

- **Four content sections that mirror your own catalog codes** (C4, C3, C1, C2), not six or ten. Science, economy, environment and defence are *sub-headings inside National/International*, because the papers do not treat them as separate blocks and every extra section costs a reader a decision. If your current plan has six content sections, merge down.
- **Inside a section, group by item type, never by date.** All awards together, all indices together. A setter writes "which award", not "what happened on the 14th".
- **Item counts follow exam weight**, with Bihar deliberately above its 12%.
- **Hard cap of 80 items.** Coaching PDFs lose because they have 300. The editorial test for inclusion: *can I write a plausible BPSC MCQ on it whose answer is one token?* If not, it is out, or it is a mains brief.
- **Three tiers, visible in the margin:** ★★ (Top 20, on the cover), ★ (the next ~25), unmarked (the rest). Last-month readers read only ★★ and ★.
- **Every item has a stable ID** `2611-B07` (yymm-section-number; B, P, N, I). Same ID in the Hindi edition, the quarterly compendium and the answer key ("see 2611-B07").

## 2. Layout patterns by item type

Two shapes only. **Table rows** for facts that are a tuple (award, sport result, appointment, index, day, exercise, GI tag). **Fact cards** for things with moving parts (scheme, project, summit, mission, Bihar item). Fixed columns per type, same order every month, so the eye learns where the answer lives. **The right-most column is always the answer side**, so a folded sheet can cover it for recall.

Marker vocabulary (text glyphs, they survive black-and-white photocopying): ★★/★ tier · ⟳ holder fact that will change · ≠ don't confuse with · ⚓ static link · 🅱 Bihar angle.

### 2.1 Awards and books (table)

```markdown
| ID | Award (given by; for) | 20XX winner | ≠ Don't confuse |
|---|---|---|---|
| ★★ P01 | **Saraswati Lekhan Samman** (Ministry of Culture; Hindi fiction) | **Meera Kashyapi**, for the novel *Nadi ke Paar* | Last year: R. Dev Anand-Jha. Not the Jnanpith. |
| ★ P02 | **Global Earth Prize**, Asia region (a US foundation; grassroots environment) | **Tsering Wangmo-Rao**, Ladakh; glacier ponds | Six regions, one winner each. |
| P03 | **Harbour Prize for Translated Fiction** | *The Salt Lamp*, by **Ilse Varga**; tr. from Kannada by **D. Prabhu** | First Kannada win. Author and translator share the prize. |
```

Rules: book title and author both bold only if both are askable; always give the previous winner or the nearest sound-alike award in the ≠ column, since that is where options (B)–(D) come from.

### 2.2 Sports (table + a number strip)

```markdown
| ID | Event | Where / when | Result | ≠ / next |
|---|---|---|---|---|
| ★★ P09 | 41st National Junior Athletics | **Ranchi**, Oct 20XX | Bihar: **2 gold, 1 silver, 4 bronze** (7 medals, rank 9) | Topper: Haryana. Last year Bihar won 3. |
| ★ P10 | Asian Kabaddi Cup (men) | **Busan**, South Korea | **India** beat Iran 38–31 | India's **9th** title. Next host: Dhaka. |
| P11 | World Wrestling qualifiers | Istanbul | **Ravi Tomar-Singh**, 61 kg freestyle, quota won | Not 57 kg (that was the 20XX quota). |

> **Numbers to hold:** Bihar's bronze **4** · India's kabaddi titles **9** · weight class **61 kg**
```

BPSC asks medal *counts* and *weight categories*. Any number in a sports row is repeated in the "Numbers to hold" strip under the table.

### 2.3 Appointments and people (table, all ⟳)

```markdown
| ID | Post | New holder (from) | Replaced | ⚓ Static |
|---|---|---|---|---|
| ★★ P15 ⟳ | Chairman, ISRO | **Dr. A. Venkat-Rao** (12 Nov 20XX) | S. Placeholder | Reports to Dept. of Space, under the PM. |
| ★ P16 ⟳ | Chief Secretary, Bihar 🅱 | **Anita Kumari-Sinha**, IAS 19XX batch | R. K. Example | Appointed by the state government. |
| P17 ⟳ | Prime Minister of Norlandia | **Elin Marsk** | J. Holt | Capital: Vesterby. Currency: krona. |
```

Every ⟳ row is copied into the Holders Register (section 4). Obituaries use the same table with "Known for" instead of "Replaced".

### 2.4 Schemes and bills (fact card)

```markdown
#### ★ N04 · PM Gram Urja Yojana <small>launched 3 Nov 20XX</small>
| | |
|---|---|
| **Ministry** | **New and Renewable Energy** (≠ Power) |
| **What** | Rooftop solar for **1 crore** rural homes; subsidy up to **₹45,000** |
| **Who gets it** | Households with a pucca roof and an electricity connection |
| **Type / period** | Central Sector, 20XX–20XX, outlay ₹18,000 cr |
> ⚓ Renewable energy targets, Geography G-energy doc · 🅱 Bihar target: 6 lakh homes; pilot in **Gaya** and **Nalanda**.

#### N05 · Digital Khel Regulation Bill, 20XX
| | |
|---|---|
| **Passed** | Lok Sabha 4 Nov; Rajya Sabha 9 Nov |
| **Does** | Bans **real-money** online games; promotes e-sports |
| **Regulator** | A new National Online Gaming Authority |
> ⚓ Polity: "betting and gambling" is a State List entry. *Mains hook: see Brief 2.*
```

Always the same four rows for a scheme: Ministry, What, Who, Type/period. "Which ministry launched" is a proven question form, so the ministry row is first and names the tempting wrong ministry.

### 2.5 Summits and exercises (table; host is the answer)

```markdown
| ID | Meeting / exercise | Host (city, country) | Edition, theme | ≠ / next |
|---|---|---|---|---|
| ★★ I01 | AI Safety Summit | **Lisbon**, Portugal | 4th; "AI for All" | Co-chair: India. Next: Nairobi. |
| ★ I02 | WTO Ministerial (MC15) | **Lima**, Peru | 15th | MC14 was in Yaoundé. HQ is Geneva. |
| I03 | Ex **SAGAR-MAITRI** (India–Japan, naval) | **Yokosuka**, Japan | 9th | ≠ Dharma Guardian (army, same pair). |
```

For exercises, the ≠ column always lists the other exercises with the same partner country. Two or more summits in a month get a small inline-SVG world strip with host cities dotted; place memory beats list memory.

### 2.6 Indices and reports (table with fixed slots)

```markdown
| ID | Index (released by) | Top | India | Bihar 🅱 | Bottom / note |
|---|---|---|---|---|---|
| ★★ N11 ⟳ | **SDG India Index** 20XX (**NITI Aayog**) | **Kerala** (79) | — | **28th of 28** (57, up 5) | Front-runners: 12 states |
| ★ N12 ⟳ | **Global Gender Gap Report** (**WEF**) | Iceland | **131 of 148** (was 129) | — | 4 pillars |
| N13 ⟳ | World Happiness Report (UN SDSN + Gallup) | Finland | 118 | — | Released 20 March |
```

Publisher, top, India's rank, Bihar's rank are the four askable slots; an empty slot shows "—" rather than disappearing. Always give last year's rank in brackets, since "improved or slipped" is a common statement-type option.

### 2.7 Bihar items (fact card with a district line and a map)

```markdown
#### ★★ B03 · Sone–Punpun Link Canal approved <small>Cabinet, 6 Nov 20XX</small>
| | |
|---|---|
| **Links** | Sone (at **Indrapuri** barrage) to Punpun |
| **Districts that benefit** | **Aurangabad, Arwal, Jehanabad, Patna** (4) |
| **Numbers** | 86 km; irrigates **1.2 lakh ha**; ₹3,400 cr; 60:40 Centre:State |
> ⚓ Bihar rivers: Sone is a right-bank tributary of the Ganga; Punpun rises in Palamu. · ≠ Kosi–Mechi link (north Bihar, Seemanchal).
> **Hook:** "**A-A-J-P**: *Aaj Pani*" (Aurangabad, Arwal, Jehanabad, Patna, south to north).

#### ★ B04 · GI tag for Magahi Tilkut
| | |
|---|---|
| **Product / place** | Sesame sweet, **Gaya** |
| **Bihar's GI count** | Now **18** (the 17th was a fictional rice variety, 20XX) |
> ⚓ Keep the full Bihar GI list in the Bihar-special doc; this row adds one line to it.
```

Every Bihar section opens with one **outline map of Bihar (inline SVG, 38 districts)** on which this month's items are numbered at their districts. District questions ("which districts benefit") are spatial; the map does half the memorising. Reuse the same base SVG every month.

### 2.8 Science, space, defence (fact card, "first/only" on top)

```markdown
#### ★ N17 · ISRO launches SAGAR-3 ocean satellite <small>18 Nov 20XX</small>
| | |
|---|---|
| **Why it is asked** | **First** Indian satellite with an L-band ocean salinity sensor |
| **Rocket / site** | **PSLV-C71**, Sriharikota |
| **Orbit** | Sun-synchronous, 720 km |
> ⚓ Science S-space doc: PSLV = polar/sun-synchronous, GSLV = geostationary. · ≠ Oceansat (colour), SARAL (altimetry).

#### N18 · "Vajra-II" tactical missile test
| | |
|---|---|
| **Type / range** | Surface-to-surface, **350 km** |
| **Made by / tested at** | DRDO; **Dr Abdul Kalam Island**, Odisha |
```

The first row is always the superlative (first, largest, only), because that is why a setter would pick it.

### 2.9 Important days (calendar strip, not a list)

```markdown
| Date | Day | 20XX theme / event | Why this date ⚓ |
|---|---|---|---|
| ★ **24 Apr** | National Panchayati Raj Day | Main event at **Madhubani** 🅱; PM gave 3 awards | 73rd Amendment came into force, 1993 |
| **1–30 Sep** | Rashtriya Poshan Maah | 8th edition | Under Poshan Abhiyaan (2018) |
| **27 Jan** | Holocaust Remembrance Day | — | Auschwitz liberated, 1945 |
```

Only days with a hook this year (a venue, a theme, a Bihar link). The full evergreen calendar belongs in one static doc, issued once, not re-listed monthly. The "why this date" column is the memory anchor.

### 2.10 Mains brief (one page, fixed skeleton)

Title as a question · 3-line context · **5 facts with numbers** · two-column "for / concerns" table · Bihar angle · a 6-line model conclusion · "can be asked as" (two likely questions). No more than one page; one small diagram if it explains a mechanism.

## 3. Memory techniques, on the page

1. **Retrieval before re-reading.** Section 6 has 25 MCQs in the exact option format of the latest BPSC paper, one per ★★ item and a sample of ★, with distractors taken from the ≠ column. Answers with item IDs on a *different page*. Reading is not the product; getting 25 questions wrong and right is.
2. **Cover-and-recall by construction.** Answer column on the right in every table; the "How to use" line on the cover says: fold a sheet, cover the right side, say the answer aloud, tick or cross in the margin.
3. **Spaced repetition printed in.** Each digest's Recall section includes a **Look-back quiz: 10 questions from last month, 5 from three months ago, 5 from six months ago**, drawn only from ★★ items. The reader gets spacing without managing a schedule. The cover carries a tracker:
   `- [ ] read (day 0)  - [ ] quiz (day 2)  - [ ] cover-recall (day 7)  - [ ] ★ only (day 30)  - [ ] via compendium (day 90)`
4. **Chunking.** Tables capped at 7 rows; split with a sub-heading if longer. Card rows capped at 4. Lists of districts or members always carry the count ("4 districts").
5. **Static anchors (⚓).** One line per item pointing to a named topic doc. It makes a new fact hang on an old one, and it pre-empts the hybrid question (G20 summit asked as "G20 share of GDP"). If no anchor can be written, question whether the item belongs.
6. **Contrast (≠).** Most forgetting in this exam is confusion between neighbours (this year's vs last year's winner, two exercises with the same country). Printing the neighbour is the single cheapest gain.
7. **Mnemonics, rationed.** Only for unordered lists of 4–7 (districts, member states, pillars), at most 5 per issue, always in a "Hook" line. A mnemonic on every item means none is remembered.
8. **Visual cues with meaning.** One Bihar map and at most one world strip per issue; a horizontal rank bar for an index when Bihar or India is on it; a photo only of a person or object that is itself the answer (max 4 per issue, small, `figure.side`). Section colour on a left rule and page header only; never colour alone, since the PDFs get photocopied.
9. **Numbers strip.** Each section ends with "Numbers to hold": the 5–8 figures of that section in one line. Numbers are the most-forgotten token and BPSC asks them.
10. **Top 20 appears three times**: cover (statement), section (full item), quiz (question). Three encounters in three forms within one sitting.

## 4. Revision system across months

**Three layers, each replacing the one below it for revision purposes.**

| Layer | When | Size | Content | Organised by |
|---|---|---|---|---|
| Monthly digest | by the 7th of next month | 24 pp | 70–80 items | section, then type |
| **Quarterly compendium** | after every 3rd digest | 16 pp | only ★★ and ★ (~130 items), **re-verified**, plus 60 MCQs | **type across months**: one awards table, one index table, one Bihar map |
| **Exam-year annual** ("Last 100 days") | ~110 days before prelims | 40 pp + 300 one-liners + 200 MCQs | 15–18 months of ★★/★, pruned and updated | type |

Why type-wise consolidation: seeing four quarters of indices in one table lets the reader compare (which state topped which), and it is exactly the form of the ≠ confusions. Why quarterly rather than rolling: a fixed, citable edition is easier to print, annotate and trust than a file that keeps changing.

**Facts that change (⟳).**

- A separate **Holders Register**, 2 pages, reissued whole every month as the last sheet: constitutional and key posts, Bihar posts, heads of world bodies, latest rank of India and Bihar in ~15 recurring indices, current sports title-holders, next hosts. Each row has an "as of" date. Readers discard the old one. This is the only place a reader should revise ⟳ facts from.
- A **"What changed" box** in each digest's Recall section: "2608-P15 is superseded: ISRO chairman is now …". Old PDFs are never silently edited; if a factual error is fixed, the footer version bumps (v1.1) and the fix is listed in the next issue.
- Items never say "recently" or "current"; they carry a date. The ⟳ glyph warns that the previous holder is also askable ("who was succeeded by").

**The last 3 months.**

- **Days 90–60:** stop reading old monthlies. One full pass of the Annual with cover-and-recall; mark every miss with a cross in the margin. New monthly digest: Top 20 and Bihar only.
- **Days 60–30:** second pass, crossed items only; all 200 MCQs under time; redo wrong ones after a week. Bihar section and Bihar map twice.
- **Days 30–0:** the 300 one-liners, the final Holders Register, the newest two digests' Top 20, crossed items once more. Nothing new in the last 5 days.
- Weighting: give the most recent 12 months two passes for every one pass of months 13–18. Check your catalog for how often the final 1–2 months before a paper are asked; if rarely (papers are set early), say so on the Annual's cover so readers do not panic-read the last month.

## 5. What to avoid

- **Date-ordered news dumps** ("1 November: …"). Unsearchable and unrevisable.
- **Volume as value.** 150–300 items a month, of which 10 are askable. Readers finish none.
- **Newspaper prose** for prelims facts; the answer token buried mid-paragraph.
- **Bold everywhere.** Rule here: bold only what could be the correct option, at most two bolds per row.
- **"Recently", "this year", "current"** with no date; undated appointments and rankings that quietly go stale.
- **No Bihar, or Bihar as an afterthought page** of state-government press releases.
- **No questions**, or questions with the answer printed directly underneath.
- **Unverified facts.** Every item needs a primary source (PIB, the ministry, the awarding body, the Bihar government) noted in the source file even if not printed; wrong medal counts and wrong ranks are the classic errors. Print a short sources list per section.
- **Trivia the exam never asks**: brand ambassadors of minor campaigns, MoUs, every app launch, routine visits.
- **Decoration**: stock photos, clip-art, watermarks across text, coloured backgrounds that eat toner, 5 fonts, emoji as bullets on every line.
- **Monthly re-listing of evergreen material** (all important days, all national parks) to pad pages.
- **Bilingual on one page.** Halves the density and serves neither reader.
- **Inconsistent layout** month to month; the reader re-learns the page every time.

## 6. Hindi edition

- **A parallel edition, not a translation appended.** Same item IDs, same page order, same tables, so study groups in both languages can say "2611-B03".
- **Use the exam's own Hindi.** Your catalog has `question_hi` and `options_hi`: take scheme names, organisation names and terms from there and from official Hindi releases (PIB Hindi, Bihar government), not from a translator's coinage. Quiz questions in the Hindi edition should read like the Hindi side of the paper.
- **Proper nouns:** Devanagari first, Latin in brackets at first mention for foreign names, acronyms and book titles, e.g. `लिस्बन (Lisbon)`, `नीति आयोग (NITI Aayog)`. Acronyms stay in Latin (ISRO, WTO, GI), with the expansion in Hindi once.
- **Numerals:** international digits (1, 2, 3), lakh/crore units, as in the papers.
- **Mnemonics are rewritten, not translated.** An English initial-letter hook is meaningless in Devanagari; build it from Hindi syllables or drop it.
- **Typography:** Noto Serif Devanagari needs about 10–15% more line-height and slightly larger body size than the Latin text; table cells need more padding so matras do not touch rules. No italics (synthetic slant on Devanagari is ugly): use weight or a tinted background. Bold sparingly; heavy Devanagari clogs at small sizes. Expect about 10% more length, so budget 26 pages or cut the unmarked items first.
- **Glyph markers** (★ ⟳ ≠ ⚓) are language-neutral; keep them identical. Check that conjuncts render correctly in the Chrome build (`lang="hi"` on `<html>`), and that table headers do not break mid-word.
- **Hindi-medium mains briefs** should include the 6–8 key terms in both languages in a small glossary line, since answer-writing vocabulary is the real gap.

## 7. The rules (one page, adopt as standard)

**Selection**
1. Include an item only if a one-token BPSC MCQ can be written on it. Otherwise drop it or make it a mains brief.
2. Maximum 80 items, 24 pages. Bihar never fewer than 12 items.
3. Every fact has a date and a primary source. Never "recently".

**Structure**
4. Order: Top 20 cover · Bihar · Awards, sports, people · National · International · Mains briefs · Recall.
5. Inside a section, group by type, never by date.
6. Tiers ★★ (20) / ★ (~25) / unmarked. Stable ID `yymm-S-nn` on every item, same in Hindi.

**Layout**
7. Two shapes only: fixed-column table (tuple facts) or 4-row fact card (things with parts). Same columns every month.
8. Answer side on the right. Bold only a possible correct option; at most two bolds per row.
9. Every item carries ≠ (nearest confusable) and, where one exists, ⚓ (static link). Bihar angle 🅱 wherever there is one.
10. Tables of at most 7 rows; lists always state their count.
11. One Bihar district map per issue; images only when the image is itself the fact. Must survive black-and-white printing.
12. Prose only in mains briefs: one page each, fixed skeleton.

**Memory**
13. 25 MCQs per issue in current BPSC format, answers on another page with IDs.
14. Look-back quiz in every issue: 10 from month −1, 5 from month −3, 5 from month −6.
15. "Numbers to hold" strip closes each section. At most 5 mnemonics per issue.
16. Revision tracker on the cover: day 0, 2, 7, 30, 90.

**Over time**
17. ⟳ facts live in the Holders Register, reissued whole each month with "as of" dates.
18. "What changed" box in each issue; published PDFs are versioned, never silently edited.
19. Quarterly compendium (16 pp, ★ and above, by type, re-verified). Annual 110 days before prelims.
20. Hindi edition is parallel: same IDs and layout, exam-paper terminology, rewritten mnemonics.
