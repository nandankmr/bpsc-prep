#!/bin/sh
# Markdown study doc -> PDF (pandoc + headless Chrome, both already installed).
# Dollar-math is off: codes like RAIN = 8$%6 must print literally.
# Usage: tools/pdf.sh notes/H6-national-movement/01-moderates.md   -> writes the .pdf next to it
set -e
in="$1"; [ -f "$in" ] || { echo "usage: tools/pdf.sh file.md" >&2; exit 1; }
here=$(cd "$(dirname "$0")" && pwd)
out="${in%.md}.pdf"
html=$(mktemp -t bpscdoc).html
title=$(grep -m1 '^# ' "$in" | sed 's/^# //')
hicss=""; case "$in" in *.hi.md) hicss="$here/doc-hi.css";; esac   # Hindi docs: Noto Serif Devanagari
pandoc "$in" -f gfm-tex_math_dollars -t html5 -s --embed-resources --css "$here/doc.css" ${hicss:+--css "$hicss"} \
  --metadata title="${title:-Study notes}" --resource-path="$(dirname "$in")" \
  -V header-includes='<style>header#title-block-header{display:none}</style>' -o "$html"
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless=new --disable-gpu \
  --no-pdf-header-footer --print-to-pdf="$out" "file://$html" 2>/dev/null
rm -f "$html"
echo "$out"
