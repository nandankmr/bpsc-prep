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
The goal is easy to understand, intuitive, and exam-focused. Write in Markdown, then build the PDF with `tools/pdf.sh notes/.../NN-topic.md`, which uses pandoc and headless Chrome with `tools/doc.css`. Commit both the `.md` and the `.pdf`.

Each doc follows this shape. Skip a part only if it truly doesn't apply.
1. **Title + one line:** what this is and which bucket/block/week it belongs to.
2. **Why it matters:** how often BPSC asks it, from the catalog (e.g. "asked in all 4 years, about 6 prelims Q/paper, Mains Q2 in 69th & 70th").
3. **The big picture first:** a story, timeline or cause → effect chain before the details. Use a table or a simple diagram wherever it beats prose.
4. **The details:** short sections, bold the facts that get asked, and give the **Bihar angle** wherever one exists.
5. **Memory hooks:** mnemonics, comparisons and "don't confuse X with Y".
6. **Previous-year questions:** the real ones from `papers/catalog/questions.jsonl` for this topic, with official answers and a one-line why.
7. **Mains angle:** likely question shapes, plus a skeleton answer for recurring themes (see `papers/catalog/REPEATS.md`).
8. **Self-test:** 5–10 questions with answers at the end.
9. **One-page summary:** the cheat sheet for revision.
10. **Sources.**

Keep docs short enough to finish in one sitting (aim for 4–8 pages). Split big topics into numbered parts.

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
