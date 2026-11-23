"""Add official final answers to the prelims catalog files.

Usage: python3 tools/add_answers.py   (run from the "bpsc prep" folder)
Each key PDF lists 4 booklet series side by side. Our booklets are always the FIRST column
(68th A, 69th A, 70th Dec E, 70th re-exam I, 71st E), so only that column is read.
"""
import json
import re
import subprocess

KEYS = {  # tagged file -> answer key PDF
    "68th-prelims-GS": "68th-final-key",
    "69th-prelims-GS": "69th-final-key",
    "70th-prelims-GS-13Dec2024": "70th-final-key-13Dec2024",
    "70th-prelims-GS-04Jan2025-reexam": "70th-final-key-04Jan2025-reexam",
    "71st-prelims-GS": "71st-final-key",
}
ROW = re.compile(r"^\s*(\d{1,3})\.?\s+(A|B|C|D|E|Deleted)\b")
# Remarks BPSC printed beside the wrong row (checked by hand): (file, printed row) -> real qno
NOTE_MOVES = {("71st-prelims-GS", 132): 134}  # platinum/carcinoma remark belongs to Q134
BOILERPLATE = re.compile(r"no objection received|provisional answer is now final", re.I)


def read_key(pdf):
    text = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True, check=True).stdout
    answers, notes, cur = {}, {}, None
    for line in text.splitlines():
        if m := ROW.match(line):
            cur = int(m[1])
            answers[cur] = m[2]
            cells = re.split(r"\s{2,}", line.strip())
            notes[cur] = " ".join(cells[8:])  # after 4 × (qno, answer) pairs
        elif cur and line.startswith(" " * 40) and line.strip():  # remark wrapped onto its own line
            notes[cur] += " " + line.strip()
    return answers, {q: re.sub(r"\s+", " ", n).strip() for q, n in notes.items()}


for tagged, key in KEYS.items():
    answers, notes = read_key(f"papers/answer-keys/{key}.pdf")
    for (f, src), dst in NOTE_MOVES.items():
        if f == tagged:
            notes[dst], notes[src] = notes[src], ""
    assert sorted(answers) == list(range(1, 151)), f"{key}: got {len(answers)} answers"
    path = f"papers/catalog/{tagged}.tagged.jsonl"
    qs = [json.loads(l) for l in open(path, encoding="utf-8")]
    for q in qs:
        n = int(q["qno"])
        q["answer"] = answers[n]
        q.pop("answer_note", None)
        if notes[n] and not BOILERPLATE.search(notes[n]):
            q["answer_note"] = notes[n]
    with open(path, "w", encoding="utf-8") as f:
        f.writelines(json.dumps(q, ensure_ascii=False) + "\n" for q in qs)
    dist = {a: list(answers.values()).count(a) for a in "ABCDE"} | {"Deleted": list(answers.values()).count("Deleted")}
    print(f"{tagged}: {dist}, {sum(1 for q in qs if 'answer_note' in q)} with notes")
