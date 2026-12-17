# Lean 4 Formal Verification & Textual Review — Supreme Court Rules, 2013

**Author:** Suyash Verma  
**Addressed to:** The Hon'ble Committee for Supreme Court Rules, Supreme Court of India *(Through the Secretary General, Supreme Court of India)*  
**Amended up to:** Gazette of India `G.S.R. 385(E)` dated 14th June, 2025 *(effective 14th July, 2025)*  
**Toolchain:** Lean 4.33.0 (`lake` 5.0.0)

This repository contains the complete, reproducible formal-verification package, automated structural/quote/mutation audits, line-by-line review notes, SHA-256 source manifest, and judicial submission report examining the main **Supreme Court Rules, 2013** across **9 Parts, 57 Orders, 535 operative Rules, 4 Schedules, 30 prescribed Forms, and all 6 amending Gazette notifications (2019–2025)**.

---

## Direct Links

- **Judicial Submission Report (PDF):** [`Supreme-Court-Rules-2013-Analysis.pdf`](Supreme-Court-Rules-2013-Analysis.pdf) *(HTML source: [`report/report.html`](report/report.html))*
- **Lean 4 Formal Verification Suite:**
  - [`lean/SCR2013/Model.lean`](lean/SCR2013/Model.lean) — formal domain model of Orders, Rules, Schedules, Forms, Gazettes & Statutory thresholds
  - [`lean/SCR2013/Facts.lean`](lean/SCR2013/Facts.lean) — auto-generated Lean definitions for all **55** canonical verbatim facts
  - [`lean/SCR2013/Proofs.lean`](lean/SCR2013/Proofs.lean) — **23** public machine-checked theorems (`0` `sorry`, standard axioms only)
  - [`lean/SCR2013Test/Checks.lean`](lean/SCR2013Test/Checks.lean) — test suite checks
- **Automated Audit & Gate Scripts:**
  - [`scripts/check_all.sh`](scripts/check_all.sh) — end-to-end clean isolated rebuild, quote gate, mutation suite, axiom gate & authorship check
  - [`scripts/verify_quotes.py`](scripts/verify_quotes.py) — byte-for-byte verbatim quote & page-number verifier
  - [`scripts/mutation_tests.py`](scripts/mutation_tests.py) — 135-mutant planted-error detector test suite
  - [`scripts/verify_axioms.py`](scripts/verify_axioms.py) — Lean `#print axioms` & forbidden-token verifier
  - [`scripts/build_consolidated.py`](scripts/build_consolidated.py) — structural indexer (`corpus/scr_index.json`)
- **Official Source Manifest & Checksums:**
  - [`sources/SHA256SUMS.txt`](sources/SHA256SUMS.txt) — SHA-256 fingerprints of all 12 official Gazette & Central Act PDFs
  - [`sources/SOURCES_MANIFEST.json`](sources/SOURCES_MANIFEST.json) — exact official URLs, download dates & page counts
- **Detailed Line-by-Line Audit Notes:**
  - [`notes/Language-and-Structural-Review.md`](notes/Language-and-Structural-Review.md)
  - [`notes/Verified-Non-Findings.md`](notes/Verified-Non-Findings.md)
  - [`notes/Working-Consolidated-Diff-Log.md`](notes/Working-Consolidated-Diff-Log.md)

---

## Verification Summary (Reproducible Locally)

| Check | Result |
| --- | --- |
| **Clean Isolated Lean 4 Rebuild** (`lake build SCR2013 SCR2013Test`) | **0** errors, **0** warnings, **0** `sorry`, `9` jobs |
| **Axiom & Forbidden-Token Gate** | **23/23** public theorems verified (`propext`, `Classical.choice`, `Quot.sound` only) |
| **Canonical Verbatim Facts** | **55/55** facts anchored to exact PDF & printed pages (`audit/facts.json`) |
| **Planted-Error Mutation Suite** | **135/135** planted errors caught, `0` missed; **1/1** clean control pass |
| **Order Cross-Reference Audit** | **77/77** `Order <Roman>` citations resolved cleanly across **57** Orders & **535** Rules |

To build the Lean 4 verification suite locally:

```bash
cd lean
lake build SCR2013 SCR2013Test
```

*(Running `bash scripts/check_all.sh` additionally re-verifies all 55 verbatim quotes and 135 mutation tests when the 12 official PDFs matching `sources/SHA256SUMS.txt` are present in `sources/`.)*
