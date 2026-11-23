"""Merge papers/catalog/*.tagged.jsonl -> questions.jsonl + INDEX.md + by-subject/*.md.

Usage: python3 tools/build_catalog.py   (run from the "bpsc prep" folder)
"""
import collections
import glob
import json
import os

CAT = "papers/catalog"
SUBJECTS = ["History", "Geography", "Polity", "Economy", "General Science", "Science & Tech",
            "Environment", "Current Affairs", "Mental Ability", "Essay"]

qs = [json.loads(l) for f in sorted(glob.glob(f"{CAT}/*.tagged.jsonl")) for l in open(f, encoding="utf-8") if l.strip()]
bad = [q["id"] for q in qs if q.get("subject") not in SUBJECTS]
assert not bad, f"unknown subject in {bad[:10]}"
ids = [q["id"] for q in qs]
assert len(ids) == len(set(ids)), "duplicate ids"
qs.sort(key=lambda q: (q["stage"] != "prelims", -q["exam"], q["id"]))

with open(f"{CAT}/questions.jsonl", "w", encoding="utf-8") as f:
    f.writelines(json.dumps(q, ensure_ascii=False) + "\n" for q in qs)

exams = sorted({(q["stage"], q["exam"]) for q in qs}, key=lambda s: (s[0] != "prelims", s[1]))
count = collections.Counter((q["subject"], q["stage"], q["exam"]) for q in qs)


def link(q):
    return f"[{q['id']}](../{q['pdf']}#page={q['page']})" if q.get("page") else f"[{q['id']}](../{q['pdf']})"


def line(q):
    text = q["question"].replace("\n", " ")
    opts = "  " + " · ".join(f"({k}) {v}" for k, v in q.get("options", {}).items()) if q.get("options") else ""
    marks = f" [{q['marks']}]" if q.get("marks") else ""
    flag = " 🏛️Bihar" if q.get("bihar") else ""
    ans = f"  → **Ans: {q['answer']}**" if q.get("answer") else ""
    note = f"\n  - *BPSC:* {q['answer_note']}" if q.get("answer_note") else ""
    return f"- **{link(q)}**{flag}{marks}: {text}{opts}{ans}{note}"


os.makedirs(f"{CAT}/by-subject", exist_ok=True)
for s in SUBJECTS:
    group = [q for q in qs if q["subject"] == s]
    if not group:
        continue
    out = [f"# {s}: previous-year questions\n", f"{len(group)} questions. Grouped by topic; newest first.\n"]
    for topic, items in sorted(collections.Counter(q["topic"] for q in group).items(), key=lambda t: -t[1]):
        out.append(f"\n## {topic} ({items})\n")
        out += [line(q) for q in group if q["topic"] == topic]
    open(f"{CAT}/by-subject/{s.replace(' & ', '-and-').replace(' ', '-')}.md", "w", encoding="utf-8").write("\n".join(out) + "\n")

hdr = " | ".join(f"{e}th {'P' if st == 'prelims' else 'M'}".replace("71th", "71st") for st, e in exams)
rows = [f"| [{s}](by-subject/{s.replace(' & ', '-and-').replace(' ', '-')}.md) | " +
        " | ".join(str(count[(s, st, e)]) for st, e in exams) + f" | {sum(count[(s, st, e)] for st, e in exams)} |"
        for s in SUBJECTS if any(count[(s, st, e)] for st, e in exams)]
topics = collections.Counter((q["subject"], q["topic"]) for q in qs)
bihar = [q for q in qs if q.get("bihar")]
notes = [q for q in qs if q.get("ocr_note")]
index = [
    "# BPSC CCE question catalog\n",
    f"**{len(qs)} questions** from the official 68th–71st papers (prelims GS plus mains GS1, GS2 and Essay). "
    "Source of truth: `questions.jsonl` (one JSON per line; the schema is in `../../tools/TAGGING.md`). "
    "Rebuild with `python3 tools/build_catalog.py`.\n",
    "P = Prelims, M = Mains. The 70th prelims counts both sittings (Dec 2024 and the Jan 2025 re-exam).\n",
    f"| Subject | {hdr} | Total |", "|---|" + "---|" * (len(exams) + 1), *rows,
    f"\n**Bihar-specific:** {len(bihar)} questions ({round(100 * len(bihar) / len(qs))}%)\n",
    "## Most-asked topics\n", "| Subject | Topic | Questions |", "|---|---|---|",
    *[f"| {s} | {t} | {n} |" for (s, t), n in topics.most_common(40)],
    f"\n## OCR caveats ({len(notes)})\n", *[f"- {link(q)}: {q['ocr_note']}" for q in notes],
]
open(f"{CAT}/INDEX.md", "w", encoding="utf-8").write("\n".join(index) + "\n")
print(f"{len(qs)} questions, {len(bihar)} bihar, {len(notes)} with ocr notes")
