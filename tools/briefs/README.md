# Briefs for writing and reviewing study docs

Used to brief writer and reviewer agents. Each agent writes only its own files; the lead reviews and commits.

| File | Use |
|---|---|
| `doc-brief.md` | Writing one study doc to the CLAUDE.md standard (written for history; applies to all) |
| `polity-addendum.md` | Extra rules for polity docs (read after `doc-brief.md`) |
| `hindi-brief.md` | Writing the Hindi edition of a reviewed English doc |
| `review-brief.md` | Independent review of a finished doc (report only) |

`tools/check_doc.py <doc.md>…` runs the mechanical checks: pages, words, tables md = html, ★ count, headings, leftovers (repo paths, codes, calendar dates).

**Lead's review routine** (after every agent report): run `check_doc.py`; read the doc (SVGs stripped); re-check facts and PYQ keys that look off; grep for "Doc NN" cross-references; check that no PYQ is printed as an MCQ in two docs; render all pages (`pdftoppm -r 30`, contact sheet) and look; fix, rebuild, add the row to `notes/README.md`, commit, push.
