#!/usr/bin/env python3
import json, re
from pathlib import Path

ROOT = Path('/home/advocatus/Documents/Lean/Lean Supreme Court Rules')
raw = json.loads((ROOT / 'corpus' / 'scr_2013_raw_pages.json').read_text(encoding='utf-8'))

ROMAN_RE = r'(?:L|XL|X{0,3})(?:IX|IV|V?I{0,3})'

# Dump clean readable page-marked text for pp. 1-96 and 106-109 (strictly main SCR 2013 scope)
out_lines = []
for pnum in list(range(1, 97)) + [106, 107, 108, 109]:
    txt = raw['pages'][str(pnum)]
    out_lines.append(f"===== PDF PAGE {pnum} =====")
    out_lines.append(txt.strip())
    out_lines.append("")

(ROOT / 'corpus' / 'scr_2013_pages_in_scope.txt').write_text("\n".join(out_lines), encoding='utf-8')

# Index Orders, Rules, Forms, Cross-references, and Statutes
orders = []
cur_order = None
for pnum in range(1, 60):
    txt = raw['pages'][str(pnum)]
    lines = txt.splitlines()
    for idx, line in enumerate(lines):
        s = line.strip()
        m = re.match(r'^[\.\'\"]*\s*ORDER\s+([IVXL]+)\b', s)
        if m:
            title = ""
            if idx + 1 < len(lines):
                title = lines[idx+1].strip()
            cur_order = {'order': m.group(1), 'pdf_page': pnum, 'title': title, 'rules': []}
            orders.append(cur_order)
        # Rule start: e.g., "1.", "I.", "12.", "12.(1)"
        rm = re.match(r'^(\d+|I{1,3})\.\s*(.*)', s)
        if rm and cur_order and len(s) > 3:
            rno = '1' if rm.group(1) == 'I' else rm.group(1)
            if rno.isdigit() and 1 <= int(rno) <= 80:
                cur_order['rules'].append({'rule': int(rno), 'pdf_page': pnum, 'preview': s[:80]})

# Deduplicate / summarize
for o in orders:
    rnums = [r['rule'] for r in o['rules']]
    print(f"Order {o['order']:6s} (p.{o['pdf_page']:2d}) | {o['title'][:45]:45s} | rules={len(rnums)} max={max(rnums) if rnums else 0}")
print("Total Orders detected:", len(orders))
