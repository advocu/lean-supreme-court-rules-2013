#!/usr/bin/env python3
"""Deterministically generate lean/SCR2013/Facts.lean from audit/facts.json."""

import json
from pathlib import Path

ROOT = Path('/home/advocatus/Documents/Lean/Lean Supreme Court Rules')
facts = json.loads((ROOT / 'audit' / 'facts.json').read_text(encoding='utf-8'))

def lean_str(s: str) -> str:
    return '"' + s.replace('\\', '\\\\').replace('"', '\\"').replace('\n', '\\n') + '"'

lines = [
    "/-",
    "  SCR2013.Facts — Auto-generated verbatim Cite records from audit/facts.json.",
    "  Sole Author: Suyash Verma",
    "-/",
    "import SCR2013.Model",
    "",
    "namespace SCR2013.Facts",
    "",
]

for f in facts:
    lines.extend([
        f"def {f['id']} : Cite where",
        f"  id := {lean_str(f['id'])}",
        f"  finding := {lean_str(f['finding'])}",
        f"  sourceFile := {lean_str(f['sourceFile'])}",
        f"  pdfPage := {f['pdfPage']}",
        f"  printedPage := {f['printedPage']}",
        f"  provision := {lean_str(f['provision'])}",
        f"  quote := {lean_str(f['quote'])}",
        "",
    ])

lines.append("def allCites : List Cite := [")
for f in facts:
    lines.append(f"  {f['id']},")
lines.extend(["]", "", "end SCR2013.Facts", ""])

(ROOT / 'lean' / 'SCR2013' / 'Facts.lean').write_text("\n".join(lines), encoding='utf-8')
print(f"Generated Facts.lean with {len(facts)} Cite definitions")
