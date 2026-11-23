"""Merge subtopic labels and rank study buckets by expected marks per hour.

Usage: python3 tools/priority.py   (run from the "bpsc prep" folder)
1. If papers/catalog/_map/out-*.jsonl exist (fresh labels), copies their `subtopic` into the *.tagged.jsonl files.
2. Rebuilds the catalog.
3. Writes STUDY-PRIORITY.md.
"""
import collections
import glob
import json
import re
import subprocess

CAT = "papers/catalog"

# One-line names, and hours to reach exam level from zero for THIS user (engineer, BCA/MCA,
# strong maths and computing). ponytail: hand estimates; re-tune after the first mock tests.
BUCKETS = {
    "H1": ("Ancient India", 35), "H2": ("Ancient Bihar & religions", 15), "H3": ("Medieval India", 30),
    "H4": ("Colonial rule, education, press", 25), "H5": ("1857, tribal & peasant movements", 12),
    "H6": ("National movement 1885–1947", 40), "H7": ("Freedom movement in Bihar", 20), "H8": ("Art & culture", 25),
    "G1": ("Physical geography", 20), "G2": ("World geography", 20), "G3": ("Indian physical geography", 25),
    "G4": ("Indian economic geography", 25), "G5": ("Bihar geography", 20),
    "P1": ("Constitution basics & amendments", 15), "P2": ("FR, DPSP, duties", 12), "P3": ("Union executive & Parliament", 20),
    "P4": ("State executive & legislature", 10), "P5": ("Judiciary", 10), "P6": ("Panchayati Raj & local bodies", 8),
    "P7": ("Constitutional bodies & federalism", 15), "P8": ("Politics & governance issues", 15),
    "E1": ("Macro basics, budget, fiscal", 15), "E2": ("Money & banking", 12), "E3": ("Planning, poverty, schemes", 15),
    "E4": ("Agriculture & industry", 12), "E5": ("External sector", 10), "E6": ("Bihar economy", 20),
    "S1": ("Physics", 6), "S2": ("Chemistry", 15), "S3": ("Biology: human body & health", 25), "S4": ("Biology: plants, cells, genetics", 15),
    "T1": ("Space & defence tech", 8), "T2": ("IT, AI, cyber", 4), "T3": ("Energy, materials, emerging tech", 8),
    "T4": ("S&T in development (India & Bihar)", 8),
    "V1": ("Ecology & biodiversity", 12), "V2": ("Climate, pollution, conservation", 10),
    "C1": ("National current affairs", None), "C2": ("International current affairs", None),
    "C3": ("Awards, sports, persons", None), "C4": ("Bihar current affairs", None),
    "M1": ("Arithmetic", 6), "M2": ("Reasoning", 8), "M3": ("Data interpretation", 5),
    "X1": ("Essay: philosophical/proverb", None), "X2": ("Essay: society & education", None),
    "X3": ("Essay: economy & agriculture", None), "X4": ("Essay: S&T & environment", None),
    "X5": ("Essay: nation & world", None),
}

# 1. merge
sub = {}
for f in glob.glob(f"{CAT}/_map/out-*.jsonl"):
    for l in open(f):
        r = json.loads(l)
        assert r["subtopic"] in BUCKETS, r
        sub[r["id"]] = r["subtopic"]
for f in glob.glob(f"{CAT}/*.tagged.jsonl"):
    qs = [json.loads(l) for l in open(f, encoding="utf-8")]
    for q in qs:
        q["subtopic"] = sub.get(q["id"], q.get("subtopic"))
        assert q["subtopic"] in BUCKETS, q["id"]
    open(f, "w", encoding="utf-8").writelines(json.dumps(q, ensure_ascii=False) + "\n" for q in qs)
subprocess.run(["python3", "tools/build_catalog.py"], check=True)

# 2. stats
qs = [json.loads(l) for l in open(f"{CAT}/questions.jsonl", encoding="utf-8")]
EXAMS = [68, 69, 70, 71]
def counted(q):
    """Share of a mains item's marks that actually counts. Long (a)/(b) questions are either/or,
    and GS1 Q7/Q8 each offer two data sets (answer one), so those count half. Short-answer sets are compulsory."""
    m = q.get("marks") or 0
    return 0.5 if m >= 30 or (q["paper"] == "GS1" and re.match(r"[78]", q["qno"])) else 1


pre = collections.defaultdict(lambda: collections.Counter())  # code -> exam -> questions (70th averaged over 2 sittings)
mains = collections.defaultdict(lambda: collections.Counter())  # code -> exam -> marks
for q in qs:
    c = q["subtopic"]
    if q["stage"] == "prelims":
        pre[c][q["exam"]] += 0.5 if q["exam"] == 70 else 1
    elif q["paper"] != "ESSAY":
        mains[c][q["exam"]] += (q.get("marks") or 0) * counted(q)

# check the counted-marks rule: every GS paper must total its 300 marks
tot = collections.Counter()
for q in qs:
    if q["stage"] == "mains" and q["paper"] != "ESSAY":
        tot[(q["exam"], q["paper"])] += (q.get("marks") or 0) * counted(q)
assert all(abs(v - 300) <= 2 for v in tot.values()), tot

rows = []
for c, (name, hours) in BUCKETS.items():
    if c.startswith("X"):
        continue
    p = sum(pre[c].values()) / 4
    m = sum(mains[c].values()) / 4
    years = sum(1 for e in EXAMS if pre[c][e] or mains[c][e])
    tier = 1 if p >= 7 or m >= 60 else 2 if p >= 3.5 or m >= 25 else 3
    per_hr = (p + m / 10) / hours if hours else None  # 10 mains marks ≈ 1 prelims question of value
    rows.append((tier, -(per_hr or 0), c, name, p, m, years, hours, per_hr))
rows.sort()

out = ["# Study priority: highest expected marks first",
       "",
       "Built from all 1,055 questions in the 68th–71st papers, with each question placed in one study bucket (`subtopic`, see `tools/TAGGING.md`). Regenerate with `python3 tools/priority.py`.",
       "",
       "- **Prelims Q/paper:** average questions per 150-question paper. The 70th's two sittings are averaged.",
       "- **Mains marks/yr:** average marks that **count** per year, out of 600 (GS1 + GS2). Each section has one compulsory short-answer set plus two either/or long questions, and GS1 Q7/Q8 (data interpretation) each offer two data sets of which you answer one. Choice items are therefore weighted ½.",
       "- **Years:** in how many of the 4 years the bucket appeared at all. 4/4 means it's always there.",
       "- **Hours:** my rough estimate of the time it takes **you** (engineer, MCA) to reach exam level from zero. These are judgement, not data; re-tune them after your first mock tests.",
       "- **Value/hr:** (prelims Q + mains marks ÷ 10) ÷ hours. Higher means more marks per hour of study.",
       "- **Tier:**",
       "  - **1:** ≥ 7 prelims Q/paper or ≥ 60 mains marks/yr",
       "  - **2:** ≥ 3.5 prelims Q/paper or ≥ 25 mains marks/yr",
       "  - **3:** the rest",
       "",
       "Current affairs has no fixed syllabus, so it's a **daily 30-minute habit** rather than a ranked block.",
       ""]
for t in (1, 2, 3):
    out += [f"## Tier {t}", "", "| # | Bucket | Prelims Q/paper | Mains marks/yr | Years | Hours | Value/hr |", "|---|---|---|---|---|---|---|"]
    n = 0
    for tier, _, c, name, p, m, years, hours, per_hr in rows:
        if tier != t:
            continue
        n += 1
        out.append(f"| {n} | **{c}** {name} | {p:.1f} | {m:.0f} | {years}/4 | {hours or 'daily'} | {f'{per_hr:.2f}' if per_hr else '—'} |")
    out.append("")

ess = collections.Counter(q["subtopic"] for q in qs if q["paper"] == "ESSAY")
out += ["## Essay themes (48 topics offered over 4 years; you write 3 essays, one from each section)", "",
        *[f"- **{c}** {BUCKETS[c][0]}: {n} topics offered" for c, n in ess.most_common()], ""]
bihar = collections.Counter(q["subtopic"] for q in qs if q.get("bihar"))
out += ["## Where the Bihar questions sit", "", ", ".join(f"**{c}** {n}" for c, n in bihar.most_common()), ""]
open(f"{CAT}/STUDY-PRIORITY.md", "w", encoding="utf-8").write("\n".join(out))
print("\n".join(out))
