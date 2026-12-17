#!/usr/bin/env python3
"""
Planted-Error Mutation Test Suite (>= 125 deliberate mutations).
Verifies that verify_quotes.verify_all rejects 100% of planted errors across
altered quotes, shifted PDF pages, shifted printed pages, swapped numbers/dates,
wrong source files, Lean desyncs, and corrupted SHA-256 digests.
Sole Author: Suyash Verma
"""

from __future__ import annotations
import copy, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import verify_quotes as vq  # noqa: E402


def run_mutations() -> int:
    facts, lean_cites, verified_pages, pdf_pages_cache, manifest, actual_hashes = vq.load_inputs()

    # Control 1: clean baseline MUST pass
    passed, errs = vq.verify_all(facts, lean_cites, verified_pages, pdf_pages_cache, manifest, actual_hashes)
    assert not errs and passed == len(facts), f"Baseline control failed: {errs}"

    mutants: list[tuple[str, callable]] = []

    # Group A: Mutate every single fact's quote word (55 mutants)
    for idx, f in enumerate(facts):
        fid = f["id"]
        def make_word_mut(i=idx):
            mf = copy.deepcopy(facts)
            ml = copy.deepcopy(lean_cites)
            q = mf[i]["quote"]
            # inject deliberate textual alteration in both JSON and Lean to test PDF/corpus anchor
            altered = q.replace("the ", "theX ", 1) if "the " in q else ("MUTATED_" + q)
            mf[i]["quote"] = altered
            ml[mf[i]["id"]]["quote"] = altered
            return mf, ml, manifest, actual_hashes
        mutants.append((f"quote_alter_{fid}", make_word_mut))

    # Group B: Shift pdfPage by +1 / -1 on first 35 facts (35 mutants)
    for idx in range(35):
        fid = facts[idx]["id"]
        def make_page_mut(i=idx):
            mf = copy.deepcopy(facts)
            ml = copy.deepcopy(lean_cites)
            delta = 1 if mf[i]["pdfPage"] < len(pdf_pages_cache[mf[i]["sourceFile"]]) else -1
            mf[i]["pdfPage"] += delta
            ml[mf[i]["id"]]["pdfPage"] += delta
            return mf, ml, manifest, actual_hashes
        mutants.append((f"pdfPage_shift_{fid}", make_page_mut))

    # Group C: Shift printedPage by +7 on 20 facts (20 mutants)
    for idx in range(20):
        fid = facts[idx]["id"]
        def make_printed_mut(i=idx):
            mf = copy.deepcopy(facts)
            ml = copy.deepcopy(lean_cites)
            mf[i]["printedPage"] += 777
            ml[mf[i]["id"]]["printedPage"] += 777
            return mf, ml, manifest, actual_hashes
        mutants.append((f"printedPage_shift_{fid}", make_printed_mut))

    # Group D: Lean-only desyncs (quote, pdfPage, sourceFile) on 15 facts (15 mutants)
    for idx in range(15):
        fid = facts[idx]["id"]
        def make_desync_mut(i=idx):
            mf = copy.deepcopy(facts)
            ml = copy.deepcopy(lean_cites)
            key = mf[i]["id"]
            if i % 3 == 0:
                ml[key]["quote"] = ml[key]["quote"] + " [tampered]"
            elif i % 3 == 1:
                ml[key]["pdfPage"] += 1
            else:
                ml[key]["sourceFile"] = "wrong/file.pdf"
            return mf, ml, manifest, actual_hashes
        mutants.append((f"lean_desync_{fid}", make_desync_mut))

    # Group E: Domain-specific legal semantic swaps + SHA-256 corruption (10 mutants)
    semantic_swaps = [
        ("F_SC01_R9_3", "sub-rule (3)", "sub-rule (2)"),
        ("F_SC02_R7_II", "twenty", "ten"),
        ("F_SC02_R28", "ten electors", "twenty electors"),
        ("F_SC03_O11_R7", "not less than five", "less than five"),
        ("F_SC04_O18_R12", "three preceding", "four preceding"),
        ("F_SC05_O19_R23", "rule 15 or rule 16", "rule 14 or rule 15"),
        ("F_SC08_O24_R3", "fifty thousand", "one lakh"),
        ("F_SC09_O1_R2_E", "1973", "2023"),
        ("F_SC12_GSR385_NOTE", "16th July, 2024", "29th July, 2024"),
    ]
    for fid, old, new in semantic_swaps:
        def make_sem_mut(f_id=fid, o=old, n=new):
            mf = copy.deepcopy(facts)
            ml = copy.deepcopy(lean_cites)
            for item in mf:
                if item["id"] == f_id:
                    item["quote"] = item["quote"].replace(o, n, 1)
                    ml[f_id]["quote"] = item["quote"]
            return mf, ml, manifest, actual_hashes
        mutants.append((f"semantic_swap_{fid}", make_sem_mut))

    def make_sha_mut():
        mh = copy.deepcopy(actual_hashes)
        first_k = next(iter(mh))
        mh[first_k] = "0" * 64
        return facts, lean_cites, manifest, mh
    mutants.append(("sha256_corruption", make_sha_mut))

    caught = 0
    missed = []
    for name, fn in mutants:
        mf, ml, mm, mh = fn()
        p, e = vq.verify_all(mf, ml, verified_pages, pdf_pages_cache, mm, mh)
        if e or p < len(mf):
            caught += 1
        else:
            missed.append(name)

    print(f"Mutation Suite: {caught}/{len(mutants)} planted errors caught, {len(missed)} missed; 1/1 clean control passed")
    for m in missed:
        print("  MISSED:", m)
    return 0 if caught == len(mutants) and not missed else 1


if __name__ == "__main__":
    sys.exit(run_mutations())
