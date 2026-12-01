#!/bin/sh
# Build the HTML and PDF versions of the After LUMA report.
set -e
cd "$(dirname "$0")/../.."
pandoc "reports/After LUMA report.md" -f markdown -t html5 -s \
  --metadata title="After LUMA" --metadata pagetitle="After LUMA" \
  -H reports/build/head.html -o "reports/After LUMA report.html"
python3 reports/build/inline.py "reports/After LUMA report.html"
node reports/build/pdf.js "reports/After LUMA report.html" "reports/After LUMA report.pdf"

# Substack version, Spanish, shorter.
SUB="oped/LUMA se va ahora qué hacemos (versión corta)"
pandoc "$SUB.md" -f markdown -t html5 -s -V lang=es \
  --metadata title="LUMA se va, ¿ahora qué hacemos?" --metadata pagetitle="LUMA se va" \
  -H reports/build/head.html -o "$SUB.html"
python3 reports/build/inline.py "$SUB.html"
node reports/build/pdf.js "$SUB.html" "$SUB.pdf" "LUMA se va, ¿ahora qué hacemos? 1 de diciembre de 2026"
