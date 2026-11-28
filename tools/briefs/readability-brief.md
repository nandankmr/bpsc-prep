# Readability pass: make one doc easier to read (English + Hindi)

From the 28 Nov 2026 readability review. The stories mostly read well; the hard parts are core tables, summaries and traps. **Same facts, same numbers.** Clarity wins over page count (user rule, 28 Nov 2026): if a gloss or a full sentence needs another page, take it, but keep a balance: at most one page more than before, and prefer rewriting to padding.

## Rules (English)
1. **Short chains.** At most three " · " items per bullet or cell. Turn the rest into "thing: fact" or a short sentence with a verb.
2. **Abbreviations** spelled out at first use in the doc (GSVA, PESA, NCM, GoI, EBC, HSRA…), and again in the one-page summary if used there.
3. **Name the thing first,** article number in brackets: "The Governor alone decides what is discretionary (163(2))", not "163(2): his word on it is final". Write "Article" in sentences; "Art" may stay in table cells.
4. **Gloss technical or local terms** once, in six words or fewer: "a vote on account (interim spending approval)".
5. **Exam notes out of fact cells.** BPSC key disputes and "(68th)" tags go to Traps or Answers. Keep ⚠️ beside the fact it qualifies.
6. **Story and body sentences:** 25 words or fewer, one aside at most. Split at a semicolon or colon.
7. **Every "X caused Y" has its "because"** in the same sentence, or the sentence goes.
8. **Decode every mnemonic once.** Drop a mnemonic longer than the list it encodes.
9. **Direct statements** for settled facts: drop "can", "may", "is associated with".
10. **Plain words over symbols** in body text and tables: "at most", "includes", "leads to" instead of ≤, incl., →, ≠, Amdt. Arrows may stay in summary cells and "Order:" questions.
11. **Shorten long official names** in the text; the full name goes to Sources.

## Rules (Hindi edition, `.hi.md`)
- Write from the meaning, not the English sentence: verb last, no comma-inserted asides, no calques ("इसे सिद्ध करने की जगह बिहार ने दी" → "इसे आज़माने का मौका बिहार में मिला").
- Keep BPSC's own term and add a plain-Hindi gloss once (प्रत्ययानुदान, व्यपगत, संपरीक्षा…).
- Full verbs, not fragments ending in "।".
- English in brackets only for technical or transliterated terms at first use; never nested; drop it on terms BPSC prints in Hindi.
- Apply rules 1–10 above too.

## Never change
PYQ wording and options (BPSC's own text, both languages), figures, dates, names, article numbers, ★/◆/⚠️/⟳ marks, headings, the answers, the term table's आधार column.

## Models to copy
Story openings of Docs 01 and 06; Doc 15's stated reasons; Doc 31's first-sentence definitions; Doc 32's "cause before term"; Hindi Doc 27.

## Checks
- Rebuild both PDFs with `tools/pdf.sh`. At most one extra page, only when clarity needs it; avoid near-empty pages.
- Markdown table count = `<table` count. Look at every page: no orphan headings, blank pages, split short tables, clipped Devanagari.
- Never add `body { line-height: … }` to a Hindi doc (it clips vowel marks across page breaks).
