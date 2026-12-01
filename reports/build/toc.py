"""Fill <nav id="toc"> from the page's h2 headings and part labels.
Usage: toc.py page.html            (links, page numbers left blank)
       toc.py page.html page.pdf   (adds the PDF page of each heading)"""
import html, re, subprocess, sys
p = sys.argv[1]; pdf = sys.argv[2] if len(sys.argv) > 2 else None
s = open(p, encoding="utf-8").read()
nav = re.search(r'<nav id="toc">.*?</nav>', s, flags=re.S)
after = s[nav.end():]
items = re.findall(r'<p class="part">(.*?)</p>|<h2 id="([^"]+)"[^>]*>(.*?)</h2>', after, flags=re.S)
def text(x): return html.unescape(re.sub(r'<[^>]+>', '', x)).strip()
pages = {}
if pdf:
    n = int(re.search(r'Pages:\s+(\d+)', subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
    txt = [subprocess.run(["pdftotext", "-layout", "-f", str(i), "-l", str(i), pdf, "-"], capture_output=True, text=True).stdout for i in range(1, n + 1)]
    # Skip the contents page itself, which lists every heading.
    start = next((i + 1 for i, t in enumerate(txt) if re.search(r'(?m)^\s*Contents\s*$', t)), 1)
    for part, hid, h in items:
        if not hid: continue
        t = re.sub(r'\s+', ' ', text(h))[:40]
        for i in range(start, n):
            lines = [re.sub(r'\s+', ' ', l).strip() for l in txt[i].splitlines()]
            if any(l.startswith(t) for l in lines):
                pages[hid] = i + 1; start = i; break
out = ['<nav id="toc"><ol>']
for part, hid, h in items:
    if part:
        out.append(f'<li class="toc-part">{part}</li>')
    else:
        out.append(f'<li><a href="#{hid}"><span class="t">{h}</span><span class="lead"></span><span class="pg">{pages.get(hid, "")}</span></a></li>')
out.append('</ol></nav>')
s = s[:nav.start()] + "\n".join(out) + after
open(p, "w", encoding="utf-8").write(s)
if pdf: print(f"toc: {len(pages)} headings paged")
