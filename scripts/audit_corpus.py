#!/usr/bin/env python3
import json, re
from pathlib import Path

ROOT = Path('/home/advocatus/Documents/Lean/Lean Supreme Court Rules')
raw = json.loads((ROOT / 'corpus' / 'scr_2013_raw_pages.json').read_text(encoding='utf-8'))
gaz = json.loads((ROOT / 'corpus' / 'gazettes_raw_pages.json').read_text(encoding='utf-8'))

full_rules = "\n".join(f"[[PAGE {p}]]\n" + raw['pages'][str(p)] for p in range(1, 97))
full_amdt = "\n".join(f"[[PAGE {p}]]\n" + raw['pages'][str(p)] for p in [106, 107, 108, 109])

print("=== 1. ALL FORM REFERENCES IN ORDERS (pp. 1-59) ===")
body = "\n".join(f"[[PAGE {p}]]\n" + raw['pages'][str(p)] for p in range(1, 60))
for m in re.finditer(r'(?:Form\s*(?:No\.?)?\s*\d+|prescribed\s+fo[rn]{1,2}m)', body, re.I):
    p = body[:m.start()].rfind('[[PAGE ')
    pg = body[p:p+12].strip()
    ctx = re.sub(r'\s+', ' ', body[max(0, m.start()-40):m.end()+60])
    print(f"{pg}: {ctx}")

print("\n=== 2. ALL 'ORDER <ROMAN>' CROSS-REFERENCES IN ORDERS & FORMS ===")
xrefs = []
cur_page = 1
for pnum in list(range(1, 97)) + [107, 108, 109]:
    txt = raw['pages'][str(pnum)]
    for m in re.finditer(r'(?:rule\s+\d+(?:\s*\([^)]+\))?\s+of\s+)?Order\s+([IVXL]{1,8})(?:\s*,?\s*[Rr]ule\s+(\d+[A-Za-z]?(?:\s*\([^)]+\))?))?', txt):
        xrefs.append((pnum, m.group(0), m.group(1), m.group(2)))
print(f"Total Order cross-references found: {len(xrefs)}")
for pnum, full, ord_r, rul_r in xrefs:
    print(f"p.{pnum:3d}: {re.sub(r'\s+', ' ', full)}")

print("\n=== 3. ALL STATUTORY REFERENCES (ACT / CODE / SANHITA / CONSTITUTION) ===")
statutes = set()
for pnum in list(range(1, 97)) + [107, 108, 109]:
    txt = re.sub(r'\s+', ' ', raw['pages'][str(pnum)])
    for m in re.finditer(r'((?:[A-Z][A-Za-z\'\-]+(?:\s+(?:of|and|for|the|in|to|on|by|[A-Z][A-Za-z\'\-]+)){0,8})\s+(?:Act|Code|Order|Rules|Sanhita|Adhiniyam)(?:,\s*(?:18|19|20)\d\d)?)', txt):
        statutes.add((pnum, m.group(1)))
for pnum, s in sorted(statutes):
    if any(w in s for w in ['Act', 'Code', 'Sanhita', 'Adhiniyam', 'Enforcement Order']):
        print(f"p.{pnum:3d}: {s}")
