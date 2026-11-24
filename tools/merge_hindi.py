"""Merge the Hindi pairing output into the catalog and build the glossary.

Usage: python3 tools/merge_hindi.py   (run from the "bpsc prep" folder)
1. papers/catalog/_hi/*.hi.jsonl     -> question_hi / options_hi / hi_page / hi_note on the matching *.tagged.jsonl entries
2. papers/catalog/_hi/*.terms.jsonl  -> papers/catalog/glossary.jsonl + glossary.md (BPSC's own Hindi renderings)
3. Rebuilds the catalog (which also writes the Hindi question bank).
"""
import collections
import glob
import json
import subprocess

CAT = "papers/catalog"
HI_FIELDS = ("question_hi", "options_hi", "hi_page", "hi_note")

hi = {}
for f in glob.glob(f"{CAT}/_hi/*.hi.jsonl"):
    for line in open(f, encoding="utf-8"):
        r = json.loads(line)
        hi[r["id"]] = r

qs_by_id = {}
for f in glob.glob(f"{CAT}/*.tagged.jsonl"):
    qs = [json.loads(l) for l in open(f, encoding="utf-8")]
    for q in qs:
        for k in HI_FIELDS:
            q.pop(k, None)
        for k in HI_FIELDS:
            if k in hi.get(q["id"], {}) and hi[q["id"]][k]:
                q[k] = hi[q["id"]][k]
        qs_by_id[q["id"]] = q
    open(f, "w", encoding="utf-8").writelines(json.dumps(q, ensure_ascii=False) + "\n" for q in qs)

# Glossary: group by normalised English term; most frequent BPSC Hindi form wins.
terms = collections.defaultdict(list)
for f in glob.glob(f"{CAT}/_hi/*.terms.jsonl"):
    for line in open(f, encoding="utf-8"):
        t = json.loads(line)
        if t.get("en") and t.get("hi"):
            terms[" ".join(t["en"].split()).strip(" .").lower()].append(t)

gloss = []
for key, rows in terms.items():
    forms = collections.Counter(" ".join(r["hi"].split()) for r in rows)
    best, *others = [h for h, _ in forms.most_common()]
    src = sorted({r["id"] for r in rows if r.get("id")})
    subj = collections.Counter(qs_by_id[s]["subject"] for s in src if s in qs_by_id).most_common(1)
    gloss.append({"en": rows[0]["en"].strip(), "hi": best, "alt_hi": others, "subject": subj[0][0] if subj else "General",
                  "source": src[:6], "uses": len(rows), "basis": "bpsc"})
gloss.sort(key=lambda g: (g["subject"], g["en"].lower()))
with open(f"{CAT}/glossary.jsonl", "w", encoding="utf-8") as fh:
    fh.writelines(json.dumps(g, ensure_ascii=False) + "\n" for g in gloss)

md = ["# BPSC English → Hindi term glossary",
      "",
      f"**{len(gloss)} terms**, each taken from BPSC's own bilingual question papers (68th–71st). Each term shows the Hindi BPSC printed alongside the English. "
      "If BPSC used more than one form, the most frequent one comes first and the rest are listed under *also*. These are the forms to use in Hindi answers and study docs.",
      ""]
for subj in sorted({g["subject"] for g in gloss}):
    md += [f"## {subj}", "", "| English | हिंदी (BPSC) | Also | Seen in |", "|---|---|---|---|"]
    for g in (x for x in gloss if x["subject"] == subj):
        md.append(f"| {g['en']} | **{g['hi']}** | {', '.join(g['alt_hi'])} | {', '.join(g['source'][:3])} |")
    md.append("")
open(f"{CAT}/glossary.md", "w", encoding="utf-8").write("\n".join(md))

have = sum(1 for q in qs_by_id.values() if q.get("question_hi"))
print(f"Hindi merged: {have}/{len(qs_by_id)} questions · glossary: {len(gloss)} terms")
subprocess.run(["python3", "tools/build_catalog.py"], check=True)
