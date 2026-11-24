"""Mechanical checks for a study doc against the CLAUDE.md standard."""
import re, subprocess, sys, os
for p in sys.argv[1:]:
    s = open(p).read()
    body = re.sub(r'<svg.*?</svg>', '', s, flags=re.S)
    body_nohtml = re.sub(r'<[^>]+>', '', body)
    words = len(re.findall(r"[A-Za-z0-9₹%'’.-]+", body_nohtml))
    md_tables = len(re.findall(r'^\|\s*:?-{3}', s, re.M))
    html = subprocess.run(['pandoc', p, '-f', 'gfm-tex_math_dollars', '-t', 'html5'], capture_output=True, text=True).stdout
    html_tables = html.count('<table')
    pdf = p[:-3] + '.pdf'
    pages = len(re.findall(rb'/Type\s*/Page[^s]', open(pdf, 'rb').read())) if os.path.exists(pdf) else None
    stale = os.path.exists(pdf) and os.path.getmtime(pdf) < os.path.getmtime(p)
    core = s
    stars = len(re.findall(r'★', s)) - len(re.findall(r'★\s*=', s))
    heads = [h for h in re.findall(r'^##\s+(.*)$', s, re.M)]
    bad = []
    for pat, why in [(r'notes/|papers/|tools/|\.jsonl|\.md\b', 'repo path'), (r'\bcatalog\b', 'catalog'), (r'subtopic', 'subtopic'),
                     (r'\b[HSGMTEPVCX]\d{1,2}\b(?![-–]\d)', 'bucket code?'), (r'\b\d{1,2}\s*[–-]\s*\d{1,2}\s+(Nov|Dec|Jan|Feb)\w*\s+202[67]', 'calendar date?'),
                     (r'\bBlock \d', 'block name'), (r'engineer|send it to me', 'personal'), (r'\$[0-9]', 'dollar')]:
        for m in re.finditer(pat, body_nohtml):
            ctx = body_nohtml[max(0, m.start()-30):m.end()+30].replace('\n', ' ')
            bad.append(f'{why}: …{ctx}…')
    hdr = re.search(r'^\*Doc \d+ · Week \d+ · .*\*$', s, re.M)
    print(f'== {p}\n pages={pages}{" (PDF OLDER THAN MD)" if stale else ""} words≈{words} tables md={md_tables} html={html_tables} ★={stars} header={"ok" if hdr else "MISSING"}')
    print(' headings:', ' | '.join(heads))
    for k in ['Before you read', 'From earlier docs', 'The story', 'The picture', 'Traps', 'Exam corner', 'One-page summary', 'Sources', 'Answers']:
        if not any(k.lower() in h.lower() for h in heads): print('  missing heading:', k)
    for k in ['write five lines', '☐ next day', 'legend']:
        if k.lower() not in s.lower(): print('  missing:', k)
    for b in bad[:12]: print('  ', b)
    links = re.findall(r'\]\(([^)#:]+)\)|src="([^"]+)"', s)
    for a, b in links:
        t = a or b
        if t and not t.startswith('http') and not os.path.exists(os.path.join(os.path.dirname(p), t)): print('  dead link:', t)
