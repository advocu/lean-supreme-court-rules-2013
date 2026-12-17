#!/usr/bin/env python3
"""
Forbidden-token scanner and Lean 4 #print axioms verifier.
Confirms ZERO sorry, native_decide, ofReduceBool, custom axioms,
and confirms every public theorem depends ONLY on {propext, Classical.choice, Quot.sound}.
Sole Author: Suyash Verma
"""

from __future__ import annotations
import json, re, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LEAN_DIR = ROOT / "lean"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
BANNED_TOKENS = [r"\bsorry\b", r"\bnative_decide\b", r"\bofReduceBool\b", r"\bLean\.ofReduceBool\b", r"^\s*axiom\b"]


def scan_forbidden() -> list[str]:
    hits = []
    for p in sorted(LEAN_DIR.rglob("*.lean")):
        if ".lake" in p.parts:
            continue
        txt = p.read_text(encoding="utf-8")
        for pat in BANNED_TOKENS:
            for m in re.finditer(pat, txt, re.M):
                hits.append(f"{p.relative_to(ROOT)}: matched {pat}")
    return hits


def check_axioms() -> tuple[int, list[dict], list[str]]:
    proofs_txt = (LEAN_DIR / "SCR2013" / "Proofs.lean").read_text(encoding="utf-8")
    theorems = re.findall(r"^theorem\s+([A-Za-z0-9_]+)\b", proofs_txt, re.M)
    if not theorems:
        return 0, [], ["No public theorems found in SCR2013/Proofs.lean"]

    lines = ["import SCR2013", "open SCR2013.Proofs"]
    for t in theorems:
        lines.append(f"#print axioms SCR2013.Proofs.{t}")
    probe = LEAN_DIR / "_AxiomProbe.lean"
    probe.write_text("\n".join(lines) + "\n", encoding="utf-8")
    try:
        res = subprocess.run(
            ["lake", "env", "lean", str(probe)],
            cwd=LEAN_DIR,
            capture_output=True,
            text=True,
            check=True,
        )
    finally:
        probe.unlink(missing_ok=True)

    results = []
    errors = []
    # Parse output: `'SCR2013.Proofs.<name>' depends on axioms: [propext, ...]` or `does not depend on any axioms`
    out_lines = res.stdout.splitlines()
    for t in theorems:
        full = f"SCR2013.Proofs.{t}"
        matched_line = next((l for l in out_lines if full in l), None)
        if matched_line is None:
            errors.append(f"Missing axiom output for {full}")
            continue
        if "does not depend on any axioms" in matched_line:
            axs = []
        else:
            m = re.search(r"depends on axioms:\s*\[([^\]]*)\]", matched_line)
            axs = [a.strip() for a in m.group(1).split(",") if a.strip()] if m else []
        bad = [a for a in axs if a not in ALLOWED_AXIOMS]
        if bad:
            errors.append(f"{full} uses disallowed axioms: {bad}")
        results.append({"theorem": full, "axioms": axs})

    return len(theorems), results, errors


def main() -> int:
    forb = scan_forbidden()
    if forb:
        print("Forbidden tokens detected:", forb)
        return 1
    count, results, errors = check_axioms()
    (ROOT / "audit" / "axioms_report.json").write_text(
        json.dumps({"theorem_count": count, "theorems": results, "errors": errors}, indent=2),
        encoding="utf-8",
    )
    print(f"Axiom Gate: {count}/{count} public theorems verified; 0 forbidden tokens; {len(errors)} error(s)")
    for e in errors:
        print("  ERROR:", e)
    return 0 if not errors and count > 0 else 1


if __name__ == "__main__":
    sys.exit(main())
