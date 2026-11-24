"""Draw Bihar's 38 districts as an inline SVG, optionally highlighting some with numbered badges.

Usage:
  python3 tools/bihar_map.py                                  # plain labelled map -> stdout
  python3 tools/bihar_map.py "Aurangabad=1" "Arwal=1" "Gaya=2"  # districts shaded, badge = item number
  add --hi for Hindi district labels

Boundaries: tools/geo/bihar-districts.geojson, a subset of geoBoundaries IND ADM2 (2021; source Pathways Data /
lgdirectory.gov.in), licensed ODbL 1.0. Credit "District boundaries: geoBoundaries (ODbL)" in the doc's sources.
"""
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
HI = {"Araria": "अररिया", "Arwal": "अरवल", "Aurangabad": "औरंगाबाद", "Banka": "बाँका", "Begusarai": "बेगूसराय",
      "Bhagalpur": "भागलपुर", "Bhojpur": "भोजपुर", "Buxar": "बक्सर", "Darbhanga": "दरभंगा", "Gaya": "गया",
      "Gopalganj": "गोपालगंज", "Jamui": "जमुई", "Jehanabad": "जहानाबाद", "Kaimur": "कैमूर", "Katihar": "कटिहार",
      "Khagaria": "खगड़िया", "Kishanganj": "किशनगंज", "Lakhisarai": "लखीसराय", "Madhepura": "मधेपुरा",
      "Madhubani": "मधुबनी", "Munger": "मुंगेर", "Muzaffarpur": "मुज़फ़्फ़रपुर", "Nalanda": "नालंदा", "Nawada": "नवादा",
      "West Champaran": "पश्चिम चंपारण", "Patna": "पटना", "East Champaran": "पूर्वी चंपारण", "Purnia": "पूर्णिया",
      "Rohtas": "रोहतास", "Saharsa": "सहरसा", "Samastipur": "समस्तीपुर", "Saran": "सारण", "Sheikhpura": "शेखपुरा",
      "Sheohar": "शिवहर", "Sitamarhi": "सीतामढ़ी", "Siwan": "सीवान", "Supaul": "सुपौल", "Vaishali": "वैशाली"}
RENAME = {"Kaimur (Bhabua)": "Kaimur", "Pashchim Champaran": "West Champaran", "Purba Champaran": "East Champaran"}


def rings(geom):
    polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
    return [p[0] for p in polys]


def centroid(ring):
    a = cx = cy = 0.0
    for (x1, y1), (x2, y2) in zip(ring, ring[1:] + ring[:1]):
        c = x1 * y2 - x2 * y1
        a += c; cx += (x1 + x2) * c; cy += (y1 + y2) * c
    return (cx / (3 * a), cy / (3 * a)) if a else ring[0]


def main(args):
    hindi = "--hi" in args
    marks = dict(a.split("=", 1) for a in args if "=" in a)
    feats = json.load(open(os.path.join(HERE, "geo", "bihar-districts.geojson")))["features"]
    W, PAD = 640, 12
    lat0 = math.radians(25.9)
    pts = [(x * math.cos(lat0), y) for f in feats for r in rings(f["geometry"]) for x, y in r]
    minx, maxx = min(p[0] for p in pts), max(p[0] for p in pts)
    miny, maxy = min(p[1] for p in pts), max(p[1] for p in pts)
    s = (W - 2 * PAD) / (maxx - minx)
    H = int((maxy - miny) * s + 2 * PAD)
    P = lambda x, y: (PAD + (x * math.cos(lat0) - minx) * s, PAD + (maxy - y) * s)
    font = "'Noto Serif Devanagari', serif" if hindi else "-apple-system, Helvetica, sans-serif"
    out = [f'<svg viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" font-family="{font}" font-size="8.5" text-anchor="middle">']
    labels = []
    for f in feats:
        name = RENAME.get(f["properties"]["shapeName"], f["properties"]["shapeName"])
        hit = name in marks
        biggest = max(rings(f["geometry"]), key=len)
        for r in rings(f["geometry"]):
            d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in (P(*p) for p in r)) + " Z"
            out.append(f'<path d="{d}" fill="{"#f6c89f" if hit else "#eef5f8"}" stroke="#7a8b99" stroke-width="0.6"/>')
        cx, cy = P(*centroid(biggest))
        labels.append((cx, cy, HI[name] if hindi else name, marks.get(name)))
    for cx, cy, label, badge in labels:
        out.append(f'<text x="{cx:.1f}" y="{cy + 3:.1f}" fill="#33424f">{label}</text>')
        if badge:
            out.append(f'<circle cx="{cx:.1f}" cy="{cy - 9:.1f}" r="7" fill="#c0392b"/>'
                       f'<text x="{cx:.1f}" y="{cy - 6:.1f}" fill="#fff" font-weight="bold" font-size="8.5">{badge}</text>')
    out.append("</svg>")
    print("".join(out))


if __name__ == "__main__":
    main(sys.argv[1:])
