# Brief: pair BPSC Hindi questions with their English twins

Repo: /Users/mac/bpsc prep. Read `tools/TAGGING.md` ("Hindi fields" and "Glossary") and the "Checks learned from past mistakes" section of `CLAUDE.md` first.

## Inputs (per paper)
- English, already clean and with official answers: `papers/catalog/<paper>.tagged.jsonl` (fields id, qno, question, options, page = the English PDF page).
- Hindi OCR: `papers/text-hi/<paper>.hi.txt`, made with Tesseract hin+eng at 300 dpi. Prelims pages were OCR'd as a left half then a right half, marked `=== Page N L ===` / `=== Page N R ===`; mains pages as `=== Page N ===`.
  - The OCR is good for the left column, but **noisier in the right column**, where watermark digits get mixed in and question numbers near the gutter are often misread.
- Source PDF: `papers/prelims/<paper>.pdf` or `papers/mains/<paper>.pdf`.
  - Booklets carry each question in Hindi and in English. In prelims, a Hindi page usually sits next to the English page with the same questions.
  - To read a page image: `pdftoppm -f N -l N -r 150 -png <pdf> /private/tmp/claude-501/-Users-mac--claude-spares-spare-rKg52G/aed3d28e-9389-4490-8ca1-fae31bb7d940/scratchpad/hi_<paper>` (add `-x/-y/-W/-H` to crop at higher dpi), then open it with the Read tool. Temp images go only in that scratchpad.

## Output 1: `papers/catalog/_hi/<paper>.hi.jsonl`
Exactly one line per English id, in the same order: `{"id": …, "question_hi": …, "options_hi": {"A": …}, "hi_page": N}`, plus `"hi_note"` only if something is uncertain.
- Use **BPSC's printed Hindi only. Never translate anything yourself.** Clean OCR noise conservatively: drop watermark digits and fix broken matras or conjuncts only where the reading is certain.
- Where the OCR is garbled (common in the right column), **read the page image** and transcribe what is printed.
- Numbers, symbols, formulas and English names stay as printed. Codes such as SPRING/UNUFRC stay in Latin script.
- Match by **content, not just number**: the options should correspond one-to-one with the English (same numbers, same names).
- If the Hindi truly can't be read even from the image, omit `question_hi`/`options_hi` for that id and add a `hi_note`.
- Write the file with a Python script (`json.dumps(..., ensure_ascii=False)`).

## Output 2: `papers/catalog/_hi/<paper>.terms.jsonl`
Collect 30–80 **exam terms** and how BPSC rendered them in Hindi in this paper: `{"en": "separate electorate", "hi": "पृथक निर्वाचन", "id": "<question id>"}`.
- Take terms only from aligned pairs, where you can see the English term and BPSC's Hindi for it.
- Prefer terms a Hindi-medium aspirant must recognise:
  - acts, policies and schemes
  - institutions and posts
  - movements and events
  - polity, economy and science concepts
  - geographical features
  - common exam phrasing ("Which of the following is correct", "More than one of the above")
- Skip ordinary words, and skip people's names unless the Hindi spelling is notable.
- `en` is lowercase unless it's a proper noun.

## Validate before finishing
- Line count equals the English file's, every id appears once, and the JSON is valid.
- Count how many entries have `question_hi`. Aim for all of them.
- Spot-check 10 random entries against the page image.

## Reply with
Coverage (n of N with Hindi), the ids with `hi_note`, the term count, and 3 sample pairs. Do NOT modify any file except your two outputs. Do NOT commit.
