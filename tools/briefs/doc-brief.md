# Rewrite one National Movement doc to the revised standard

Repo: `/Users/mac/bpsc prep` (BPSC CCE prep; the learner is an English-medium working engineer, and the PDFs are shared with other aspirants, some of whom read Hindi versions made later from your English).

## Files
- Your doc (old format) is named in your prompt, in `notes/H6-national-movement/`. Rewrite it **in place** (`.md`, then build its `.pdf`). Its verified content is your main input.
- **Write only** your doc's `.md` and `.pdf` (plus your own scratch dir under `a scratch folder outside the repo`). Do NOT edit `notes/README.md`, `CLAUDE.md`, the catalog, `img/SOURCES.md`, the Hindi file `*.hi.md`, or any other doc. Do NOT commit or push. Other agents are rewriting the neighbouring docs at the same time.
- Do not download anything. Inline SVG only. Doc 06 already has three public-domain images in `img/`; keep those `<figure>` blocks (rules in CLAUDE.md). If a picture would truly help another doc, *suggest* it in your report instead.

## The standard: read it first
1. `CLAUDE.md` in full: "Study docs: the standard" (shape, rules) and "Checks learned from past mistakes" (run every one). **CLAUDE.md wins** over everything else.
2. `notes/STUDY-DOC-REVIEW.md`: the review that produced the standard, with mock-ups for exactly these history docs (§5).
3. For layout feel (not content): `notes/S1-physics/01-physics.md` (story-first, PDF built) and `notes/T2-it-ai-cyber/05-it-ai-cyber.md` (Mains model note and skeleton).

Shape, in order:
- Title; header `*Doc NN · Week N · National Movement <part>: <title> (<years>) · <sittings>*`; "how to read this" box with the ★ / ◆ legend; **Before you read** (3 questions).
- **From earlier docs**: 5 recall questions on the previous doc(s) in this series (skip in Doc 06). Ask only about central facts of the earlier doc (read its current `.md`; it may be rewritten in parallel, so stick to facts that will surely survive: its ★ facts and story).
- **The story**: 450–600 words of cause-and-effect prose; no tables, no ★; at most two bold phrases a paragraph; ends "close the page, write five lines".
- **The picture**: one SVG that makes an argument or shows time/space, redrawable by hand in a minute, plus a small **timeline strip** if the picture isn't one.
- **The core**: 4–6 sections; each heading carries its PYQ evidence ("· Prelims ×2, Mains ×1", counted in `papers/catalog/questions.jsonl`, schema `tools/TAGGING.md`, `subtopic` H6 and related; count, don't guess). ★ on at most ~12 rows/bullets, legend line, every ★ fact also in the story or picture. Bihar facts get ◆; a "Bihar in this period" section only with 3+ such facts.
- **Traps and don't-confuse**: 3–6 lines.
- **Exam corner**: why this matters (2 lines); **8–10 PYQs as real MCQs with BPSC's own options**, answers not beside them (use this period's real PYQs; if fewer than 8 exist, use what exists and say so; never invent PYQs); **Mains**: one **fully written model short note (~110 words)** on a real BPSC Mains question of this period if one exists (else a likely one, labelled as such), and one **38-mark skeleton** with a written intro and conclusion and a word budget; **Self-test** 8–10 with one ordering and one matching item.
- **One-page summary** on its own page: the table, 1–3 mnemonics, review strip "☐ next day · ☐ 1 week · ☐ 1 month".
- **Sources** (books, official documents, URLs; PYQs cited as "BPSC 70th Prelims"), then **Answers** on the last page, small: PYQ, self-test, before-you-read and from-earlier-docs answers.

Rules: **2,200–2,600 words**, **5–7 pages** (8 only with images). No bullet longer than three lines. Bold = answer phrase only. Prose capped at ~72 characters per line (the CSS does it). Blank line before every table; never split a table shorter than half a page (wrap short tables in `<div style="break-inside: avoid">`). Never signal by colour alone. Self-contained: no repo paths, tool names, bucket codes (H6…), "catalog", calendar/study-plan dates or block names, nothing personal, and **no references to other docs** ("see Doc 06", "in Doc 12"): each PDF stands alone.

## Accuracy
- Re-check every date, name and number you keep or add against a standard source (NCERT, Spectrum/Bipan Chandra, official sites; WebSearch, about 15 searches). Your memory is not verification.
- **Every PYQ you quote**: copy wording and options from the catalog, check them against the page image (`pdf` and `page` fields; `pdftoppm -r 90`), re-solve it, and give BPSC's official answer. If the key looks wrong after a wide search, keep BPSC's answer and note the dispute.
- Mains marks: Q1 short-note parts are 7–8 marks, long questions 38; check the paper.
- The syllabus (`papers/syllabus/SYLLABUS-MAP.md`) outranks PYQ counts: keep anything the syllabus names.

## Build and checks (all required)
- Build: `tools/pdf.sh <your .md>`.
- Markdown table count (`grep -c '^|---'`) = `<table` count in `pandoc FILE -f gfm-tex_math_dollars -t html5`.
- Render every page (`pdftoppm -r 45`) and look: no orphan heading, no near-empty page, no blank page (a `---` rule right before the one-page summary makes one: don't put one there), no split short table, summary on its own page, answers last.
- Grep for leftovers: repo paths, bucket codes, "catalog", calendar dates.

## Report back (under 500 words)
Pages, words, ★ count, table check, PYQs used (IDs, official keys, which checked on the page image, any dispute), the Mains question used for the model note, corrections made to the old doc (with source), anything left ⚠️, searches used.
