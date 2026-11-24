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


def link(q, up="../"):
    """Link to the source PDF. `up` = path from the markdown file to papers/ (INDEX.md: ../, by-subject/: ../../).
    GitHub's PDF viewer ignores #page, so the page number is also in the link text."""
    page = f", page {q['page']}" if q.get("page") else ""
    anchor = f"#page={q['page']}" if q.get("page") else ""
    return f"[📄 {q['pdf'].split('/')[-1]}{page}]({up}{q['pdf']}{anchor})"


def label(q):
    exam = f"{q['exam']}th".replace("71th", "71st") + (" re-exam" if q.get("sitting") == "2025-01-04" else "")
    where = f"Prelims Q{q['qno']}" if q["stage"] == "prelims" else f"Mains {q['paper']} Q{q['qno']}"
    return f"{exam} · {where}"


def block(q):
    """One question as a readable card: header, question, options, answer hidden in a click-to-open box."""
    flag = " · 🏛️ Bihar" if q.get("bihar") else ""
    marks = f" · {q['marks']} marks" if q.get("marks") else ""
    out = [f"**{q['id']}** · {label(q)}{marks}{flag} · {link(q, '../../')}", "", q["question"].replace("\n", " "), ""]
    if q.get("options"):
        out += [f"- **({k})** {v}" for k, v in q["options"].items()] + [""]
    if q.get("answer"):
        a = q["answer"]
        text = "Deleted by BPSC (no answer)" if a == "Deleted" else f"**({a})** {q['options'].get(a, '')}"
        out += ["<details><summary>Show answer</summary>", "", text]
        if q.get("answer_note"):
            out += ["", f"> *BPSC's explanation:* {q['answer_note']}"]
        out += ["", "</details>", ""]
    if q.get("ocr_note"):
        out += [f"*⚠️ {q['ocr_note']}*", ""]
    return "\n".join(out + ["---", ""])


os.makedirs(f"{CAT}/by-subject", exist_ok=True)
for s in SUBJECTS:
    group = [q for q in qs if q["subject"] == s]
    if not group:
        continue
    out = [f"# {s}: previous-year questions\n",
           f"{len(group)} questions from the 68th–71st papers, grouped by topic (most-asked first). "
           "Answers are hidden: try the question, then click **Show answer**.\n"]
    for topic, items in sorted(collections.Counter(q["topic"] for q in group).items(), key=lambda t: -t[1]):
        out.append(f"\n## {topic} ({items})\n")
        out += [block(q) for q in group if q["topic"] == topic]
    open(f"{CAT}/by-subject/{s.replace(' & ', '-and-').replace(' ', '-')}.md", "w", encoding="utf-8").write("\n".join(out) + "\n")

# Hindi question bank: BPSC's own Hindi text (question_hi), grouped by subject, then study bucket.
SUBJ_HI = {"History": "इतिहास", "Geography": "भूगोल", "Polity": "भारतीय राजव्यवस्था", "Economy": "अर्थव्यवस्था",
           "General Science": "सामान्य विज्ञान", "Science & Tech": "विज्ञान एवं प्रौद्योगिकी", "Environment": "पर्यावरण",
           "Current Affairs": "समसामयिकी", "Mental Ability": "मानसिक क्षमता", "Essay": "निबंध"}
BUCKET_HI = {  # headings only (my labels), not exam content
    "H1": "प्राचीन भारत", "H2": "प्राचीन बिहार एवं धर्म", "H3": "मध्यकालीन भारत", "H4": "औपनिवेशिक शासन, शिक्षा एवं प्रेस",
    "H5": "1857 का विद्रोह, जनजातीय एवं किसान आंदोलन", "H6": "राष्ट्रीय आंदोलन (1885–1947)", "H7": "बिहार में स्वतंत्रता आंदोलन",
    "H8": "कला एवं संस्कृति", "G1": "भौतिक भूगोल", "G2": "विश्व भूगोल", "G3": "भारत का भौतिक भूगोल", "G4": "भारत का आर्थिक भूगोल",
    "G5": "बिहार का भूगोल", "P1": "संविधान की मूल बातें एवं संशोधन", "P2": "मौलिक अधिकार, नीति-निदेशक तत्व, मौलिक कर्तव्य",
    "P3": "संघ की कार्यपालिका एवं संसद", "P4": "राज्य की कार्यपालिका एवं विधानमंडल", "P5": "न्यायपालिका", "P6": "पंचायती राज एवं नगरीय निकाय",
    "P7": "संवैधानिक निकाय एवं संघवाद", "P8": "राजनीति एवं शासन के मुद्दे", "E1": "समष्टि अर्थशास्त्र, बजट एवं राजकोष",
    "E2": "मुद्रा एवं बैंकिंग", "E3": "योजना, गरीबी एवं योजनाएँ", "E4": "कृषि एवं उद्योग", "E5": "बाह्य क्षेत्र", "E6": "बिहार की अर्थव्यवस्था",
    "S1": "भौतिकी", "S2": "रसायन विज्ञान", "S3": "जीव विज्ञान: मानव शरीर एवं स्वास्थ्य", "S4": "जीव विज्ञान: पादप, कोशिका, आनुवंशिकी",
    "T1": "अंतरिक्ष एवं रक्षा प्रौद्योगिकी", "T2": "सूचना प्रौद्योगिकी, एआई एवं साइबर", "T3": "ऊर्जा एवं उभरती प्रौद्योगिकी",
    "T4": "विकास में विज्ञान-प्रौद्योगिकी", "V1": "पारिस्थितिकी एवं जैव विविधता", "V2": "जलवायु, प्रदूषण एवं संरक्षण",
    "C1": "राष्ट्रीय समसामयिकी", "C2": "अंतरराष्ट्रीय समसामयिकी", "C3": "पुरस्कार, खेल एवं व्यक्तित्व", "C4": "बिहार समसामयिकी",
    "M1": "अंकगणित", "M2": "तार्किक क्षमता", "M3": "आँकड़ों का विश्लेषण", "X1": "निबंध: दार्शनिक/सूक्ति", "X2": "निबंध: समाज एवं शिक्षा",
    "X3": "निबंध: अर्थव्यवस्था एवं कृषि", "X4": "निबंध: विज्ञान एवं पर्यावरण", "X5": "निबंध: राष्ट्र एवं विश्व"}


def block_hi(q):
    exam = f"{q['exam']}वीं" + (" (पुनर्परीक्षा)" if q.get("sitting") == "2025-01-04" else "")
    where = f"प्रारंभिक परीक्षा, प्रश्न {q['qno']}" if q["stage"] == "prelims" else f"मुख्य परीक्षा {q['paper']}, प्रश्न {q['qno']}"
    marks = f" · {q['marks']} अंक" if q.get("marks") else ""
    flag = " · 🏛️ बिहार" if q.get("bihar") else ""
    out = [f"**{q['id']}** · {exam} {where}{marks}{flag} · {link({**q, 'page': q.get('hi_page') or q.get('page')}, '../../')}", "", q["question_hi"].replace("\n", " "), ""]
    opts = q.get("options_hi") or {}
    if opts:
        out += [f"- **({k})** {v}" for k, v in opts.items()] + [""]
    if q.get("answer"):
        a = q["answer"]
        text = "BPSC द्वारा प्रश्न निरस्त (Deleted)" if a == "Deleted" else f"**({a})** {opts.get(a, q['options'].get(a, ''))}"
        out += ["<details><summary>उत्तर देखें</summary>", "", text, "", f"*English:* {q['question'][:160]}", "", "</details>", ""]
    if q.get("hi_note"):
        out += [f"*⚠️ {q['hi_note']}*", ""]
    return "\n".join(out + ["---", ""])


hi_qs = [q for q in qs if q.get("question_hi")]
if hi_qs:
    os.makedirs(f"{CAT}/by-subject-hi", exist_ok=True)
    for s in SUBJECTS:
        group = [q for q in hi_qs if q["subject"] == s]
        if not group:
            continue
        out = [f"# {SUBJ_HI[s]}: पिछले वर्षों के प्रश्न ({s})\n",
               f"BPSC 68वीं–71वीं परीक्षाओं के {len(group)} प्रश्न, BPSC के अपने हिंदी पाठ में। पहले प्रश्न हल करें, फिर **उत्तर देखें** पर क्लिक करें।\n"]
        for code, n in collections.Counter(q.get("subtopic") for q in group).most_common():
            out.append(f"\n## {BUCKET_HI.get(code, code)} ({n})\n")
            out += [block_hi(q) for q in group if q.get("subtopic") == code]
        open(f"{CAT}/by-subject-hi/{s.replace(' & ', '-and-').replace(' ', '-')}.md", "w", encoding="utf-8").write("\n".join(out) + "\n")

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
