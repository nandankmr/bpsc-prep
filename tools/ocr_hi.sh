#!/bin/sh
# Hindi OCR of one paper (Tesseract hin+eng; model in tools/tessdata, gitignored).
# Usage: tools/ocr_hi.sh <pdf> <out.txt> [cols]
#   cols=2: two-column prelims booklets, so each page is OCR'd as left half then right half
# Output has "=== Page N L|R ===" markers. Hindi questions keep the English page order, so a Hindi
# page can be matched to its English twin by content. Numbers near the column gutter are unreliable.
set -e
pdf="$1"; out="$2"; cols="${3:-1}"
here=$(cd "$(dirname "$0")" && pwd)
tmp=$(mktemp -d)
n=$(pdfinfo "$pdf" 2>/dev/null | awk '/^Pages/{print $2}')
W=$((595 * 300 / 72)); H=$((842 * 300 / 72)); half=$((W / 2))
: > "$out"
p=1
while [ "$p" -le "$n" ]; do
  if [ "$cols" = 2 ]; then
    for side in L R; do
      x=0; [ "$side" = R ] && x=$half
      pdftoppm -f "$p" -l "$p" -r 300 -x "$x" -y 0 -W "$half" -H "$H" -png "$pdf" "$tmp/s" 2>/dev/null
      echo "=== Page $p $side ===" >> "$out"
      tesseract "$tmp"/s*.png - --tessdata-dir "$here/tessdata" -l hin+eng --psm 4 2>/dev/null >> "$out"
      rm -f "$tmp"/s*.png
    done
  else
    pdftoppm -f "$p" -l "$p" -r 300 -png "$pdf" "$tmp/s" 2>/dev/null
    echo "=== Page $p ===" >> "$out"
    tesseract "$tmp"/s*.png - --tessdata-dir "$here/tessdata" -l hin+eng --psm 4 2>/dev/null >> "$out"
    rm -f "$tmp"/s*.png
  fi
  p=$((p + 1))
done
rm -rf "$tmp"
