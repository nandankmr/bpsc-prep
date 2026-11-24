# BPSC prep: how we work here

This repo is the user's BPSC CCE (73rd cycle) preparation. **Claude is the main learning source.** Claude does the research and fact-finding, writes the study docs (as PDFs), and helps with learning: explaining, quizzing and evaluating answers. Everything gets recorded here so it stays organised and versioned. The user's brother and some friends are also preparing; how to share with them is undecided, so don't build anything for it until asked.

The user: a working engineer (MCA) studying about 20 h/week, in English medium. Plain language, no jargon without explanation. They value accuracy over speed.

## Where things live
| Path | What |
|---|---|
| `00-start-here.md` | Entry guide: exam, eligibility, marking, cutoffs, roadmap |
| `STUDY-PLAN.md` | Dated week-by-week plan. Block/week numbers (W1 = 30 Nov 2026) are the shared calendar. |
| `papers/` | Official papers, answer keys and results, plus the question **catalog** (`papers/catalog/questions.jsonl`, schema in `tools/TAGGING.md`) |
| `notes/<CODE>-<slug>/` | **Study docs**, one folder per syllabus bucket. CODE is the `subtopic` code from TAGGING.md (e.g. `notes/H7-bihar-freedom-movement/`). Each doc is `NN-topic.md` plus its built `NN-topic.pdf`. |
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

**Shape (story-first):**
1. **Title** and the header line, then a one-line "how to read this" box.
2. **The story (read this first):** 1–2 pages of plain narrative prose, read like an article. No tables, light bold.
3. **The picture:** one inline SVG diagram (a cause → effect flow or a timeline). Keep labels short so they fit their boxes, and check the rendered page.
4. **The core:** short sections with tables. **★ = must-know** (asked before, or very likely), and everything else is plainly secondary. Include a Bihar angle wherever one exists.
5. **Exam corner, at the end:** why it matters (counts from the PYQs), PYQs with official answers, Mains skeletons, memory hooks and don't-confuse, and a self-test with answers.
6. **One-page summary** (it starts its own page) and **sources**.

**Length:** 5–7 pages; split anything bigger into parts (1A, 1B…). Maths and science docs can keep a lighter story section, since the concepts carry them.

**Hindi versions:** a doc's Hindi version is `NN-topic.hi.md` (and its `.pdf`). It is **not a word-for-word translation**. Write natural exam Hindi.
- **Terms, in this order:**
  1. **BPSC's own Hindi**, from `papers/catalog/glossary.jsonl` and the `question_hi` of the topic's PYQs.
  2. **Terms checked against real Hindi sources**: web-search Hindi coaching material (Drishti Hindi, NEXT IAS, PW and similar), NCERT Hindi, or the Hindi text of the Constitution.
  3. Anything still unconfirmed is marked **⚠️ अपुष्ट** with the English term kept beside it. **Never present my own coinage as standard.**
- **Every Hindi doc ends its exam corner with a term table** (English ↔ हिंदी ↔ आधार: BPSC / स्रोत ✓ / ⚠️ अपुष्ट), and cites the sources used.
- **PYQs** are quoted in BPSC's own Hindi wording (`question_hi`), with Hindi answers.
- **English in brackets:** the **first** time each key term appears, add its English, e.g. धन-निष्कासन (Drain of Wealth). Don't repeat it after that, so the Hindi reads smoothly.
- **Transliterated English** (titles, papers, organisations, acts, British names written in Devanagari) always gets the **original English** in brackets at first use, e.g. न्यू लैम्पस फॉर द ओल्ड (New Lamps for Old), द इंडियन मिरर (The Indian Mirror), इल्बर्ट बिल (Ilbert Bill), लिटन (Lytton). Indian names and terms don't need it.
- **Font:** `tools/pdf.sh` automatically applies `tools/doc-hi.css` to `*.hi.md`. It uses **Noto Serif Devanagari**, an open-licence (OFL) traditional book face with real bold, from `tools/fonts/` (the OFL text is alongside). SVG text in Hindi docs uses `font-family="'Noto Serif Devanagari', serif"`.
- **Template:** Doc 06's Hindi pilot, `notes/H6-national-movement/01a-the-awakening-1858-1905.hi.md`.

**Reference images** (both languages), only where a picture truly adds understanding (a historic photo, a portrait, a map):
- Only **public-domain or openly licensed** images, mostly from Wikimedia Commons. **Check the licence on the file's Commons page before downloading**, and download at 800 px wide or less. Never take images from coaching material or other copyrighted sources.
- Store them in `notes/<topic>/img/` and **log each one in `img/SOURCES.md`** (file, doc, Commons page, licence). Embed them as `<figure class="wide|side"><img src="img/…"><figcaption>caption only</figcaption></figure>`, with a **blank line after `</figure>`**; without it, the Markdown that follows (e.g. bold) breaks. The user wants **no licence or link in the PDF caption**; provenance stays in SOURCES.md. Use `side` for portraits, which float beside a list or paragraph, and `wide` for photos and maps.
- Downloading counts as a file download, so ask the user first (name the files, the source and the sizes).
- With images, a doc can run to 8 pages.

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
- **Delegated work gets reviewed like my own.** Agents' docs go through the same checks before they're committed.

## Weekly log: consistency is the user's main job, so support it
- `practice/log.md` has one row per week (W0–W49) plus a mocks table. **At the start of every session, read it.** If last week's row is empty, ask for it in one line.
- When the user reports a week (e.g. "log W1: 17h, physics done"), fill in the row yourself, then commit and push.
- Apply the drift rules written in the log: **two 🟡/🔴 weeks in a row → propose the re-plan that Sunday** (push dates, take time from Block 8). Never suggest doubling up.
- Mock scores go in the mocks table. Use the subject breakdown to re-tune `tools/priority.py` hours.

## Learning help
- Quiz from the catalog (filter by `subtopic`, `bihar` or `exam`). Prefer questions from papers the user hasn't sat as a mock yet.
- Evaluate written answers against a fixed rubric: structure, coverage of the demand, facts and figures, Bihar angle, presentation (headings, diagram), conclusion. Give marks out of the question's marks, and say exactly what would raise them.
- After each mock, log the scores in `practice/` and re-tune `tools/priority.py` hours if a bucket is clearly off.

## Git
- Commit after each meaningful change, with a clear message.
- **Push only to the user's personal account** (`nandankmr`, remote `origin` = `nandankmr/bpsc-prep`, private). Never use the attend or dapt accounts. gh's active account is usually `nandan-attend`, so push with the `nandankmr` token passed through the environment (don't switch the active account or write tokens to disk). Repo author: `Nandan Kumar <nandankmrjha@gmail.com>` (set in the repo config).
- Large binaries: papers are fine (all under 25 MB). Don't commit scratch files or temporary images.
