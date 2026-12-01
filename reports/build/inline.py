"""Post-process pandoc output: drop the duplicate title block, wrap tables for phone scrolling."""
import re, sys
p = sys.argv[1]
s = open(p, encoding="utf-8").read()
s = re.sub(r'<header id="title-block-header">.*?</header>', '', s, flags=re.S)
s = re.sub(r'<link rel="stylesheet" href="/dev/null" />\n?', '', s)
s = s.replace('<table>', '<div class="tablewrap"><table>').replace('</table>', '</table></div>')
open(p, "w", encoding="utf-8").write(s)
