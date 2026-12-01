"""Flag style problems in prose: dashes and hyphens outside links, code, quotes of names, and single digits outside tables."""
import re, sys
for p in sys.argv[1:]:
    s = open(p, encoding="utf-8").read()
    for i, l in enumerate(s.splitlines(), 1):
        t = re.sub(r'\]\([^)]*\)', ']', l); t = re.sub(r'`[^`]*`', '', t)
        if '—' in t or '–' in t: print(p, i, 'DASH')
        for w in re.findall(r'\S*[A-Za-zÁÉÍÓÚáéíóúñ]-[A-Za-zÁÉÍÓÚáéíóúñ]\S*', t): print(p, i, 'HYPHEN', w)
        if l.startswith('|') or l.startswith('#'): continue
        for m in re.finditer(r'(?<![\d.,$\w/])([1-9])(?![\d.,%\w/])', t):
            print(p, i, 'DIGIT', t[max(0, m.start()-25):m.end()+15])
