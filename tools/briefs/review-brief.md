# Independent review of one rewritten study doc (report only)

Repo: `/Users/mac/bpsc prep` (BPSC CCE exam prep). Read `CLAUDE.md` there first: the "Study docs: the standard", "Accuracy rules" and "Checks learned from past mistakes" sections are the spec.

Your doc was rewritten in another session and reviewed only by that session. You are the independent second reader. **Do not edit any file.** Report findings; the lead applies fixes.

## What to check, in this order
1. **Every PYQ quoted** (cited as "BPSC 6xth/7xth Prelims/Mains"): find it in `papers/catalog/questions.jsonl` (fields: id, exam, question, options, answer, answer_note, page, pdf). Check the wording/options match, and that the answer on the doc's last page matches BPSC's official answer. **Re-solve it yourself.** Where a number, symbol or code drives the answer, look at the page image: render with `pdftoppm -r 90 -f N -l N -png <pdf> <scratch>/x` into your own scratch folder (`a scratch folder outside the repo`), never into the repo.
2. **Every worked example, your-turn item, self-test and before-you-read answer**: re-solve and compare with the Answers page.
3. **PYQ evidence counts in headings** ("· Prelims ×2, Mains ×1"): spot-check at least three against the catalog (filter by `subtopic` and topic). Any "always / every year" claim must be counted.
4. **Facts**: check every fact that is time-sensitive or that you are not certain of against an official or standard source (WebSearch/WebFetch; keep to about 15 searches). Your own memory is not verification.
5. **Standard**: self-contained (no repo paths, bucket codes, calendar dates, personal details); ★ ≤ ~12 in the core with a legend line; each ★ fact appears in the story or picture; bullets ≤ 3 lines; bold only for answer phrases; story 450–600 words ending with the "write five lines" prompt.
6. **Rendering**: open the built PDF (same name, `.pdf`). Render all pages at about 40 dpi into your scratch folder and look at each: orphan headings, near-empty pages, split short tables, broken SVGs, text cut off.

## Report format
A table: **#, location (section + quoted phrase), problem, evidence (source / page image / your working), suggested fix, severity (error = wrong fact or answer; issue = standard breach or unclear; nit)**. Then one line each: PYQs checked (n), items re-solved (n), searches used, pages viewed. Say plainly if you found no errors. Keep it under 600 words.
