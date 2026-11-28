# BPSC prep: how we work here

This repo is the user's BPSC CCE (73rd cycle) preparation. **Claude is the main learning source.** Claude does the research and fact-finding, writes the study docs (as PDFs), and helps with learning: explaining, quizzing and evaluating answers. Everything gets recorded here so it stays organised and versioned. The user's brother and some friends are also preparing; the repo was made public on 28 Nov 2026 so they can read the docs (start at `notes/README.md`).

The user: a working engineer (MCA) studying about 20 h/week, in English medium. Plain language, no jargon without explanation. They value accuracy over speed.

## Where things live
| Path | What |
|---|---|
| `00-start-here.md` | Entry guide: exam, eligibility, marking, cutoffs, roadmap |
| `STUDY-PLAN.md` | Dated week-by-week plan. Block/week numbers (W1 = 30 Nov 2026) are the shared calendar. |
| `papers/` | Official papers, answer keys and results, plus the question **catalog** (`papers/catalog/questions.jsonl`, schema in `tools/TAGGING.md`) |
| `notes/<CODE>-<slug>/` | **Study docs**, one folder per syllabus bucket. CODE is the `subtopic` code from TAGGING.md (e.g. `notes/H7-bihar-freedom-movement/`). Each doc is `NN-topic.md` plus its built `NN-topic.pdf`, where **NN is the doc number** from `notes/README.md` (so a forwarded PDF shows its place in the reading order). |
| `research/` | One-off fact-finding write-ups (notifications, cutoffs, policy changes), each dated and with sources |
| `practice/` | The user's mock scores, written answers and evaluations |
| `tools/` | Scripts (OCR, catalog build, answer keys, priority ranking, `pdf.sh`) |

Create a folder only when its first file exists.

## Study docs: the standard
The goal is easy to understand, intuitive, and exam-focused. Write in Markdown, then build the PDF with `tools/pdf.sh notes/.../NN-topic.md` (pandoc + headless Chrome + `tools/doc.css`). Commit both the `.md` and the `.pdf`. The user approved this format on 2026-11-24.

**Every PDF is self-contained, shareable study material.** The user shares these with other aspirants, so:
- **No repo references:** no folder or file paths, no links to repo files, no "catalog", "subtopic", tool names or bucket codes (H6, S1…), no "doc being written in parallel".
- **No study-plan calendar:** no dates like "14–20 Dec 2026", and no block names. The **week number and a serial number stay**, to show the order. The calendar lives outside the docs, in `STUDY-PLAN.md`, `practice/log.md` and `notes/README.md`.
- **Nothing personal:** no "as an engineer", no "send it to me", no profile details. Write for any aspirant.
- Factual dates (events, "as of Nov 2026" for current facts) are fine.
- Sources name books, official documents and URLs, never repo paths. PYQs are cited as "BPSC 70th Prelims", "BPSC 71st Mains GS1" and so on.

**Header line:** `*Doc NN · Week N · <series & part> · <sittings/hours>*`. The serial number NN and the reading order are tracked in `notes/README.md`; add each new doc there.

**Shape (revised 2026-11-24 after Fable's review; same headings in every doc):**
1. Title, the header line, then a "how to read this" box and **Before you read**: three questions.
2. **From earlier docs**: five recall questions (skip in the first doc of a series).
3. **The story**: 450–600 words of cause-and-effect prose. No tables, no ★, at most two bold phrases per paragraph. Ends with a prompt: "close the page, write five lines".
4. **The picture**: one diagram that makes an argument or shows time or space, simple enough to redraw by hand in a minute. History docs also get a small timeline strip if the picture isn't one. Bihar geography uses `tools/bihar_map.py`.
5. **The core**: 4–6 sections. Each heading carries its PYQ evidence ("· Prelims ×2, Mains ×1"). Mark **★ on at most ~12 rows or bullets per doc**, and always include the legend line. Bihar facts get ◆ inline; add a "Bihar in this period" section only if there are 3 or more.
6. **Traps and don't-confuse**: 3–6 lines in every doc.
7. **Exam corner**:
   - *Why this matters* (two lines)
   - **PYQs as real MCQs** (8–10, with BPSC's options; answers *not* beside them)
   - **Mains**: **one fully written model short note** (about 110 words) plus one 38-mark skeleton with a written intro and conclusion and a word budget
   - **Self-test**: 8–10 questions, mixing recall, one ordering and one matching item
8. **One-page summary** (on its own page): the table, the doc's 1–3 mnemonics, and a **review strip** ("☐ next day · ☐ 1 week · ☐ 1 month").
9. **Sources**, then **Answers** (last page, small): all PYQ, self-test, "before you read" and "from earlier docs" answers.

**Rules:**
- **Length and density:** **at most 8 pages** (the one-page summary and the sources-and-answers page are two fixed pages; raised from 5–7 on 2026-11-24 at the user's choice) and **2,200–2,600 words** for history (skills and science docs can trade story words for worked examples). No bullet longer than three lines. Every ★ fact must appear in the story or the picture.
- **Readability beats the page limit** (user, 2026-11-28): if making a doc easier to read needs more room (a gloss, a full sentence instead of shorthand), take it, but keep a balance: at most one page more than the limit, and only for real clarity gains, not padding.
- **Bold** marks the answer phrase only.
- **Layout:** A4, read on laptop or in print. Prose is capped at about 72 characters per line; tables run full width. Never split a table shorter than half a page, and never signal anything by colour alone.
- **Images:** maps and diagrams first; a photo only if a question could be asked about what it shows.
- **Skills docs** (reasoning, maths): each pattern runs *worked example → your turn*, with answers at the end.
- **Science docs:** every table describing geometry or a process gets a diagram.
- **Empty sections are left out**, not filled with padding.

**Hindi versions:** a doc's Hindi version is `NN-topic.hi.md` (and its `.pdf`). It is **not a word-for-word translation**. Write natural exam Hindi.
- **Terms, in this order:**
  1. **BPSC's own Hindi**, from `papers/catalog/glossary.jsonl` and the `question_hi` of the topic's PYQs.
  2. **Terms checked against real Hindi sources**: web-search Hindi coaching material (Drishti Hindi, NEXT IAS, PW and similar), NCERT Hindi, or the Hindi text of the Constitution.
  3. Anything still unconfirmed is marked **⚠️ अपुष्ट** with the English term kept beside it. **Never present my own coinage as standard.**
- **Every Hindi doc ends its exam corner with a term table** (English ↔ हिंदी ↔ आधार: BPSC / स्रोत ✓ / ⚠️ अपुष्ट), and cites the sources used.
- **PYQs** are quoted in BPSC's own Hindi wording (`question_hi`), with Hindi answers.
- **English in brackets, sparingly (user rule, 2026-11-24):** add the English at first appearance **only where it helps**: technical or less familiar terms (e.g. धन-निष्कासन (Drain of Wealth), अध्यादेश (Ordinance)) and transliterated English names. **No brackets on everyday Hindi terms** (उदारवादी, राष्ट्रीय आंदोलन). Don't overdo it. Use one spelling per word in body text, build mnemonics in Hindi or drop them, and write model answers in Hindi.
- **Transliterated English** (titles, papers, organisations, acts, British names written in Devanagari) always gets the **original English** in brackets at first use, e.g. न्यू लैम्पस फॉर द ओल्ड (New Lamps for Old), द इंडियन मिरर (The Indian Mirror), इल्बर्ट बिल (Ilbert Bill), लिटन (Lytton). Indian names and terms don't need it.
- **Font:** `tools/pdf.sh` automatically applies `tools/doc-hi.css` to `*.hi.md`. It uses **Noto Serif Devanagari**, an open-licence (OFL) traditional book face with real bold, from `tools/fonts/` (the OFL text is alongside). SVG text in Hindi docs uses `font-family="'Noto Serif Devanagari', serif"`.
- **Template:** Doc 06's Hindi pilot, `notes/H6-national-movement/06-the-awakening-1858-1905.hi.md`.

**Reference images** (both languages), only where a picture truly adds understanding (a historic photo, a portrait, a map):
- Only **public-domain or openly licensed** images, mostly from Wikimedia Commons. **Check the licence on the file's Commons page before downloading**, and download at 800 px wide or less. Never take images from coaching material or other copyrighted sources.
- Store them in `notes/<topic>/img/` and **log each one in `img/SOURCES.md`** (file, doc, Commons page, licence). Embed them as `<figure class="wide|side"><img src="img/…"><figcaption>caption only</figcaption></figure>`, with a **blank line after `</figure>`**; without it, the Markdown that follows (e.g. bold) breaks. The user wants **no licence or link in the PDF caption**; provenance stays in SOURCES.md. Use `side` for portraits, which float beside a list or paragraph, and `wide` for photos and maps.
- Downloading counts as a file download, so ask the user first (name the files, the source and the sizes).
- With images, a doc can run to 9 pages. So can a skills doc (worked example → your turn, e.g. reasoning, arithmetic, data interpretation): the user chose to keep Docs 02–04 at 9 rather than cut practice (2026-11-24).

## Current-affairs digests (monthly; design based on Fable's proposal)
BPSC asks about **19 current-affairs MCQs per prelims paper**: awards, sports and people 32%, national 31%, international 26%, Bihar 12%. Almost all come from the **12–18 months before the exam**. One digest per month: `notes/CA-current-affairs/YYYY-MM.md` (Hindi: `.hi.md`), indexed in `notes/README.md`. The full design notes and mock-ups are in `notes/CA-current-affairs/DESIGN.md`.
- **The unit is a question-shaped fact, not a news story.** Include an item only if a one-token BPSC MCQ could be written on it; otherwise drop it or turn it into a Mains brief.
- **Size:** about **16 pages, about 60 items**. Bihar always gets at least 10.
- **Order:**
  1. Cover: **Top 20 of the month** + a revision tracker (day 0 / 2 / 7 / 30 / 90)
  2. **Bihar** (with the district map from `tools/bihar_map.py`, items numbered on it)
  3. **Awards, sports and people**
  4. **National**
  5. **International**
  6. **Mains briefs** (2–3, one page each, one always Bihar)
  7. **Recall** (25 MCQs + a look-back quiz: 10 questions from month −1, 5 from month −3, 5 from month −6; "What changed" box; answers on a separate page)

  Inside a section, group by **type**, never by date.
- **Only two shapes:**
  - **Fixed-column tables** for tuple facts (awards, results, appointments, indices, days, exercises, GI tags)
  - **4-row fact cards** for things with parts (schemes, projects, summits, missions, Bihar items)

  Use the same columns every month. The **answer is always in the right-hand column**, so a folded sheet can cover it.
- **Markers on every item:**
  - **≠** the nearest confusable (last year's winner, a sound-alike, another exercise with the same country)
  - **⚓** a static link to a syllabus topic
  - **⟳** a fact that will change
  - **🅱** a Bihar angle
- **Tiers:** ★★ (the Top 20) and ★ (about 20 more). **Stable IDs** `yymm-S-nn` (B/P/N/I), the same in Hindi.
- **Other rules:**
  - Each section ends with a **"Numbers to hold"** strip. At most 5 mnemonics per issue. Tables of at most 7 rows. Every list states its count.
  - **No "recently"**: every fact has a date and a primary source (PIB, the ministry, the Bihar government, the awarding body). Summarise in our own words, never copy coaching material. Sources go at the end.
  - **Facts that change** live in a 2-page **Holders Register**, reissued each month with "as of" dates. Published PDFs are versioned and never silently edited.
- **Consolidation:** a **quarterly compendium** (★ and above, organised by type across months, re-verified), and a **"last 100 days" annual** before prelims.

## Accuracy rules
- Facts come from official or standard sources first: BPSC, government sites, NCERTs, standard books. Cross-check anything from coaching sites.
- Mark anything unverified with ⚠️. Never present a guess as fact. Date anything time-sensitive.
- Where a catalog answer looks wrong, keep BPSC's official answer and note the dispute.
- Tables of numbers (cutoffs, vacancies, dates) cite where each figure came from.

## Checks learned from past mistakes (run them every time)
Each of these caught a real error in this repo. They are not optional.
- **No "always" or "every" without counting.** I claimed the mental-ability block "always" sits together; the 70th scattered it. Before any pattern claim, count it in `questions.jsonl` across all papers.
- **Check how marks actually count before ranking or weighing anything.** Mains either/or questions and data-interpretation choices made "marks offered" double the "marks counted". Verify that each paper totals 300.
- **OCR is a draft.** When a symbol, number or code drives an answer, check the page image. OCR turned `$` into `5` (71-P-010).
- **Re-solve before teaching.** Solve every PYQ yourself and compare with the official key. If a pattern search fails, widen it (the 68th's alternating code) rather than assuming the key is wrong.
- **Always put a blank line before a table.** A table directly under a line of text renders as plain text: Part 1 lost 2 tables and the study plan lost 5. After building, compare the number of Markdown tables with the number of `<table>` tags in pandoc's output.
- **Look at every PDF page after building.** pandoc silently dropped `$`-wrapped text, and an orphan line made a near-empty page.
- **Test links and paths.** Relative links from `by-subject/` were one level short, so 1,155 links were dead. After generating Markdown, check that every relative link resolves.
- **Hindi read from images still slips.** Agents' transcriptions were about 99% right, but 69-P-092's "क्वार्टजाइट" came back as "कार्टजाइट". Spot-check Hindi against the zoomed page image before using it, especially technical words and names.
- **The official syllabus outranks past-question counts.** Ranking by PYQs alone pushed the Santhal Uprising, 1857 in Bihar and the Birsa movement, all **named** in the Mains syllabus, to the last week. Before scheduling or skipping a topic, check `papers/syllabus/SYLLABUS-MAP.md`.
- **My own memory is not verification.** I "confirmed" India's Hangzhou tallies (107; Para 111) from memory. The final official figures were 106 and 108. Check every fact against a source, including the ones I feel sure of.
- **Parallel agents never write to the same file.** I once briefed four verifiers to tick items in one shared queue file, which risked lost edits. Give each agent its own files; shared files (queues, indexes, CLAUDE.md) are updated by me from their reports.
- **BPSC's keyed option is not an explanation.** Doc 01 said lunar gas escapes because its rms speed beats the Moon's escape velocity (the 70th re-exam's keyed option). In fact rms is about 0.6 km/s against 2.4 km/s; gas leaks through its fastest molecules. Check every "because" independently.
- **Delegated work gets reviewed like my own.** Agents' docs go through the same checks before they're committed.

## Weekly log: consistency is the user's main job, so support it
- `practice/log.md` has one row per week (W0–W49) plus a mocks table. **At the start of every session, read it**, along with `notes/CA-current-affairs/VERIFY-QUEUE.md` (open fact-checks; digests stay "Draft" until their section is clear). If last week's row is empty, ask for it in one line.
- When the user reports a week (e.g. "log W1: 17h, physics done"), fill in the row yourself, then commit and push.
- Apply the drift rules written in the log: **two 🟡/🔴 weeks in a row → propose the re-plan that Sunday** (push dates, take time from Block 8). Never suggest doubling up.
- Mock scores go in the mocks table. Use the subject breakdown to re-tune `tools/priority.py` hours.

## Learning help
- Quiz from the catalog (filter by `subtopic`, `bihar` or `exam`). Prefer questions from papers the user hasn't sat as a mock yet.
- Evaluate written answers against a fixed rubric: structure, coverage of the demand, facts and figures, Bihar angle, presentation (headings, diagram), conclusion. Give marks out of the question's marks, and say exactly what would raise them.
- After each mock, log the scores in `practice/` and re-tune `tools/priority.py` hours if a bucket is clearly off.

## Git
- Commit after each meaningful change, with a clear message.
- **Push only to the user's personal account** (`nandankmr`, remote `origin` = `nandankmr/bpsc-prep`, **public since 28 Nov 2026**: everything pushed is visible to anyone). Never push with any other gh account; if another account is active, push with the `nandankmr` token passed through the environment (don't switch the active account or write tokens to disk). The exact push command is in Claude's local memory. Repo author: `Nandan Kumar <nandankmrjha@gmail.com>` (set in the repo config).
- Large binaries: papers are fine (all under 25 MB). Don't commit scratch files or temporary images.
