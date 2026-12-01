#!/bin/sh
# Build the HTML and PDF versions of the After LUMA report.
set -e
cd "$(dirname "$0")/../.."
pandoc "reports/After LUMA report.md" -f markdown -t html5 -s \
  --metadata title="After LUMA" --metadata pagetitle="After LUMA" \
  -H reports/build/head.html -o "reports/After LUMA report.html"
python3 reports/build/inline.py "reports/After LUMA report.html"
python3 reports/build/toc.py "reports/After LUMA report.html"
node reports/build/pdf.js "reports/After LUMA report.html" "reports/After LUMA report.pdf"
# Second pass: read each chapter's page from the PDF into the contents, then print again.
python3 reports/build/toc.py "reports/After LUMA report.html" "reports/After LUMA report.pdf"
node reports/build/pdf.js "reports/After LUMA report.html" "reports/After LUMA report.pdf"

# Substack version, Spanish, shorter.
SUB="substack/LUMA se va ahora qué hacemos (versión corta)"
pandoc "$SUB.md" -f markdown -t html5 -s -V lang=es \
  --metadata title="LUMA se va, ¿ahora qué hacemos?" --metadata pagetitle="LUMA se va" \
  -H reports/build/head.html -o "$SUB.html"
python3 reports/build/inline.py "$SUB.html"
node reports/build/pdf.js "$SUB.html" "$SUB.pdf" "LUMA se va, ¿ahora qué hacemos? 1 de diciembre de 2026"

# Part two memo, English.
MEMO="reports/How the trust gets built"
pandoc "$MEMO.md" -f markdown -t html5 -s \
  --metadata title="How the trust gets built" --metadata pagetitle="How the trust gets built" \
  -H reports/build/head.html -o "$MEMO.html"
python3 reports/build/inline.py "$MEMO.html"
node reports/build/pdf.js "$MEMO.html" "$MEMO.pdf" "How the trust gets built. Dec. 1, 2026"

# Part two Substack, Spanish.
SUB2="substack/LUMA se va, cómo se hace (segunda parte)"
pandoc "$SUB2.md" -f markdown -t html5 -s -V lang=es \
  --metadata title="LUMA se va. ¿Cómo se hace lo que hay que hacer?" --metadata pagetitle="LUMA se va, segunda parte" \
  -H reports/build/head.html -o "$SUB2.html"
python3 reports/build/inline.py "$SUB2.html"
node reports/build/pdf.js "$SUB2.html" "$SUB2.pdf" "LUMA se va, segunda parte. 1 de diciembre de 2026"
