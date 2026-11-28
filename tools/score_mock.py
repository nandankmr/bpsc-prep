#!/usr/bin/env python3
"""Score a prelims mock against the official final key in the catalog.

Usage:  python3 tools/score_mock.py 71 practice/mocks/71st-baseline/answers.txt
Answers file: one answer per line as "N X" (e.g. "17 B"), X in A-E.
E = not attempted (0 marks). A missing or blank line also counts as not attempted.
Marking: +1 correct, -1/3 wrong. Questions BPSC deleted are not counted.
Writes a Markdown report next to the answers file (result.md) and prints a summary.
"""
import json, sys, re, collections, pathlib

CAT = pathlib.Path(__file__).resolve().parent.parent / "papers/catalog/questions.jsonl"


def load_key(exam):
    qs = [json.loads(l) for l in open(CAT, encoding="utf-8")]
    return {int(q["qno"]): q for q in qs if str(q["exam"]) == str(exam) and q["stage"] == "prelims"
            and "sitting" not in q}


def parse(path):
    ans = {}
    for line in open(path, encoding="utf-8"):
        m = re.match(r"\s*(\d+)\s*[.):-]?\s*([A-Ea-e])?\s*$", line)
        if m and m.group(2):
            ans[int(m.group(1))] = m.group(2).upper()
    return ans


def score(key, ans):
    rows = collections.defaultdict(lambda: collections.Counter())
    wrong = []
    for n, q in sorted(key.items()):
        s = q["subject"]
        if q["answer"] == "Deleted":
            rows[s]["deleted"] += 1
            continue
        a = ans.get(n, "E")
        rows[s]["total"] += 1
        if a == "E":
            rows[s]["skipped"] += 1
        elif a == q["answer"]:
            rows[s]["right"] += 1
        else:
            rows[s]["wrong"] += 1
            wrong.append((n, q, a))
    for c in rows.values():
        c["marks"] = c["right"] - c["wrong"] / 3
    return rows, wrong


def report(exam, rows, wrong, out):
    tot = collections.Counter()
    for c in rows.values():
        tot.update(c)
    marks = tot["right"] - tot["wrong"] / 3
    lines = [f"# BPSC {exam} Prelims mock: result", "",
             f"**Score: {marks:.2f}** out of {tot['total']} counted questions "
             f"({tot['deleted']} deleted by BPSC). Right {tot['right']} · wrong {tot['wrong']} · "
             f"not attempted {tot['skipped']}.", "",
             "UR cut-off for the 71st Prelims was **88** (68th–70th: 91–91.67). Aim for 100+ in mocks.", "",
             "| Subject | Questions | Right | Wrong | Skipped | Marks | Accuracy |", "|---|---|---|---|---|---|---|"]
    for s, c in sorted(rows.items(), key=lambda kv: -kv[1]["total"]):
        att = c["right"] + c["wrong"]
        acc = f"{100 * c['right'] / att:.0f}%" if att else "–"
        lines.append(f"| {s} | {c['total']} | {c['right']} | {c['wrong']} | {c['skipped']} | {c['marks']:.2f} | {acc} |")
    lines += ["", "## Questions to review (wrong answers)", "",
              "| Q | Your answer | Key | Subject · topic |", "|---|---|---|---|"]
    lines += [f"| {n} | {a} | {q['answer']} | {q['subject']} · {q.get('topic', '')} |" for n, q, a in wrong]
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return marks


def _selfcheck():
    key = {1: {"subject": "X", "answer": "A"}, 2: {"subject": "X", "answer": "B"},
           3: {"subject": "Y", "answer": "Deleted"}, 4: {"subject": "Y", "answer": "C"}}
    rows, wrong = score(key, {1: "A", 2: "C", 4: "E"})
    assert rows["X"]["right"] == 1 and rows["X"]["wrong"] == 1 and abs(rows["X"]["marks"] - 2 / 3) < 1e-9
    assert rows["Y"]["deleted"] == 1 and rows["Y"]["skipped"] == 1 and len(wrong) == 1


if __name__ == "__main__":
    _selfcheck()
    exam, path = sys.argv[1], pathlib.Path(sys.argv[2])
    key = load_key(exam)
    assert len(key) == 150, f"expected 150 questions for the {exam}th, found {len(key)}"
    rows, wrong = score(key, parse(path))
    m = report(exam, rows, wrong, path.with_name("result.md"))
    print(f"Score {m:.2f}. Report: {path.with_name('result.md')}")
