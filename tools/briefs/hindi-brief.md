# Write the Hindi edition of one history study doc

Repo: `/Users/mac/bpsc prep` (BPSC CCE prep). The English doc named in your prompt was just rewritten to the revised standard and reviewed. Your job: its **Hindi edition** for Hindi-medium aspirants, as `<same name>.hi.md` beside it, plus its built `.hi.pdf`.

## Write only
Your `.hi.md` and `.hi.pdf`, plus your scratch folder `a scratch folder outside the repo`. Do NOT edit the English doc, `notes/README.md`, `CLAUDE.md`, the catalog, the glossary, `img/SOURCES.md` or any other file. Do not commit or push. Other agents write other Hindi docs at the same time. No downloads.

## Read first
1. `CLAUDE.md`: "Study docs: the standard", **"Hindi versions"** (the rules below summarise it; CLAUDE.md wins), "Checks learned from past mistakes" (run every one, especially "Hindi read from images still slips").
2. Your English doc (`.md`), and its PDF for layout.
3. The old Hindi pilot `notes/H6-national-movement/01a-the-awakening-1858-1905.hi.md` and its PDF: the approved Hindi **style** (headings in Hindi, header line `*पाठ NN · सप्ताह N · …*`, the term table, English-in-brackets use). Its *content* follows an older English version: don't copy content from it.

## Rules (from CLAUDE.md)
- **Not a word-for-word translation.** Natural exam Hindi; same shape, same facts, same PYQs, same page budget.
- **Terms, in this order:** (1) BPSC's own Hindi: `papers/catalog/glossary.jsonl` (467 EN→HI terms with sources) and the `question_hi` / `options_hi` of the PYQs in `papers/catalog/questions.jsonl`; (2) terms checked in real Hindi sources (WebSearch Hindi coaching material such as Drishti Hindi, NEXT IAS Hindi, PW; NCERT Hindi; the Hindi Constitution); (3) anything still unconfirmed is marked **⚠️ अपुष्ट** with the English kept beside it. Never present your own coinage as standard.
- **English in brackets, sparingly:** only at first appearance of technical or less familiar terms (e.g. धन-निष्कासन (Drain of Wealth), अध्यादेश (Ordinance)). No brackets on everyday Hindi terms (उदारवादी, राष्ट्रीय आंदोलन). One spelling per word throughout.
- **Transliterated English** (titles of books/papers, organisations, Acts, British names) always gets the original English in brackets at first use: न्यू लैम्पस फॉर द ओल्ड (New Lamps for Old), इल्बर्ट बिल (Ilbert Bill), लिटन (Lytton). Indian names don't need it.
- **PYQs** in BPSC's own Hindi wording and options (`question_hi`, `options_hi`), cited as "BPSC 70वीं प्रारंभिक" etc. OCR is a draft: **spot-check every PYQ's Hindi against the page image** (`hi_page` field, or the same `page` in the Hindi half; `pdftoppm -r 110`), especially names, numbers and technical words, and fix OCR slips silently in your doc (list them in your report).
- **Model answers** (short note and skeleton intro/conclusion) **written in Hindi**. Mnemonics: rebuild them in Hindi or drop them.
- **Exam corner ends with a term table**: `| English | हिंदी | आधार |` with आधार = BPSC (give the paper) / स्रोत ✓ (name the source) / ⚠️ अपुष्ट. Cover every technical term the doc uses (typically 15–30 rows). Cite the Hindi sources used in स्रोत.
- **Font** is automatic for `*.hi.md` (`tools/pdf.sh` adds `tools/doc-hi.css`, Noto Serif Devanagari). In every inline SVG, translate the text and set `font-family="'Noto Serif Devanagari', serif"`; check the SVG renders (no tofu boxes, no overflow: Hindi is wider, so shrink font-size or widen boxes as needed).
- **Images** (Doc 06 only): reuse the same `<figure>` blocks with Hindi captions.
- Self-contained: no repo paths, bucket codes, calendar dates, nothing personal.
- **Length:** aim for the English doc's page count; Hindi runs longer, so **at most one page more** (English 8 → Hindi ≤ 9). Summary on its own page, answers last. Keep the CSS page break before स्रोत, and no `---` right before the summary (it makes a blank page).

## Build and checks (all required)
- `tools/pdf.sh <your .hi.md>`.
- Markdown table count = `<table` count in `pandoc FILE -f gfm-tex_math_dollars -t html5`.
- Render every page (`pdftoppm -r 45`) and look: no orphan heading, no near-empty or blank page, no split short table, no tofu, SVGs readable.
- `pdffonts` should show Noto Serif Devanagari embedded (not Type 3).

## Report (under 400 words)
Pages, table check, the term table size and how many rows are BPSC / स्रोत ✓ / ⚠️ अपुष्ट, Hindi OCR slips you fixed (PYQ id, wrong → right, checked on page image), terms you could not confirm, searches used.
