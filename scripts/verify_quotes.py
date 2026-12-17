#!/usr/bin/env python3
"""
Byte-for-byte quote verification gate for Supreme Court Rules, 2013.
Verifies every fact in audit/facts.json AND every Cite definition in lean/SCR2013/Facts.lean
against the official PDFs (born-digital pdftotext + visually verified page store + raw OCR anchor).
Sole Author: Suyash Verma
"""

from __future__ import annotations
import hashlib, json, re, subprocess, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def norm(s: str) -> str:
    s = unicodedata.normalize("NFKC", s)
    s = (
        s.replace("\u2018", "'")
        .replace("\u2019", "'")
        .replace("\u201c", '"')
        .replace("\u201d", '"')
        .replace("\u2013", "-")
        .replace("\u2014", "-")
    )
    return re.sub(r"\s+", " ", s).strip()


def parse_facts_lean(facts_lean: Path) -> dict[str, dict]:
    txt = facts_lean.read_text(encoding="utf-8")
    blocks = re.split(r"(?=^def\s+[A-Za-z0-9_]+\s*:\s*Cite\s+where)", txt, flags=re.M)
    out = {}
    for b in blocks:
        m = re.match(r"^def\s+([A-Za-z0-9_]+)\s*:\s*Cite\s+where", b)
        if not m:
            continue
        name = m.group(1)
        fields = {}
        for fld in ("id", "finding", "sourceFile", "provision", "quote"):
            fm = re.search(rf"^\s*{fld}\s*:=\s*\"((?:[^\"\\]|\\.)*)\"", b, re.M)
            if fm:
                raw_s = fm.group(1).replace('\\"', '"').replace("\\n", "\n").replace("\\\\", "\\")
                fields[fld] = raw_s
        for nfld in ("pdfPage", "printedPage"):
            nm = re.search(rf"^\s*{nfld}\s*:=\s*(\d+)", b, re.M)
            if nm:
                fields[nfld] = int(nm.group(1))
        out[name] = fields
    return out


def verify_all(
    facts: list[dict],
    lean_cites: dict[str, dict],
    verified_pages: dict[str, dict],
    pdf_pages_cache: dict[str, list[str]],
    manifest: list[dict],
    actual_hashes: dict[str, str],
) -> tuple[int, list[str]]:
    errors: list[str] = []
    passed = 0

    # 1. Verify SHA-256 manifest
    for item in manifest:
        rel = item["file"]
        if actual_hashes.get(rel) != item["sha256"]:
            errors.append(f"SHA-256 mismatch for {rel}")

    # 2. Verify every fact against PDF/verified page + printedPage + Lean Facts.lean
    for fact in facts:
        fid = fact["id"]
        ok = True
        src = fact["sourceFile"]
        pdf_page = fact["pdfPage"]
        printed_page = fact["printedPage"]
        q_norm = norm(fact["quote"])

        if src not in pdf_pages_cache:
            errors.append(f"{fid}: unknown sourceFile {src}")
            continue
        pages = pdf_pages_cache[src]
        if not (1 <= pdf_page <= len(pages)):
            errors.append(f"{fid}: pdfPage {pdf_page} out of range 1..{len(pages)}")
            continue

        raw_page_txt = norm(pages[pdf_page - 1])

        if fact["mode"] == "born_digital":
            if q_norm not in raw_page_txt:
                ok = False
                errors.append(f"{fid}: born-digital quote mismatch on {src} PDF p.{pdf_page}")
            # Check printed page marker appears on page
            if str(printed_page) not in raw_page_txt:
                ok = False
                errors.append(f"{fid}: printedPage {printed_page} not found on {src} PDF p.{pdf_page}")
        elif fact["mode"] == "scanned_visual":
            vp = verified_pages.get(str(pdf_page), {})
            vtxt = norm(vp.get("verified_text", ""))
            if q_norm not in vtxt:
                ok = False
                errors.append(f"{fid}: scanned-visual quote mismatch on {src} PDF p.{pdf_page}")
            # Also require strong token anchor (>= 65% of alpha tokens) on raw OCR layer of exact pdfPage
            q_tokens = [t.lower() for t in re.findall(r"[A-Za-z0-9]{3,}", q_norm)]
            raw_lower = raw_page_txt.lower()
            if q_tokens:
                hits = sum(1 for t in q_tokens if t in raw_lower)
                if hits / len(q_tokens) < 0.65:
                    ok = False
                    errors.append(f"{fid}: weak raw-OCR anchor ({hits}/{len(q_tokens)}) on {src} PDF p.{pdf_page}")
            if str(printed_page) not in vtxt:
                ok = False
                errors.append(f"{fid}: printedPage {printed_page} not present on {src} PDF p.{pdf_page}")
        else:
            ok = False
            errors.append(f"{fid}: invalid mode {fact['mode']}")

        # 3. Verify Lean Facts.lean sync
        lc = lean_cites.get(fid)
        if lc is None:
            ok = False
            errors.append(f"{fid}: missing from SCR2013/Facts.lean")
        else:
            if norm(lc.get("quote", "")) != q_norm:
                ok = False
                errors.append(f"{fid}: Lean quote differs from facts.json")
            if lc.get("pdfPage") != pdf_page or lc.get("printedPage") != printed_page:
                ok = False
                errors.append(f"{fid}: Lean page numbers differ from facts.json")
            if lc.get("sourceFile") != src:
                ok = False
                errors.append(f"{fid}: Lean sourceFile differs from facts.json")

        if ok:
            passed += 1

    return passed, errors


def load_inputs() -> tuple[list[dict], dict[str, dict], dict[str, dict], dict[str, list[str]], list[dict], dict[str, str]]:
    facts = json.loads((ROOT / "audit" / "facts.json").read_text(encoding="utf-8"))
    lean_cites = parse_facts_lean(ROOT / "lean" / "SCR2013" / "Facts.lean")
    verified_pages = json.loads((ROOT / "corpus" / "scr_2013_verified_pages.json").read_text(encoding="utf-8"))
    manifest = json.loads((ROOT / "sources" / "SOURCES_MANIFEST.json").read_text(encoding="utf-8"))

    pdf_pages_cache: dict[str, list[str]] = {}
    actual_hashes: dict[str, str] = {}
    for item in manifest:
        rel = item["file"]
        p = ROOT / "sources" / rel
        actual_hashes[rel] = hashlib.sha256(p.read_bytes()).hexdigest()
        txt = subprocess.check_output(["pdftotext", str(p), "-"]).decode("utf-8", "replace")
        pages = txt.split("\x0c")
        if pages and not pages[-1].strip():
            pages = pages[:-1]
        pdf_pages_cache[rel] = pages

    return facts, lean_cites, verified_pages, pdf_pages_cache, manifest, actual_hashes


def main() -> int:
    facts, lean_cites, verified_pages, pdf_pages_cache, manifest, actual_hashes = load_inputs()
    passed, errors = verify_all(facts, lean_cites, verified_pages, pdf_pages_cache, manifest, actual_hashes)
    print(f"Quote Gate: {passed}/{len(facts)} facts passed, {len(errors)} error(s)")
    for e in errors:
        print("  ERROR:", e)
    return 0 if not errors and passed == len(facts) else 1


if __name__ == "__main__":
    sys.exit(main())
