#!/usr/bin/env python3
"""
Generate judicial-grade HTML and print-ready PDF submission report:
  Supreme-Court-Rules-2013-Analysis.pdf
Sole Author: Suyash Verma
"""

from __future__ import annotations
import json, subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def load_meta() -> tuple[dict, list[dict], dict]:
    idx = json.loads((ROOT / "corpus" / "scr_index.json").read_text(encoding="utf-8"))
    manifest = json.loads((ROOT / "sources" / "SOURCES_MANIFEST.json").read_text(encoding="utf-8"))
    axioms = json.loads((ROOT / "audit" / "axioms_report.json").read_text(encoding="utf-8"))
    return idx, manifest, axioms


def build_html() -> str:
    idx, manifest, axioms = load_meta()
    scr_sha = next(m["sha256"] for m in manifest if m["file"] == "scr/scr_2013_sci_20240116.pdf")
    counts = idx["counts"]
    thm_count = axioms["theorem_count"]

    manifest_rows = []
    labels = {
        "scr/scr_2013_sci_20240116.pdf": "Supreme Court Rules, 2013 (G.S.R. 367(E)/368(E), Circular 19.08.2014 & G.S.R. 670(E); 109 pp., pp. 97–105 excluded)",
        "gazettes/amdt_2024_07_16_gsr457E.pdf": "Gazette of India, G.S.R. 457(E) dt. 16.07.2024 (pub. 29.07.2024; 2 pp.)",
        "gazettes/amdt_2024_11_05_gsr688E.pdf": "Gazette of India, G.S.R. 688(E) dt. 05.11.2024 (pub. 06.11.2024; 2 pp.)",
        "gazettes/amdt_2025_03_07_gsr163E.pdf": "Gazette of India, G.S.R. 163(E) dt. 07.03.2025 (pub. 07.03.2025; 2 pp.)",
        "gazettes/amdt_2025_04_21_gsr240E.pdf": "Gazette of India, G.S.R. 240(E) dt. 21.04.2025 (pub. 21.04.2025; 4 pp.)",
        "gazettes/amdt_2025_06_14_gsr385E.pdf": "Gazette of India, G.S.R. 385(E) dt. 14.06.2025 (pub. 14.06.2025; 2 pp.)",
        "statutes/bns_2023_egazette.pdf": "Bharatiya Nyaya Sanhita, 2023 (Act 45 of 2023; e-Gazette; 102 pp.)",
        "statutes/bnss_2023_egazette.pdf": "Bharatiya Nagarik Suraksha Sanhita, 2023 (Act 46 of 2023; e-Gazette; 249 pp.)",
        "statutes/bsa_2023_egazette.pdf": "Bharatiya Sakshya Adhiniyam, 2023 (Act 47 of 2023; e-Gazette; 47 pp.)",
        "statutes/constitution_india.pdf": "The Constitution of India (Legislative Dept., As on 1 May 2024; 402 pp.)",
        "statutes/consumer_protection_2019_egazette.pdf": "Consumer Protection Act, 2019 (Act 35 of 2019; e-Gazette; 40 pp.)",
        "statutes/income_tax_2025_egazette.pdf": "Income-tax Act, 2025 (Act 30 of 2025; e-Gazette; 572 pp.)",
    }
    for m in manifest:
        fname = Path(m["file"]).name
        manifest_rows.append(
            f'<tr><td>{labels.get(m["file"], fname)}</td>'
            f'<td class="mono">{fname}</td>'
            f'<td class="hash">{m["sha256"]}</td></tr>'
        )
    manifest_html = "\n".join(manifest_rows)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="author" content="Suyash Verma" />
<title>Supreme Court Rules, 2013 — Respectful Textual &amp; Procedural Review</title>
<style>
  @page {{
    size: A4;
    margin: 2.1cm 2.0cm 2.2cm 2.0cm;
    @top-left {{
      content: "Supreme Court Rules, 2013 — Textual & Procedural Review (Amended up to G.S.R. 385(E))";
      font-family: "Liberation Serif", "Nimbus Roman", Georgia, serif;
      font-size: 8.2pt;
      color: #64748b;
      border-bottom: 0.5pt solid #cbd5e1;
      padding-bottom: 4pt;
    }}
    @top-right {{
      content: "17 December 2026";
      font-family: "Liberation Serif", "Nimbus Roman", Georgia, serif;
      font-size: 8.2pt;
      font-style: italic;
      color: #64748b;
      border-bottom: 0.5pt solid #cbd5e1;
      padding-bottom: 4pt;
    }}
    @bottom-left {{
      content: "Prepared by Suyash Verma — For the Hon'ble Rules Committee, Supreme Court of India";
      font-family: "Liberation Serif", "Nimbus Roman", Georgia, serif;
      font-size: 8.0pt;
      color: #64748b;
    }}
    @bottom-right {{
      content: "Page " counter(page) " of " counter(pages);
      font-family: "Liberation Serif", "Nimbus Roman", Georgia, serif;
      font-size: 8.2pt;
      color: #64748b;
    }}
  }}
  @page :first {{
    margin: 2.0cm 2.0cm;
    @top-left {{ content: none; border: none; }}
    @top-right {{ content: none; border: none; }}
    @bottom-left {{ content: none; }}
    @bottom-right {{ content: none; }}
  }}

  * {{ box-sizing: border-box; }}
  body {{
    font-family: "Liberation Serif", "Nimbus Roman", Georgia, serif;
    font-size: 10.3pt;
    line-height: 1.48;
    color: #1e293b;
    margin: 0;
    padding: 0;
  }}

  /* Cover Page */
  .cover {{
    page-break-after: always;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
    min-height: 24.4cm;
    max-height: 25.2cm;
    border: 1.5pt solid #1b365d;
    padding: 1.25cm 1.3cm;
  }}
  .cover-top {{
    text-align: center;
    border-bottom: 1.5pt solid #b59449;
    padding-bottom: 14pt;
  }}
  .cover-kicker {{
    font-size: 9.2pt;
    letter-spacing: 1.2pt;
    text-transform: uppercase;
    color: #475569;
    margin-bottom: 8pt;
  }}
  .cover-court {{
    font-size: 13.8pt;
    font-weight: bold;
    letter-spacing: 0.6pt;
    color: #1b365d;
    text-transform: uppercase;
    margin-bottom: 12pt;
  }}
  .cover-title {{
    font-size: 20pt;
    font-weight: bold;
    line-height: 1.24;
    color: #0f172a;
    margin: 6pt 0;
  }}
  .cover-subtitle {{
    font-size: 11.2pt;
    font-style: italic;
    color: #334155;
    margin-top: 8pt;
  }}
  .cover-mid {{
    margin: 12pt 0;
    text-align: center;
  }}
  .cover-address {{
    font-size: 11pt;
    line-height: 1.55;
    color: #0f172a;
  }}
  .cover-box {{
    display: inline-block;
    text-align: left;
    border: 0.75pt solid #cbd5e1;
    background: #f8fafc;
    padding: 10pt 14pt;
    width: 100%;
    font-size: 9.4pt;
    line-height: 1.42;
    margin-top: 14pt;
  }}
  .cover-box p {{ margin: 4.5pt 0; text-align: left; }}
  .cover-bottom {{
    border-top: 1pt solid #cbd5e1;
    padding-top: 9pt;
    font-size: 9.2pt;
    color: #334155;
    display: flex;
    justify-content: space-between;
    align-items: flex-end;
  }}

  /* Headings & Sections */
  h1 {{
    font-size: 14pt;
    color: #1b365d;
    border-bottom: 1.2pt solid #1b365d;
    padding-bottom: 3pt;
    margin: 14pt 0 8pt 0;
    page-break-after: avoid;
  }}
  h2 {{
    font-size: 11.3pt;
    color: #1b365d;
    margin: 11pt 0 5pt 0;
    page-break-after: avoid;
  }}
  p {{
    margin: 0 0 6.5pt 0;
    text-align: justify;
  }}
  ul, ol {{
    margin: 4pt 0 8pt 0;
    padding-left: 18pt;
  }}
  li {{ margin-bottom: 3.5pt; text-align: justify; }}
  .salutation {{
    font-style: italic;
    font-weight: bold;
    color: #1b365d;
    margin-bottom: 7pt;
  }}
  .page-break {{ page-break-before: always; }}

  /* Tables */
  table {{
    width: 100%;
    border-collapse: collapse;
    margin: 6pt 0 10pt 0;
    font-size: 8.6pt;
    line-height: 1.32;
    table-layout: fixed;
  }}
  th, td {{
    border: 0.6pt solid #cbd5e1;
    padding: 4pt 5.5pt;
    vertical-align: top;
    text-align: left;
    overflow-wrap: break-word;
    word-wrap: break-word;
  }}
  th {{
    background: #eef2f7;
    color: #1b365d;
    font-weight: bold;
  }}
  tr:nth-child(even) td {{ background: #fafbfc; }}
  tr {{ break-inside: avoid; }}

  .highlight-box {{
    border-top: 2pt solid #b59449;
    border-bottom: 1.5pt solid #b59449;
    background: #fffdf7;
    padding: 7pt 9pt 4pt 9pt;
    margin: 6pt 0 10pt 0;
  }}
  .highlight-title {{
    font-size: 10.8pt;
    font-weight: bold;
    color: #1b365d;
    margin: 0 0 4pt 0;
  }}
  .highlight-table {{
    font-size: 8.2pt;
    line-height: 1.28;
    margin: 4pt 0 3pt 0;
  }}
  .highlight-table th {{
    background: #1b365d;
    color: #ffffff;
    border-color: #1b365d;
    padding: 3.8pt 5pt;
  }}
  .highlight-table td {{ padding: 3.5pt 5pt; }}

  /* Badges */
  .badge {{
    display: inline-block;
    font-size: 7.2pt;
    font-weight: bold;
    padding: 1.5pt 4.5pt;
    border-radius: 2.5pt;
    border: 0.6pt solid #94a3b8;
    white-space: nowrap;
  }}
  .t1 {{ background: #dcfce7; color: #14532d; border-color: #86efac; }}
  .t2 {{ background: #dbeafe; color: #1e3a8a; border-color: #93c5fd; }}
  .t3 {{ background: #fef3c7; color: #78350f; border-color: #fcd34d; }}
  .t4 {{ background: #f1f5f9; color: #334155; border-color: #cbd5e1; }}
  .tw {{ background: #f3f4f6; color: #4b5563; border-color: #d1d5db; }}

  /* Finding Cards */
  .finding {{
    border: 0.75pt solid #cbd5e1;
    border-top: 1.8pt solid #1b365d;
    padding: 7pt 9.5pt;
    margin: 6.5pt 0 8pt 0;
    background: #ffffff;
    font-size: 9.5pt;
    line-height: 1.4;
    break-inside: avoid;
  }}
  .finding p {{ margin: 0 0 4pt 0; }}
  .finding-head {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 8pt;
    margin-bottom: 3.5pt;
    border-bottom: 0.5pt solid #e2e8f0;
    padding-bottom: 3pt;
  }}
  .finding-title {{
    font-size: 10.2pt;
    font-weight: bold;
    color: #0f172a;
    margin: 0;
  }}
  .finding-meta {{
    font-size: 8.3pt;
    color: #475569;
    margin-bottom: 4pt;
  }}
  blockquote {{
    margin: 3.5pt 0 4.5pt 0;
    padding: 4pt 7.5pt;
    border-left: 2pt solid #b59449;
    background: #f8fafc;
    font-size: 8.7pt;
    line-height: 1.35;
    font-style: italic;
    color: #1e293b;
  }}
  .field-label {{ font-weight: bold; color: #1b365d; }}
  .draft-box {{
    margin: 3.5pt 0 2pt 0;
    padding: 4pt 7.5pt;
    border-left: 2pt solid #1b365d;
    background: #f8fafc;
    font-size: 8.8pt;
    line-height: 1.35;
  }}
  code, .mono {{
    font-family: "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-size: 7.3pt;
    overflow-wrap: break-word;
    word-break: normal;
    hyphens: none;
  }}
  .hash {{
    font-family: "Liberation Mono", "DejaVu Sans Mono", monospace;
    font-size: 7.1pt;
    word-break: break-all;
  }}
  .note-small {{ font-size: 8.4pt; color: #475569; }}
  a {{ color: #1b365d; text-decoration: underline; }}
</style>
</head>
<body>

<!-- ==================== COVER PAGE ==================== -->
<div class="cover">
  <div class="cover-top">
    <div class="cover-kicker">Humble Submission for Kind Consideration — Supreme Court of India</div>
    <div class="cover-court">Supreme Court of India</div>
    <div class="cover-title">A Respectful Textual &amp; Procedural Review of the Supreme Court Rules, 2013</div>
    <div class="cover-subtitle">Working Consolidated Review Incorporating Official Gazette Amendments up to G.S.R. 385(E) (14th June, 2025; w.e.f. 14th July, 2025)</div>
  </div>

  <div class="cover-mid">
    <div class="cover-address">
      Humbly Submitted for the Kind Perusal and Consideration of<br />
      <strong>THE HON'BLE COMMITTEE FOR SUPREME COURT RULES<br />SUPREME COURT OF INDIA</strong><br />
      <span class="note-small"><em>(Through the Secretary General, Supreme Court of India)</em></span>
    </div>

    <div class="cover-box">
      <p><strong>Primary Official Text Examined:</strong> The official Gazette compilation of the <em>Supreme Court Rules, 2013</em> published on <span class="mono">sci.gov.in</span> (principal Notification G.S.R. 368(E) dt. 27.05.2014, pub. 29.05.2014, w.e.f. 19.08.2014 vide G.S.R. 367(E), PDF pp. 1–96; Circular F.No.122/Judl.2014 dt. 19.08.2014, PDF p. 106; and G.S.R. 670(E) dt. 17.09.2019, pub. 18.09.2019, PDF pp. 107–109; excluding separate allied rules on pp. 97–105; SHA-256: <span class="hash">{scr_sha}</span>).</p>
      <p><strong>Amending Gazettes &amp; Related Official Texts Consulted:</strong> All five subsequent official Gazette of India notifications amending the 2013 Rules—G.S.R. 457(E) (16/29.07.2024), G.S.R. 688(E) (05/06.11.2024), G.S.R. 163(E) (07.03.2025), G.S.R. 240(E) (21.04.2025), and G.S.R. 385(E) (14.06.2025)—together with official copies of the Constitution of India and Central Acts cited in the Rules (BNSS 2023, BNS 2023, BSA 2023, Consumer Protection Act 2019, and Income-tax Act 2025).</p>
      <p><strong>Extent of Examination:</strong> All {counts["parts"]} Parts, all {counts["orders"]} Orders (Orders I to LVII), all {counts["rules"]} operative Rules, all {counts["schedules"]} Schedules, all {counts["forms"]} prescribed Forms (Nos. 1 to 30), all {counts["amending_gsrs"]} amending Gazette notifications (2014–2025), and every internal and statutory cross-reference appearing therein.</p>
      <p><strong>Standard of Candour:</strong> Each observation is candidly labelled to distinguish (i) mathematical or logical consequences proved by Lean 4 from explicitly encoded, quote-checked rules, (ii) deterministic cross-checks across indexed tables, (iii) facts directly visible on official printed pages, and (iv) questions of legal construction resting wholly within the wisdom of the Hon'ble Court.</p>
      <p><strong>Public Verification Repository:</strong> <a href="https://github.com/advocu/lean-supreme-court-rules-2013">https://github.com/advocu/lean-supreme-court-rules-2013</a></p>
    </div>
  </div>

  <div class="cover-bottom">
    <span><strong>Submitted by:</strong><br/>Suyash Verma</span>
    <span style="text-align: right;"><strong>Date of Submission:</strong><br/>17 December 2026</span>
  </div>
</div>

<!-- ==================== SECTION 1: PREFATORY SUBMISSION ==================== -->
<h1>1. Prefatory Submission: Genesis, Inspiration &amp; Purpose</h1>

<p class="salutation">May it please Your Lordships,</p>

<p>With the profoundest respect and humility, the undersigned begs leave to lay before the Hon'ble Committee for Supreme Court Rules an independent, line-by-line textual, statutory, and formal-logic study of the <strong>Supreme Court Rules, 2013</strong>, traced across the principal 2014 Gazette text and every amending Gazette of India notification checked up to <strong>17 December 2026</strong> (most recently G.S.R. 385(E) dated 14th June, 2025, effective 14th July, 2025). Before placing specific observations for Your Lordships' gracious consideration, it is most respectfully submitted how this endeavour was conceived and what instrument of inquiry it employs.</p>

<p><strong>What Lean Is:</strong> In modern computer science and pure mathematics, <em>Lean</em> (specifically Lean 4) is an open-source formal theorem prover and mathematical verification language. Unlike ordinary keyword-search tools that merely scan text, Lean requires rules, numerical thresholds, bench-strength bounds, and pre-deposit formulas to be expressed as exact logical propositions and checked step by step by an independent mathematical proof kernel. Lean does not read PDF documents directly; rather, every rule encoded into Lean is independently anchored to the official printed record by automated byte-for-byte quotation checks and visual inspection of rendered Gazette page images. Formal logic can never—and must never—supplant the constitutional wisdom, equity, and purposive interpretation of the Hon'ble Supreme Court; rather, it serves as an impartial mirror through which drafting oversights, internal contradictions, broken amendment splices, and statutory mismatches may be humbly brought to notice.</p>

<p><strong>Inspiration from Recent International Legal Informatics:</strong> The immediate inspiration for this study arose from a landmark project undertaken by <em>LexFina</em>, a legal-informatics group that translated foundational United States legal instruments—including the Constitution of the United States, the United States Code, and the Code of Federal Regulations (comprising roughly 300,000 sections, 2.6 million subdivisions, and over 1.2 million statutory cross-references)—into Lean formal logic. Subjecting enacted text to mathematical cross-checking surfaced thousands of previously unnoticed mechanical discrepancies, impossible chronological brackets, and overlapping timelines, illustrating how formal verification can assist legislative and rule-making precision.</p>

<p><strong>Purpose of the Present Study for This Hon'ble Court:</strong> Inspired by that demonstration—and animated by earnest devotion to the clarity, symmetry, and excellence of practice before India's apex Court—the undersigned carried out this independent, non-commercial formal-verification and page-by-page study of the <em>Supreme Court Rules, 2013</em>, pairing Lean 4.33.0 formal proofs with direct visual inspection of rendered Gazette page images and official Central Acts. It is offered with no pretension to authority, solely in the sincere hope that it may prove of modest utility to the Hon'ble Committee and the Registry.</p>

<div class="page-break"></div>

<!-- ==================== SECTION 2: EXECUTIVE OVERVIEW ==================== -->
<h1>2. Executive Overview &amp; Master Summary</h1>

<p>At the outset, it is most respectfully submitted that during automated screening across all 57 Orders and 535 operative Rules, every internal cross-reference to an Order (77 in total) was observed to resolve to an existing Order without any citation to a non-existent Order; the 28-day scrutiny period, 60-day Registrar/Chamber Judge re-filing threshold, and 90-day default-listing rule were found to operate across non-overlapping intervals; and several apparent anomalies initially flagged by raw OCR proved, upon visual inspection of the Gazette page images, to be OCR scanning artefacts rather than textual defects. Placing the full findings before Your Lordships, the review identifies <strong>thirteen primary points</strong> for kind consideration (detailed in Sections 4–5), together with a line-by-line catalogue of <strong>grammatical, syntactical, cross-reference, Form, Schedule, and Gazette-apparatus slips</strong> (detailed in Section 6; eight candidate queries where no textual discrepancy was found are logged in Section 7).</p>

<div class="highlight-box">
  <div class="highlight-title">At-a-Glance Highlights: Seven Notable Discrepancies Humbly Placed for Immediate Notice</div>
  <table class="highlight-table">
    <thead>
      <tr>
        <th style="width: 24%;">Provision &amp; Page</th>
        <th style="width: 48%;">What Immediately Stands Out</th>
        <th style="width: 28%;">Simple Correction for Consideration</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td><strong>Order VIII, Rule 9(3)</strong><br/><span class="note-small">PDF/Pr. p. 14 (Ref. SC-01)</span></td>
        <td>On a declaration of deficient Court-fee in a pending matter, Rule 9(3) states that <strong>"the procedure prescribed by sub-rule (3) shall be followed"</strong>—a self-referential circular loop pointing to itself.</td>
        <td>Refer primarily to <em>Third Schedule, Part II, clause 4</em> (and, if desired for the three-month call, <em>Order VIII, rule 8(4)</em>).</td>
      </tr>
      <tr>
        <td><strong>Order XLVI, rr. 7(ii), 28 &amp; 35</strong><br/><span class="note-small">PDF/Pr. pp. 48, 50 (Ref. SC-02)</span></td>
        <td>Rule 7(ii) requires <strong>twenty</strong> or more electors for a Vice-Presidential election petition, whereas Rules 28 and 35 (and s. 14A(1)(b) of the 1952 Act) require <strong>ten</strong> electors.</td>
        <td>Substitute <em>"ten"</em> for <em>"twenty"</em> in Order XLVI, rule 7(ii).</td>
      </tr>
      <tr>
        <td><strong>Order XI, Rule 7</strong><br/><span class="note-small">PDF/Pr. p. 16 (Ref. SC-03)</span></td>
        <td>States that an interlocutory application, <em>notwithstanding</em> a substantial Constitutional question, may be heard by <strong>"not less than five Judges"</strong>—inverting the intended exception (cf. Order XXXVIII r. 1(2): <em>"less than five Judges"</em>).</td>
        <td>Consider whether <em>"not"</em> was unintended and should read <em>"less than five Judges"</em>.</td>
      </tr>
      <tr>
        <td><strong>Order XXIV, r. 3(iii)</strong><br/><span class="note-small">PDF/Pr. pp. 35–36, 64 (Ref. SC-08)</span></td>
        <td>Cites repealed <strong>Consumer Protection Act, 1986</strong> (s. 21/23) and caps pre-deposit at <strong>Rs. 50,000 or 50%, whichever is less</strong>, conflicting with s. 67 of the <strong>2019 Act</strong> (mandatory <strong>50%</strong> with no Rs. 50,000 cap).</td>
        <td>Update Order XXIV and Third Schedule Part II Entry 8 to <em>Consumer Protection Act, 2019 (ss. 58(1)(a)(i)–(ii) &amp; 67)</em> and align pre-deposit.</td>
      </tr>
      <tr>
        <td><strong>G.S.R. 670(E) (2019)</strong><br/><span class="note-small">PDF pp. 108–109 (Refs. SC-06, SC-07)</span></td>
        <td>Four targets fail exact match (<em>"The record,"</em>; <em>"authenticaton"</em>; non-existent <em>"State or Local Statutes, Ordinances"</em> in O. XXI r. 3; non-existent <em>"Explanatory Note 1"</em>), while O. XX r. 5(3) prints <em>"life imprisonment <strong>of</strong> death penalty"</em> and O. XXXVIII r. 7 produces a self-contradictory spare-set splice.</td>
        <td>Consolidate clean corrective text for Order XIII r. 3, Order XIX, Order XX r. 5(3), Order XXI r. 3, Order XXXVIII r. 7 &amp; Third Schedule.</td>
      </tr>
      <tr>
        <td><strong>Order XVIII r. 12 &amp; Order XIX r. 23</strong><br/><span class="note-small">PDF/Pr. pp. 22, 25 (Refs. SC-04, SC-05)</span></td>
        <td>Off-by-one rule ranges: Order XVIII r. 12's <em>"three preceding rules"</em> catches Legal Aid Rule 11 and misses Court-fee Rule 8; Order XIX r. 23 cites <em>"rule 15 or rule 16"</em> (cost deposit) instead of objection <em>"rule 14 or rule 15"</em>.</td>
        <td>Specify <em>"rules 8, 9 and 10"</em> in O. XVIII r. 12 and <em>"rule 14 or rule 15"</em> in O. XIX r. 23.</td>
      </tr>
      <tr>
        <td><strong>Repealed Central Acts &amp; 2025 Gazettes</strong><br/><span class="note-small">pp. 2–56, 107; 2025 Gaz. (SC-09, 10, 12)</span></td>
        <td>Operative rules still cite repealed <strong>CrPC 1973</strong>, <strong>Evidence Act 1872</strong>, and <strong>Income-tax Act 1961</strong> (repealed w.e.f. 01.04.2026); all three 2025 notifications share the identical short title <em>"Supreme Court (Amendment) Rules, 2025"</em>, and G.S.R. 385(E) omits G.S.R. 240(E) from its footnote.</td>
        <td>Issue statutory-adaptation corrigendum (BNSS/BSA/IT Act 2025) and clarify 2025 notification titles/footnotes.</td>
      </tr>
    </tbody>
  </table>
</div>

<div class="page-break"></div>
<h2>Complete Register of Thirteen Observations (Classified by Basis)</h2>

<table>
  <thead>
    <tr>
      <th style="width: 6.5%;">Ref.</th>
      <th style="width: 21.5%;">Rule / Notification</th>
      <th style="width: 11.5%;">Pages (PDF / Print)</th>
      <th style="width: 37.5%;">Point Placed Before the Hon'ble Committee</th>
      <th style="width: 23%;">Basis of Observation</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>SC-01</strong></td>
      <td>Order VIII, Rule 9(3)</td>
      <td>p. 14 / 14</td>
      <td>Pending-matter Court-fee deficiency clause prescribes <em>"the procedure prescribed by sub-rule (3)"</em>—a reflexive loop to itself.</td>
      <td><span class="badge t2">Computer Cross-Check (T2)</span></td>
    </tr>
    <tr>
      <td><strong>SC-02</strong></td>
      <td>Order XLVI, rr. 7(ii), 28 &amp; 35</td>
      <td>pp. 48, 50</td>
      <td>Vice-Presidential election petition requires <strong>20</strong> electors under r. 7(ii) vs. <strong>10</strong> electors under rr. 28, 35 and s. 14A(1)(b) of the 1952 Act.</td>
      <td><span class="badge t1">Formal Logic Check (T1)</span></td>
    </tr>
    <tr>
      <td><strong>SC-03</strong></td>
      <td>Order XI, Rule 7 vs. Order XXXVIII, r. 1(2)</td>
      <td>pp. 16, 40</td>
      <td><em>"notwithstanding"</em> Art. 145(3) substantial Constitutional question, allows <strong>"not less than five Judges"</strong>—making the exception logically vacuous.</td>
      <td><span class="badge t1">Formal Logic Check (T1)</span><br/><span class="note-small">(Intent: T4)</span></td>
    </tr>
    <tr>
      <td><strong>SC-04</strong></td>
      <td>Order XVIII, Rules 8–12</td>
      <td>pp. 21–22</td>
      <td>Rule 12's <em>"three preceding rules"</em> resolves to &#123;9, 10, 11&#125;, dragging in Legal Aid Rule 11 and omitting Court-fee recovery Rule 8.</td>
      <td><span class="badge t2">Computer Cross-Check (T2)</span></td>
    </tr>
    <tr>
      <td><strong>SC-05</strong></td>
      <td>Order XIX, Rule 23</td>
      <td>pp. 24–25</td>
      <td>Costs of objected documents cite <em>"rule 15 or rule 16"</em> (r. 16 is cost deposit); party objection rules are <strong>14 and 15</strong>.</td>
      <td><span class="badge t2">Computer Cross-Check (T2)</span></td>
    </tr>
    <tr>
      <td><strong>SC-06</strong></td>
      <td>G.S.R. 670(E), Items 5(b), 5(d), 7(a), 11</td>
      <td>pp. 108–109<br/>(24, 26, 30, 65)</td>
      <td>Four 2019 amendment targets fail exact text match against the 2014 Rules (comma mismatch, <em>authenticaton</em>, non-existent phrase, <em>Explanatory Note 1</em>).</td>
      <td><span class="badge t2">Computer Cross-Check (T2)</span></td>
    </tr>
    <tr>
      <td><strong>SC-07</strong></td>
      <td>G.S.R. 670(E), Items 4, 6, 8, 9, 10</td>
      <td>pp. 108–109<br/>(17, 28, 35, 41)</td>
      <td>Broken splices: <em>"life imprisonment of death penalty"</em>; <em>"after ... shall be substituted"</em>; contradictory spare-set splice in O. XXXVIII r. 7; omitted <em>(a)</em>; <em>,"</em> punctuation.</td>
      <td><span class="badge t3">Apparent in Text (T3)</span><br/><span class="note-small">(Effect: T4)</span></td>
    </tr>
    <tr>
      <td><strong>SC-08</strong></td>
      <td>Order XXIV &amp; Third Sch. Part II Entry 8</td>
      <td>pp. 35–36, 64</td>
      <td>Cites repealed Consumer Protection Act, 1986; Rule 3(iii) Rs. 50,000 cap falls strictly below s. 67 CPA 2019 mandatory 50% deposit for awards &ge; Rs. 1,00,002 (&gt; Rs. 1,00,000 exact 50%).</td>
      <td><span class="badge t1">Formal Logic Check (T1)</span><br/><span class="note-small">(Statute: T3)</span></td>
    </tr>
    <tr>
      <td><strong>SC-09</strong></td>
      <td>Orders I, IV, VI, XX, XXXIX, LIV</td>
      <td>pp. 2–56, 107</td>
      <td>Seven provisions still cite repealed <strong>CrPC, 1973</strong> and <strong>Indian Evidence Act, 1872</strong> (replaced by BNSS &amp; BSA 2023 w.e.f. 01.07.2024) plus obsolete 1984 TADA.</td>
      <td><span class="badge t3">Apparent in Text (T3)</span></td>
    </tr>
    <tr>
      <td><strong>SC-10</strong></td>
      <td>Order XLV &amp; Third Sch. Part IV (G.S.R. 240(E))</td>
      <td>pp. 47–48;<br/>2025 Gaz.</td>
      <td>Order XLV cites <strong>Income-tax Act, 1961</strong> (repealed w.e.f. 01.04.2026); April 2025 Part IV substitution still retains repealed MRTP, Gold Control, Hotel Receipts, Forward Contracts &amp; IT Act 1961.</td>
      <td><span class="badge t3">Apparent in Text (T3)</span></td>
    </tr>
    <tr>
      <td><strong>SC-11</strong></td>
      <td>Fourth Schedule Forms 10, 11, 25–30 &amp; 2014 Circular</td>
      <td>pp. 76–96, 106</td>
      <td>Form 29 hardcoded <em>201</em> decade prefix; Form 28 civil-only caption despite Criminal SLP use; Forms 25–27, 30 lack Rule headers; 19.08.2014 Circular overrides O. XV &amp; Form 30 Note without G.S.R. amendment.</td>
      <td><span class="badge t2">Computer Cross-Check (T2)</span><br/><span class="note-small">(Circular: T3)</span></td>
    </tr>
    <tr>
      <td><strong>SC-12</strong></td>
      <td>2019–2025 Amending Gazettes &amp; sci.gov.in</td>
      <td>2019–2025 Gazettes</td>
      <td>Three 2025 G.S.R.s share identical short title; G.S.R. 385(E) omits G.S.R. 240(E) from footnote; G.S.R. 163(E) absent on <em>sci.gov.in</em>; G.S.R. 688(E) <em>"on the Official Gazette"</em> &amp; holiday asymmetry; 1-day digital-signature lag.</td>
      <td><span class="badge t2">Computer Cross-Check (T2)</span><br/><span class="note-small">(Text/Date: T3/T4)</span></td>
    </tr>
    <tr>
      <td><strong>SC-13</strong></td>
      <td>Orders XXXIV, XLVIII, LII &amp; Third Schedule</td>
      <td>pp. 39, 51, 55, 64, 67</td>
      <td>Headline misprints: <em>"handscript"</em> (transcript); <em>"Rupa Ashok Hurrah"</em> (Hurra); <em>"orders"</em>; <em>"Peoples Act"</em>; 2014 <em>"Reinforcement of Security Interest"</em> (fixed in 2025); 2025 <em>"ent ertainment"</em>.</td>
      <td><span class="badge t3">Apparent in Text (T3)</span></td>
    </tr>
  </tbody>
</table>

<!-- ==================== SECTION 3: VERIFICATION GUIDE ==================== -->
<h1>3. Plain Guide to How Each Point Was Verified</h1>

<p>To maintain absolute transparency and candour, every point in this submission carries one of four plain-English verification labels:</p>

<table>
  <thead>
    <tr>
      <th style="width: 24%;">Verification Label</th>
      <th style="width: 76%;">What It Means</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><span class="badge t1">Formal Logic Check (T1)</span></td>
      <td>Arithmetic inequality or logical vacuity proved unconditionally by the Lean 4.33.0 kernel from explicitly encoded bounds and definitions (with source fidelity verified independently by the Python Quote Gate and page inspection).</td>
    </tr>
    <tr>
      <td><span class="badge t2">Computer Cross-Check (T2)</span></td>
      <td>Mechanically verified across the complete indexed tables of all 57 Orders, 535 Rules, 4 Schedules, 30 Forms, and 6 amending Gazettes (including finite table and structural checks encoded in Lean 4 and Python).</td>
    </tr>
    <tr>
      <td><span class="badge t3">Apparent in Text (T3)</span></td>
      <td>Directly visible on the rendered official PDF page images, Gazette notifications, or Central Acts consulted.</td>
    </tr>
    <tr>
      <td><span class="badge t4">Matter of Construction (T4)</span></td>
      <td>Printed words and dates are exact, but legal effect or drafting remedy rests entirely within the wisdom and interpretation of the Hon'ble Court / Rules Committee.</td>
    </tr>
    <tr>
      <td><span class="badge tw">Checked — No Discrepancy</span></td>
      <td>Candidate query investigated against official PDFs/images where no textual discrepancy was found (logged for completeness in Section 7).</td>
    </tr>
  </tbody>
</table>

<!-- ==================== SECTION 4: PART A ==================== -->
<h1>4. Points for Kind Consideration: Part A — Commencement, Procedure, Jurisdiction, Forms &amp; Statutory Citations</h1>

<div class="finding">
  <div class="finding-head">
    <div class="finding-title">SC-01: Self-Referential Procedural Loop in Order VIII, Rule 9(3)</div>
    <span class="badge t2">Computer Cross-Check (T2)</span>
  </div>
  <div class="finding-meta">Provision: <strong>Order VIII, Rule 9(3)</strong> | Source: <em>Supreme Court Rules, 2013</em> (G.S.R. 368(E)), PDF/Printed p. 14</div>
  <blockquote>"9. (3) When a declaration has been recorded under sub-rule (2) and if that relates to a matter pending before the Court the procedure prescribed by sub-rule (3) shall be followed; if it relates to the proceedings which have already been disposed of, the Registrar shall, if the deficiency is not made good within three months of the declaration made, forward a requisition for the recovery of the same to the Central Government..."</blockquote>
  <p><span class="field-label">Submission:</span> It is most respectfully submitted that Rule 9 contains only three sub-rules—(1) superintendence, (2) recording a declaration of Court-fee deficiency, and (3) itself. Directing that <em>"the procedure prescribed by sub-rule (3) shall be followed"</em> creates a circular reference defining no pending-matter procedure. On the printed text, <strong>Third Schedule, Part II, clause 4</strong> (p. 65) prescribes the pending-matter Office Report before the Court (<em>"Registrar/Taxing Officer shall take suitable steps for recovery of unpaid Court Fee by placing Office Report before the Court if matter is still pending in the Court"</em>), while <strong>Order VIII, rule 8(4)</strong> (p. 14) governs only pre-acting Court-fee questions and calls upon the party within three months. Structural table verification confirms this reflexive citation in Rule 9(3).</p>
  <p><span class="field-label">Scope of observation:</span> Strictly confined to the reflexive sub-rule citation printed on page 14, without any presumption regarding the Registry's practical recourse to Third Schedule Part II clause 4 or Rule 8(4).</p>
  <div class="draft-box"><span class="field-label">Humble suggestion:</span> For Your Lordships' kind consideration, substitute <em>"the procedure prescribed by clause 4 of Part II of the Third Schedule"</em> (alongside <em>sub-rule (4) of rule 8</em> only if the three-month call prior to an Office Report is also intended) for <em>"the procedure prescribed by sub-rule (3)"</em>.</div>
</div>

<div class="finding">
  <div class="finding-head">
    <div class="finding-title">SC-02: Contradictory Vice-Presidential Elector Threshold (20 vs. 10) in Order XLVI</div>
    <span class="badge t1">Formal Logic Check (T1)</span>
  </div>
  <div class="finding-meta">Provisions: <strong>Order XLVI, Rule 7(ii) vs. Rules 28 &amp; 35</strong> | Source: PDF/Printed pp. 48, 50</div>
  <blockquote><strong>Rule 7 (p. 48):</strong> "(i) in the case of Presidential election, by twenty or more electors joined together as petitioners; (ii) in the case of Vice-Presidential election, by <u>twenty</u> or more electors joined together as petitioners."<br/>
  <strong>Rule 28 (p. 50):</strong> "...in the case of Presidential election, another twenty electors, and in the case of Vice-Presidential election another <u>ten</u> electors..." (repeated in <strong>Rule 35</strong>, p. 50).</blockquote>
  <p><span class="field-label">Submission:</span> Rule 7(ii) prescribes <strong>20</strong> electors to present a Vice-Presidential election petition, whereas Rules 28 and 35 (and Section 14A(1)(b) of the parent Presidential and Vice-Presidential Elections Act, 1952) prescribe <strong>10</strong> electors. Formal verification confirms that any group of 10 to 19 electors satisfies Rules 28, 35, and the 1952 Act yet fails Rule 7(ii).</p>
  <div class="draft-box"><span class="field-label">Humble suggestion:</span> Amend Order XLVI, rule 7(ii) to read <em>"by ten or more electors joined together as petitioners"</em>.</div>
</div>

<div class="finding">
  <div class="finding-head">
    <div class="finding-title">SC-03: Inverted Bench-Strength in Order XI, Rule 7 ("not less than five Judges")</div>
    <span class="badge t1">Formal Logic Check (T1)</span>
  </div>
  <div class="finding-meta">Provisions: <strong>Order XI, Rule 7 vs. Order XXXVIII, Rule 1(2) &amp; Art. 145(3)</strong> | Source: PDF/Printed pp. 16, 40; Constitution p. 66</div>
  <blockquote><strong>Order XI, r. 7 (p. 16):</strong> "Any interlocutory or miscellaneous application, notwithstanding that it is made in an appeal or other proceeding in which a substantial question of law as to the interpretation of the Constitution is raised, may be heard and decided by a Bench of <u>not less than five Judges</u>."<br/>
  <strong>Compare Order XXXVIII, r. 1(2) (p. 40):</strong> "...may be heard and decided by a Division Court of <u>less than five Judges</u> ... notwithstanding that in the petition a substantial question of law as to the interpretation of the Constitution is raised."</blockquote>
  <p><span class="field-label">Submission:</span> Under Article 145(3) of the Constitution, deciding a substantial constitutional question already requires a minimum of five Judges. Inserting a <em>"notwithstanding"</em> clause in Order XI, Rule 7 and then concluding with <em>"not less than five Judges"</em> reverses the intended procedural relaxation (formally proved logically vacuous in Lean 4).</p>
  <p><span class="field-label">Scope of observation:</span> T1 proves logical vacuity on the face of the clause; however, because Article 145(3) refers specifically to <em>"deciding any case"</em> involving a substantial constitutional question and does not expressly settle interlocutory applications, whether the word <em>"not"</em> was retained inadvertently (intending <em>"less than five Judges"</em>, as in Order XXXVIII r. 1(2)) is respectfully placed as an option for the Hon'ble Committee's construction (T4).</p>
  <div class="draft-box"><span class="field-label">Humble option for consideration:</span> If less-than-five-Judge disposal of interlocutory applications in constitutional matters was intended (mirroring Order XXXVIII, rule 1(2)), omit the word <em>"not"</em> so Order XI, Rule 7 reads <em>"a Bench of less than five Judges"</em>; or clarify the rule if a five-Judge Bench was deliberately intended.</div>
</div>

<div class="finding">
  <div class="finding-head">
    <div class="finding-title">SC-04: Off-by-One "three preceding rules" in Order XVIII, Rule 12</div>
    <span class="badge t2">Computer Cross-Check (T2)</span>
  </div>
  <div class="finding-meta">Provisions: <strong>Order XVIII, Rules 8–12</strong> | Source: PDF/Printed pp. 21–22</div>
  <blockquote><strong>Rule 12 (p. 22):</strong> "All matters arising between the Central Government and any party to the appeal under <u>the three preceding rules</u> shall be deemed to be questions arising between the parties to the appeal."</blockquote>
  <p><span class="field-label">Submission:</span> The three rules immediately preceding Rule 12 are Rules 9, 10, and <strong>11</strong>. While Rules 8, 9, and 10 govern Central Government recovery of indigent appellants' Court-fees, <strong>Rule 11</strong> governs engagement of Supreme Court Legal Services Committee / State-cost advocates (where costs lie against the State/UT, not the Central Government). Inserting Rule 11 before Rule 12 shifted <em>"the three preceding rules"</em> off by one, dropping Rule 8 and catching Rule 11 (formally verified across the Order XVIII rule table).</p>
  <div class="draft-box"><span class="field-label">Humble suggestion:</span> Replace <em>"the three preceding rules"</em> with <em>"rules 8, 9 and 10"</em>.</div>
</div>

<div class="finding">
  <div class="finding-head">
    <div class="finding-title">SC-05: Off-by-One Document-Objection Citation in Order XIX, Rule 23</div>
    <span class="badge t2">Computer Cross-Check (T2)</span>
  </div>
  <div class="finding-meta">Provisions: <strong>Order XIX, Rule 23 vs. Rules 14, 15, 16</strong> | Source: PDF/Printed pp. 24–25</div>
  <blockquote><strong>Rule 23 (p. 25):</strong> "...the costs of, and incidental to, the printing of any document objected to by one party in accordance with <u>rule 15 or rule 16</u>, shall, if such document is found, on taxation of costs, to be unnecessary or irrelevant, be disallowed to, or borne by the party insisting on including the same in the record."</blockquote>
  <p><span class="field-label">Submission:</span> In Order XIX, <strong>Rule 14</strong> governs a respondent's objection to document inclusion and <strong>Rule 15</strong> governs an appellant's objection; <strong>Rule 16</strong> governs the Registrar's estimate of printing costs and 30-day deposit. Rule 23 cites <em>"rule 15 or rule 16"</em> off by one (formally verified across Order XIX Rules 14–16 and 23).</p>
  <div class="draft-box"><span class="field-label">Humble suggestion:</span> Amend <em>"rule 15 or rule 16"</em> in Order XIX, Rule 23 to <em>"rule 14 or rule 15"</em>.</div>
</div>

<div class="finding">
  <div class="finding-head">
    <div class="finding-title">SC-08: Repealed Consumer Protection Act, 1986 &amp; Pre-Deposit Cap Conflict in Order XXIV</div>
    <span class="badge t1">Formal Logic Check (T1)</span>
  </div>
  <div class="finding-meta">Provisions: <strong>Order XXIV, Heading, rr. 1, 3(iii), 8 &amp; Third Sch. Part II Entry 8</strong> | Source: PDF pp. 35–36, 64; Act 35 of 2019 pp. 28, 39</div>
  <blockquote><strong>Order XXIV, r. 3(iii) (p. 35):</strong> "...a Bank draft for <u>rupees fifty thousand or fifty percent of the amount whichever is less</u>, required to be paid by the person intending to appeal..."<br/>
  <strong>Consumer Protection Act, 2019, s. 67 (2nd Proviso):</strong> "...no appeal by a person who is required to pay any amount in terms of an order of the National Commission shall be entertained by the Supreme Court <u>unless that person has deposited fifty per cent. of that amount</u>..."</blockquote>
  <p><span class="field-label">Submission:</span> The Consumer Protection Act, 1986 stood repealed by Section 107(1) of the <strong>Consumer Protection Act, 2019 (35 of 2019)</strong> (w.e.f. 20.07.2020), replacing s. 21(a)(i) and s. 23 with <strong>ss. 58(1)(a)(i)–(ii) and 67</strong>. Crucially, s. 67 mandates a <strong>50% pre-deposit without any Rs. 50,000 upper cap</strong>. Lean 4 arithmetic verification proves that for every award of <strong>Rs. 1,00,002 or more</strong> (and by 50 paise at Rs. 1,00,001 under exact 50% division, whereas integer half of Rs. 1,00,001 rounds to Rs. 50,000), the Rule's Rs. 50,000 ceiling falls strictly below Parliament's statutory mandate (under Art. 145(1), Rules are <em>"Subject to the provisions of any law made by Parliament"</em>).</p>
  <div class="draft-box"><span class="field-label">Humble suggestion:</span> Update Order XXIV and Third Schedule Part II Entry 8 to cite the <em>Consumer Protection Act, 2019 (35 of 2019)</em> (ss. 58(1)(a)(i)–(ii) &amp; 67) and align Rule 3(iii) with the statutory 50% pre-deposit.</div>
</div>

<div class="finding">
  <div class="finding-head">
    <div class="finding-title">SC-09: Operative Citations to Repealed CrPC, 1973 and Indian Evidence Act, 1872</div>
    <span class="badge t3">Apparent in Text (T3)</span>
  </div>
  <div class="finding-meta">Provisions: <strong>Orders I r. 2(1)(e), IV r. 6(2), VI rr. 1 &amp; 6(3), XX r. 5(2), XXXIX, LIV r. 4</strong> | Source: PDF pp. 2, 6, 11, 28, 42, 56, 107; BNSS s. 531; BSA s. 170</div>
  <blockquote><strong>Order I, r. 2(1)(e) (p. 2):</strong> "'Code' means the Code of Civil Procedure, 1908 (5 of 1908) or the <u>Code of Criminal Procedure, 1973 (2 of 1974)</u>, as the case may be;"<br/>
  <strong>Order LIV, r. 4 (p. 56):</strong> "...all the powers of a Court under <u>Chapter X of the Indian Evidence Act, 1872 (1 of 1872)</u>..."</blockquote>
  <p><span class="field-label">Submission:</span> Seven operative provisions continue to cite CrPC 1973 (ss. 341(1), 360, 406, 437, 438, 439) and the Indian Evidence Act, 1872 (Ch. X), both repealed w.e.f. 01.07.2024 by <strong>BNSS, 2023 (46 of 2023, s. 531)</strong> and <strong>BSA, 2023 (47 of 2023, s. 170)</strong> (counterparts: ss. 380(1), 401, 446, 480, 482, 483 BNSS; Ch. X ss. 140–168 BSA). Order XXXIX also retains the expired <em>Terrorist Affected Areas (Special Courts) Act, 1984</em>.</p>
  <div class="draft-box"><span class="field-label">Humble suggestion:</span> Add dual references (<em>"or the corresponding provisions of the Bharatiya Nagarik Suraksha Sanhita, 2023 / Bharatiya Sakshya Adhiniyam, 2023, as applicable"</em>) to preserve both legacy pre-July 2024 matters and post-July 2024 filings.</div>
</div>

<div class="finding">
  <div class="finding-head">
    <div class="finding-title">SC-10: Repealed Income-tax Act, 1961 (Order XLV) &amp; Obsolete Acts in April 2025 Part IV</div>
    <span class="badge t3">Apparent in Text (T3)</span>
  </div>
  <div class="finding-meta">Provisions: <strong>Order XLV (pp. 47–48) &amp; G.S.R. 240(E) Third Sch. Part IV (21.04.2025)</strong> | Source: Income-tax Act, 2025, s. 536(1) (PDF p. 491)</div>
  <blockquote><strong>Order XLV, r. 1 (p. 47):</strong> "A reference under section 257 of the <u>Income Tax Act, 1961</u>, shall be forwarded to the Registrar of the Supreme Court."<br/>
  <strong>G.S.R. 240(E) (21.04.2025), Code 1201:</strong> "COMPETITION LAWS/<u>MRTP</u>" | <strong>Code 2407:</strong> "...<u>ent ertainment tax</u>... <u>Gold Control Act, Hotel Receipts Tax Act</u>..." | <strong>Code 4201:</strong> "...<u>Forward Contracts (Regulation) Act, 1952</u>..."</blockquote>
  <p><span class="field-label">Submission:</span> Section 536(1) of the <strong>Income-tax Act, 2025 (30 of 2025)</strong> repeals the Income-tax Act, 1961 w.e.f. 01.04.2026 (while s. 256/257 references under Order XLV were already largely superseded by s. 260A/261 direct appeals). Moreover, even the newly substituted Part IV of Third Schedule in <strong>G.S.R. 240(E)</strong> (21.04.2025) retains the MRTP Act, 1969 (repealed by the Competition Act, 2002 w.e.f. 01.09.2009), Forward Contracts (Regulation) Act, 1952 (repealed w.e.f. 28.09.2015), Gold Control Act (repealed 1990), and Hotel Receipts Tax Act, alongside <code>ent ertainment tax</code>.</p>
  <div class="draft-box"><span class="field-label">Humble suggestion:</span> Update Order XLV and Part IV Codes 1601/1604 for the Income-tax Act, 2025 (saving pending 1961 Act proceedings) and clean up obsolete statutory entries in Part IV.</div>
</div>

<div class="finding">
  <div class="finding-head">
    <div class="finding-title">SC-11: Fourth Schedule Forms &amp; Unamended 19.08.2014 Circular Apparatus</div>
    <span class="badge t2">Computer Cross-Check (T2)</span>
  </div>
  <div class="finding-meta">Provisions: <strong>Forms 10, 11, 25–30 &amp; Circular dt. 19.08.2014</strong> | Source: PDF pp. 76–96, 106</div>
  <blockquote><strong>Form No. 29 (p. 95):</strong> "Copy Application No.________ of _____ <u>201</u>"<br/>
  <strong>Circular dt. 19.08.2014 (p. 106):</strong> "1. The provisions of Order XV ... as regards size of the paper ... shall continue to be governed as per the Supreme Court Rules, 1966, until further orders. 2. The Note appended to Form 30 ... shall be read as under until further orders..."</blockquote>
  <p><span class="field-label">Submission:</span> (1) <strong>Form 29</strong> carries a hardcoded <code>201</code> decade prefix obsolete since 2020; (2) <strong>Form 28</strong> hardcodes <code>CIVIL APPELLATE JURISDICTION</code> / <code>S.L.P. (Civil) No.</code> despite Order XXII r. 2(1) applying Form 28 to Criminal SLPs; (3) <strong>Forms 25, 26, 27, 30</strong> omit <code>(S.C.R., Order ...)</code> headers, and Form 26 restricts <code>made in Civil Misc. Petition No.</code>; (4) <strong>Form 10</strong> omits Order XVIII r. 11(2) and uses <code>Shri</code> only; and (5) the 19.08.2014 Circular continues to override Order XV (A4 paper) and Form 30's Note without any Article 145 G.S.R. amendment.</p>
  <div class="draft-box"><span class="field-label">Humble suggestion:</span> Update Form 29 to <em>"20__"</em>, add Civil/Criminal option to Form 28, supply prescribing headers on Forms 25–27 &amp; 30, and formally incorporate the 19.08.2014 Circular's Form 30 Note via G.S.R. amendment.</div>
</div>

<!-- ==================== SECTION 5: PART B ==================== -->
<h1>5. Points for Kind Consideration: Part B — Amending Gazette Splices, Printing, Schedules &amp; Footnote Apparatus</h1>

<div class="finding">
  <div class="finding-head">
    <div class="finding-title">SC-06: Four Unexecutable / Mismatched Search Targets in G.S.R. 670(E) (2019)</div>
    <span class="badge t2">Computer Cross-Check (T2)</span>
  </div>
  <div class="finding-meta">Provisions: <strong>G.S.R. 670(E), Items 5(b), 5(d), 7(a) &amp; 11</strong> | Source: PDF pp. 108–109 vs. pp. 24, 26, 30, 65</div>
  <blockquote><strong>Item 7(a) (p. 108):</strong> "in rule 3, in sub-rule (1), in clause (d), in sub-clause (iii), for the words '<u>the relevant provisions of the State or Local Statutes, Ordinances</u>', the words 'relevant provisions of the State Acts, and Ordinances' shall be substituted;"<br/>
  <strong>Actual Order XXI, r. 3(1)(d)(iii) (p. 30):</strong> "The English version of <u>the relevant provisions of the Constitution, statutes, ordinances, rules, regulations, bye laws, orders, etc.</u> ... shall be filed as Appendix..."</blockquote>
  <p><span class="field-label">Submission:</span> Exact comparison of G.S.R. 670(E) against the 2014 principal text reveals four non-matching targets: (1) <strong>Item 7(a)</strong> seeks <em>"State or Local Statutes, Ordinances"</em> which does not exist in Order XXI r. 3(1)(d)(iii); (2) <strong>Item 5(b)</strong> seeks <code>"The record,"</code> (with comma) whereas Order XIX r. 11(1) prints <code>"The record shall be printed"</code> (no comma); (3) <strong>Item 5(d)</strong> misspells <code>"authenticaton of the record,"</code> (<em>authentication</em> on p. 26); and (4) <strong>Item 11</strong> omits <code>"Explanatory Note 1"</code> in Third Schedule Part II, where p. 65 prints <code>"For the purpose of this Schedule - 1."</code>.</p>
  <div class="draft-box"><span class="field-label">Humble suggestion:</span> Clarify these four items in a consolidated clean-up compilation or corrigendum, especially confirming whether Order XXI r. 3(1)(d)(iii) was meant to retain or narrow <em>"Constitution, statutes, ordinances..."</em>.</div>
</div>

<div class="finding">
  <div class="finding-head">
    <div class="finding-title">SC-07: Broken Amendment Splices &amp; "life imprisonment of death penalty" in G.S.R. 670(E)</div>
    <span class="badge t3">Apparent in Text (T3)</span>
  </div>
  <div class="finding-meta">Provisions: <strong>G.S.R. 670(E), Items 4, 6, 8, 9 &amp; 10</strong> | Source: PDF pp. 108–109 vs. pp. 17, 28, 35, 41</div>
  <blockquote><strong>Item 6 (Order XX, r. 5(3), p. 108):</strong> "...in the criminal appeals involving sentence of <u>life imprisonment of death penalty</u>:"<br/>
  <strong>Item 4 (Order XIII, r. 3, p. 108):</strong> "...<u>after</u> the words 'an advocate-on-record', the words '...' <u>shall be substituted</u>."<br/>
  <strong>Item 10 (Order XXXVIII, r. 7, p. 109):</strong> "...after the words 'verifying the facts relied on and', the words 'initially only the spare set of the petition and of the accompanying papers' shall be inserted;"</blockquote>
  <p><span class="field-label">Submission:</span> Five drafting slips appear inside G.S.R. 670(E): (1) <strong>Item 6</strong> prints <em>"life imprisonment <u>of</u> death penalty"</em> instead of <em>"<u>or</u> death penalty"</em>; (2) <strong>Item 4</strong> writes <em>"after ... shall be substituted"</em> instead of <em>"shall be inserted"</em> and pluralises <em>"Advocates-On-Records"</em>; (3) <strong>Item 10(a)</strong> inserts <em>"initially only the spare set..."</em> while leaving <em>"at least three copies of the petition and affidavit"</em> in the very same sentence, and 10(b) appends a new clause without punctuation; (4) <strong>Item 8</strong> omits label <code>(a)</code> before <code>(b)</code>; and (5) <strong>Item 9</strong> ends Order XXIV r. 3(ii) with a comma instead of <code>; and</code>.</p>
  <div class="draft-box"><span class="field-label">Humble suggestion:</span> Amend <em>"of"</em> to <em>"or"</em> in Order XX r. 5(3), replace <em>"substituted"</em> with <em>"inserted"</em> in Order XIII r. 3, and restate Order XXXVIII r. 7 cleanly as a single consolidated sentence.</div>
</div>

<div class="finding">
  <div class="finding-head">
    <div class="finding-title">SC-12: 2025 Gazette Short-Title Collisions, Omitted Footnote, Signature Lag &amp; Holiday Asymmetry</div>
    <span class="badge t2">Computer Cross-Check (T2)</span>
  </div>
  <div class="finding-meta">Sources: <strong>G.S.R. 670(E), 457(E), 688(E), 163(E), 240(E), 385(E)</strong> (2019–2025 Gazettes)</div>
  <blockquote><strong>G.S.R. 163(E) (07.03.2025), 240(E) (21.04.2025) &amp; 385(E) (14.06.2025):</strong> "1. (1) These rules may be called the <u>Supreme Court (Amendment) Rules, 2025</u>."<br/>
  <strong>G.S.R. 688(E) (05.11.2024), r. 1(2) &amp; Item 4:</strong> "...publication <u>on</u> the Official Gazette." | "In Order VI of said rules, <u>in rule 6,for rule 6,</u> (a) ... 'During the partial Court <u>Working</u> days, the Judge'..."</blockquote>
  <p><span class="field-label">Submission:</span> (1) All three 2025 amending notifications carry the exact same short title, omitting <em>(Second Amendment)</em> and <em>(Third Amendment)</em>; (2) <strong>G.S.R. 385(E)</strong>'s footnote omits <strong>G.S.R. 240(E)</strong>, and earlier footnotes vary between 27th/29th May 2014 and 16th/29th July 2024; (3) <code>sci.gov.in</code> omits <strong>G.S.R. 163(E)</strong> despite hosting G.S.R. 240(E) made under it; (4) <strong>G.S.R. 688(E)</strong> prints <em>"on the Official Gazette"</em>, duplicates <em>"in rule 6,for rule 6"</em>, and replaces <em>"vacation"</em> with <em>"partial Court working days"</em> in Order VI r. 6 and Order XXXVIII r. 1 without adding <em>"or holidays"</em> (unlike Order II rr. 3 and 6), leaving Christmas/holiday single-Judge coverage as a question for construction (T4); and (5) G.S.R. 670(E) (pub. 18.09.2019, signed 19.09.2019), G.S.R. 457(E) (pub. 29.07.2024, signed 30.07.2024), and G.S.R. 688(E) (pub. 06.11.2024, signed 07.11.2024) bear digital signatures dated one day after publication.</p>
  <div class="draft-box"><span class="field-label">Humble suggestion:</span> For Your Lordships' kind consideration, upload G.S.R. 163(E) to <em>sci.gov.in</em>, number future same-year amendments sequentially, clarify <em>"or holidays"</em> in Order VI r. 6 &amp; Order XXXVIII r. 1 if intended, and publish an official consolidated edition.</div>
</div>

<div class="finding">
  <div class="finding-head">
    <div class="finding-title">SC-13: Headline Printing &amp; Statutory-Title Slips ("handscript", "Hurrah", "Peoples", "Reinforcement")</div>
    <span class="badge t3">Apparent in Text (T3)</span>
  </div>
  <div class="finding-meta">Provisions: <strong>Orders XXXIV r. 4, XLVIII r. 1, LII r. 1 &amp; Third Sch. Part II Entry 12 / Part IV 2811</strong> | Source: PDF pp. 39, 51, 55, 64, 67</div>
  <blockquote><strong>Order XXXIV, r. 4 (p. 39):</strong> "...furnished with a certified copy of the <u>handscript</u>."<br/>
  <strong>Order XLVIII, r. 1 (p. 51):</strong> "...delivered in the case of '<u>Rupa Ashok Hurrah v. Ashok Hurrah and Ors.</u>'..."<br/>
  <strong>Third Schedule, Part II, Entry 12 (p. 64):</strong> "...<u>Representation of the Peoples Act, 1951</u>"</blockquote>
  <p><span class="field-label">Submission:</span> Verified directly on the printed Gazette PNGs: (1) Order XXXIV r. 4 prints <em>"handscript"</em> instead of <em>"transcript"</em> (cf. r. 3 immediately above it); (2) Order XLVIII r. 1 misspells <em>Rupa Ashok Hurra v. Ashok Hurra</em> as <em>"Hurrah"</em>; (3) Order LII r. 1 prints plural <em>"orders"</em> inside a singular list (<em>"Every writ, summons, orders, warrant"</em>); (4) Third Schedule Part II Entry 12 prints <em>"Peoples Act, 1951"</em> instead of <em>"People Act, 1951"</em>; and (5) 2014 Third Schedule Part IV item 2811 printed <em>"Reinforcement of Security Interest Act, 2002"</em> (later corrected to <em>Enforcement</em> by G.S.R. 240(E)).</p>
  <div class="draft-box"><span class="field-label">Humble suggestion:</span> Correct <em>transcript</em>, <em>Hurra</em>, <em>order</em>, and <em>Representation of the People Act, 1951</em> in an editorial clean-up notification.</div>
</div>

<div class="page-break"></div>

<!-- ==================== SECTION 6: COMPREHENSIVE LANGUAGE REVIEW ==================== -->
<h1>6. Comprehensive Line-by-Line Language Review: Grammatical, Syntactical &amp; Structural Inconsistencies</h1>

<p>In addition to the thirteen primary observations in Sections 4–5, a complete page-by-page reading of all 96 principal pages, the 2014 Circular (p. 106), and all six amending Gazettes (2019–2025) surfaced a distinct body of grammatical, syntactical, cross-reference, copy-paste, and structural slips (catalogued in full in Folder 05 — Detailed Notes of the accompanying digital record and verified directly on official printed pages).</p>

<h2>6.1 Direct Rule Contradictions &amp; Substantive Textual Omissions</h2>
<table>
  <thead>
    <tr>
      <th style="width: 24%;">Provision &amp; PDF Page</th>
      <th style="width: 50%;">Textual Inconsistency Observed</th>
      <th style="width: 26%;">Suggested Clarification</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Order VIII, r. 9(3)</strong><br/><span class="note-small">PDF/Pr. p. 14</span></td>
      <td>Directs <em>"the procedure prescribed by sub-rule (3) shall be followed"</em>—a reflexive loop omitting the pending-matter recovery step.</td>
      <td>Cite <em>Third Sch. Part II cl. 4</em> (and <em>Order VIII r. 8(4)</em> if 3-month call intended).</td>
    </tr>
    <tr>
      <td><strong>Order XLVI, rr. 7(ii), 28, 35</strong><br/><span class="note-small">PDF/Pr. pp. 48, 50</span></td>
      <td>Vice-Presidential election petition threshold is <strong>20</strong> electors in r. 7(ii) vs. <strong>10</strong> electors in rr. 28 and 35 (and s. 14A(1)(b) of the 1952 Act).</td>
      <td>Harmonise r. 7(ii) to <em>"ten"</em>.</td>
    </tr>
    <tr>
      <td><strong>Order XI, r. 7</strong><br/><span class="note-small">PDF/Pr. p. 16</span></td>
      <td><em>"notwithstanding"</em> Art. 145(3), permits <em>"not less than five Judges"</em> (inverted exception; contrast Order XXXVIII r. 1(2)).</td>
      <td>Amend to <em>"less than five Judges"</em>.</td>
    </tr>
    <tr>
      <td><strong>Order XIX, r. 8(ii)</strong><br/><span class="note-small">p. 23 + G.S.R. 670(E) p. 108</span></td>
      <td>Splicing item 5(a) without deleting <em>"unless otherwise ordered by the Court"</em> produces <em>"unless otherwise ordered by the Court if specifically ordered by the Court, transmit..."</em>.</td>
      <td>Delete <em>"unless otherwise ordered by the Court"</em>.</td>
    </tr>
    <tr>
      <td><strong>Order XXXVIII, r. 7</strong><br/><span class="note-small">p. 41 + G.S.R. 670(E) p. 109</span></td>
      <td>Item 10(a) inserts <em>"initially only the spare set..."</em> while keeping <em>"at least three copies of the petition and affidavit"</em> in the same sentence.</td>
      <td>Substitute cleanly into one coherent sentence.</td>
    </tr>
    <tr>
      <td><strong>Order VI, r. 6 &amp; Order XXXVIII, r. 1</strong><br/><span class="note-small">G.S.R. 688(E) items 4–5</span></td>
      <td>Replace <em>"vacation"</em> with <em>"partial Court working days"</em> without adding <em>"or holidays"</em>, unlike Order II rr. 3 &amp; 6 (question of construction, T4).</td>
      <td>Clarify <em>"or holidays"</em> if intended in both provisions.</td>
    </tr>
  </tbody>
</table>

<h2>6.2 Mistaken Cross-References, Copy-Paste Artefacts &amp; Form Template Errors</h2>
<table>
  <thead>
    <tr>
      <th style="width: 24%;">Provision &amp; PDF Page</th>
      <th style="width: 50%;">Textual Discrepancy Observed</th>
      <th style="width: 26%;">Intended Correction</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td><strong>Order XVIII, r. 12</strong><br/><span class="note-small">PDF/Pr. p. 22</span></td>
      <td><em>"the three preceding rules"</em> resolves to &#123;9, 10, 11&#125;, dragging in Legal Aid Rule 11 and omitting Court-fee Rule 8.</td>
      <td>Specify <em>"rules 8, 9 and 10"</em>.</td>
    </tr>
    <tr>
      <td><strong>Order XIX, r. 23</strong><br/><span class="note-small">PDF/Pr. p. 25</span></td>
      <td>Cites <em>"rule 15 or rule 16"</em> for objected documents; Rule 16 is cost deposit, while objections are in <strong>rules 14 and 15</strong>.</td>
      <td>Substitute <em>"rule 14 or rule 15"</em>.</td>
    </tr>
    <tr>
      <td><strong>Order XL, r. 7(7)</strong><br/><span class="note-small">PDF/Pr. p. 44</span></td>
      <td>Reads <em>"At the hearing of the reference"</em> inside Order XL (Transferred Cases), whereas sub-rule (8) below reads <em>"Transferred Case"</em>.</td>
      <td>Substitute <em>"Transferred Case"</em>.</td>
    </tr>
    <tr>
      <td><strong>Order XXII, r. 5</strong><br/><span class="note-small">PDF/Pr. p. 33</span></td>
      <td>Repeats <em>"the petition of appeal"</em> three times inside Order XXII (Criminal Special Leave Petitions), copy-pasted from Order XX r. 3.</td>
      <td>Substitute <em>"petition for special leave to appeal"</em>.</td>
    </tr>
    <tr>
      <td><strong>Form Nos. 10, 11, 28, 29</strong><br/><span class="note-small">PDF pp. 76–77, 93–95</span></td>
      <td>Form 29 prints <code>of ____ 201</code>; Form 28 hardcodes Civil SLP caption; Form 11 puts <em>"(here give number of Case in High Court, or Judicial Commissioner's Court)"</em> after <em>"dated the"</em>; Form 10 omits Order XVIII r. 11(2).</td>
      <td>Update blanks, add Criminal option, remove Judicial Commissioner's Court &amp; add O. XVIII r. 11(2).</td>
    </tr>
  </tbody>
</table>

<h2>6.3 Grammatical, Syntactical &amp; Typographical Slips Across Orders &amp; Schedules</h2>
<ul>
  <li><strong>Broken Splices &amp; Missing/Extra Words:</strong> <strong>Order III r. 8(i)</strong> (p. 4: <em>"represented"</em> for <em>re-presented</em>); <strong>Order IV r. 10 Expln.(c)</strong> (p. 7: <em>"of actual appearances"</em>); <strong>Order V r. 2(35)</strong> (p. 10: missing <em>"shall"</em> before <em>"be placed"</em>); <strong>Order VIII r. 2(b)</strong> (p. 13: <em>"be true translation"</em>); <strong>Order XV r. 1(2)</strong> (p. 19: <em>"Where respondent appears"</em>); <strong>Order XVIII r. 1(b)</strong> (p. 21: <em>"cost of respondent"</em>); <strong>Order XXIII r. 1</strong> (p. 34: <em>"communicated to aggrieved person"</em>); <strong>Order XXVI r. 12</strong> (p. 37: <em>"leave to the Court"</em>); <strong>Order XLIII r. 1</strong> (p. 45: <em>"of reference ... or from Governor"</em>); <strong>Order XLVIII r. 2(2)</strong> (p. 51: <em>"the Senior Advocate"</em>); <strong>G.S.R. 457(E)</strong> (p. 1: merged <code>(2) 2.</code> &amp; lowercase <em>"in order II"</em>); <strong>G.S.R. 688(E)</strong> (r. 1(2): <em>"on the Official Gazette"</em>; item 4: <em>"in rule 6,for rule 6,"</em> &amp; <em>"Working days"</em>); <strong>G.S.R. 385(E)</strong> (Order II r. 1 stray comma <em>"Court, shall"</em>; r. 3 ending <code>direct".</code>).</li>
  <li><strong>Misprints, Spelling &amp; Numbering Slips:</strong> <strong>G.S.R. 367(E)</strong> (p. 1: <code>the19th</code>); <strong>Order II r. 5</strong> (p. 3: <em>"ordinarily, sit"</em>); <strong>Order IV r. 1(c) &amp; passim</strong> (<code>alongwith</code>); <strong>Order VIII r. 6(3)</strong> (<em>"twenty eight"</em>) &amp; <strong>r. 8(2) vs. Order IX r. 6</strong> (<em>"Union Territory of Delhi"</em> vs. <em>"State of Delhi"</em>); <strong>Order XIV rr. 3–4</strong> (p. 18: <em>"lodgement"</em> vs. <em>"lodgment"</em>); <strong>Order XXIII r. 3</strong> (p. 34: <em>"demy-foolscape size,or"</em>); <strong>Order XXXIII</strong> (p. 39: <em>"shall, apply"</em>); <strong>Order XXXIV r. 4</strong> (p. 39: <em>"handscript"</em>); <strong>Order XLVIII r. 1</strong> (p. 51: <em>"Hurrah"</em>); <strong>Order L rr. 17, 21</strong> (p. 53: <em>"article 143 and 317(1)"</em>; <em>"Schedule II"</em> vs. <em>"Second Schedule"</em>); <strong>Order LII r. 1</strong> (p. 55: <em>"orders"</em>); <strong>Order LIII r. 3</strong> (p. 56: <em>"service of, notice"</em>); and missing spaces (<em>hardship,the</em> p. 16; <em>time,say,</em> p. 34; <em>India,payable</em> p. 35).</li>
  <li><strong>Schedules Audit (First, Second, Third):</strong> <strong>First Schedule item 8</strong> (p. 60: <em>"number of exhibit mark"</em> for <em>or</em>); <strong>Second Schedule Part I items 1 &amp; 6</strong> (p. 61: <em>"if any Advocate-on-Record"</em>, <em>"Petitions in courts"</em>); <strong>Third Schedule Part II Entry 4</strong> (p. 64: non-monetary valuation Rs. 5,000/- misnested as <code>Provided - (3)</code>, unlike Entry 3; Entry 12 <em>"Peoples Act, 1951"</em>); and <strong>Third Schedule Part IV (G.S.R. 240(E))</strong> (repealed MRTP/Forward Contracts/Gold Control/Hotel Receipts/IT Act 1961 &amp; <code>ent ertainment tax</code>).</li>
</ul>

<div class="draft-box"><span class="field-label">Cumulative Humble Submission on Section 6:</span> The minor drafting, grammatical, and cross-reference slips catalogued above are placed solely for editorial notice, in the humble hope that consolidating them whenever the next editorial compilation is undertaken may assist Bench, Bar, and Registry alike.</div>

<!-- ==================== SECTION 7: VERIFIED NON-FINDINGS ==================== -->
<h1>7. Candidate Queries Checked Where No Discrepancy Was Found</h1>

<p>For completeness of the verification record, eight candidate queries that arose during initial automated screening were re-checked against the official printed page images and amending Gazettes, and no textual discrepancy was observed in any of them:</p>

<ul>
  <li><strong>NF-01 — Complete Order Cross-Reference Integrity (All 57 Orders, 77 Citations):</strong> Every <code>Order &lt;Roman&gt;</code> citation across all 535 Rules and 30 Forms resolves to an existing Order (I–LVII) or CPC First Schedule Order, with zero citations to omitted or non-existent Orders.</li>
  <li><strong>NF-02 — Defect-Removal &amp; Re-Filing Timelines (Order III r. 8(vii) Proviso vs. Order V rr. 1(20) &amp; 2(32) vs. Order VIII r. 6(3), pp. 4, 9–10, 14):</strong> Checked for possible overlap among 28 days, 60 days, and 90 days. Formal interval analysis in Lean 4 confirms non-overlapping operation: 28 days for scrutiny defect cure; Registrar considers re-filing delay &le; 60 days; Chamber Judge considers delay &gt; 60 days; and 90 days triggers an Office Report on default before the Chamber Judge.</li>
  <li><strong>NF-03 — Order XVIII, Rule 10 (p. 22):</strong> Raw OCR misread <code>"rule 8"</code> as <code>"rule I"</code>. Direct visual inspection of the printed Gazette (PDF/Printed p. 22) shows the text prints <em>"under rule 8 or rule 9"</em>—no textual error exists.</li>
  <li><strong>NF-04 — Order XIX, Rule 36 Proviso (G.S.R. 670(E) Item 5(e), p. 108 &rarr; Order V, p. 9):</strong> Checked the 2019 citation to <em>"rule 1(30) of Order V"</em> directly on PDF/Printed p. 9 and observed that Order V, Rule 1(30) is present (pre-final hearing certification)—citation resolves accurately.</li>
  <li><strong>NF-05 — Order XL, Rule 5(7) (p. 44):</strong> Raw OCR printed <code>"rules 12 to IS"</code>; visual inspection of PDF/Printed p. 44 shows <em>"rules 12 to 15 of Order XIX"</em>—no textual error exists.</li>
  <li><strong>NF-06 — Order LV, Rules 6 &amp; 7 (p. 57):</strong> Raw OCR displaced rule number <code>7.</code>; visual inspection of PDF/Printed p. 57 shows Rules 6 and 7 are both intact and properly numbered—no textual error exists.</li>
  <li><strong>NF-07 — Order LVI, Part I, Item 15 (p. 58 &rarr; Order LIII, p. 56):</strong> Checked directly on PDF/Printed p. 56 that <em>"Rule 5, Order LIII of these Rules"</em> points to affidavits of service—citation resolves accurately.</li>
  <li><strong>NF-08 — Order II Sequence (G.S.R. 457(E) &rarr; 688(E) &rarr; 385(E)):</strong> Observed that G.S.R. 385(E) (14.06.2025, w.e.f. 14.07.2025) updates Order II rr. 1–3 alongside G.S.R. 688(E)'s <em>"partial Court working days"</em> terminology and 95-day ceiling without leaving conflicting operative rules.</li>
</ul>

<!-- ==================== SECTION 8: METHODOLOGY ==================== -->
<h1>8. Brief Note on Verification Method &amp; Computational Tools</h1>

<p>To ensure complete dependability of every quotation, page number, and statutory reference, four independent verification layers were combined with transparent use of modern computational assistants:</p>

<ol>
  <li><strong>Official Source Fingerprinting:</strong> All 12 official PDFs obtained from <span class="mono">sci.gov.in</span>, <span class="mono">egazette.gov.in</span>, and <span class="mono">legislative.gov.in</span> were recorded with SHA-256 fingerprints before text extraction.</li>
  <li><strong>Complete Structural Index &amp; Cross-Reference Audit:</strong> Automated scripts indexed all 9 Parts, 57 Orders, 535 Rules, 4 Schedules, 30 Forms, and 6 amending Gazettes, checking all 77 Order cross-references and visually inspecting rendered PNG page images of the 2014 scanned Gazette.</li>
  <li><strong>Byte-for-Byte Quote &amp; Planted-Error Mutation Gates:</strong> Lean 4 does not ingest PDF files directly; fidelity between the official PDFs and the encoded facts was enforced independently by automated Python quote verification across all <strong>55/55</strong> canonical facts (born-digital exact text match against Gazette and Central Act PDFs, plus visually verified page-by-page transcriptions anchored to raw OCR tokens for the scanned 2014 Gazette). To test detector reliability, <strong>135 deliberate errors</strong> (altered words, shifted PDF/printed pages, semantic swaps, Lean desyncs, SHA-256 corruption) were planted and <strong>135/135 were rejected</strong> alongside <strong>1/1</strong> clean control pass.</li>
  <li><strong>Formal Machine-Checked Logic (Lean 4.33.0) &amp; Clean Isolated Rebuild:</strong> The Lean 4 project built cleanly from scratch in a fresh isolated temporary directory with zero errors, zero warnings, zero <code>sorry</code>, zero forbidden tokens, and <strong>{thm_count}/{thm_count} public theorems</strong> (comprising quantified arithmetic/logical proofs for SC-02, SC-03, SC-08, NF-02 and deterministic finite table cross-checks for SC-01, SC-04–SC-06, SC-09–SC-12) verified to depend exclusively on standard Lean axioms (<span class="mono">propext</span>, <span class="mono">Classical.choice</span>, <span class="mono">Quot.sound</span>).</li>
</ol>

<p><strong>Humble and Candid Disclosure of AI Automation:</strong> In complete candour before this Hon'ble Court, the undersigned respectfully discloses that <em>Antigravity Gemini 4 Hydrogen High</em> was used for automation in preparing the text-indexing scripts, Lean 4 formalisation, and editorial formatting, and <em>Grok Bot</em> was used for an independent automated review of the draft report and verification archive. Because submissions placed before the Hon'ble Supreme Court demand absolute fidelity to the printed record, no AI-generated output was accepted on trust: every formal proof was independently verified by the deterministic Lean 4.33.0 proof kernel, every quoted rule and footnote was checked against the official PDFs and rendered PNG page images, and sole responsibility for every factual citation, classification, and humble suggestion rests entirely with <strong>Suyash Verma</strong>.</p>

<div class="page-break"></div>

<!-- ==================== SECTION 9: APPENDIX ==================== -->
<h1>9. Appendix</h1>

<h2>A. Official Sources &amp; SHA-256 Fingerprints</h2>
<table>
  <thead>
    <tr>
      <th style="width: 31%;">Official Document</th>
      <th style="width: 29%;">File Name</th>
      <th style="width: 40%;">SHA-256 Fingerprint</th>
    </tr>
  </thead>
  <tbody>
    {manifest_html}
  </tbody>
</table>

<h2>B. Schedules &amp; Forms Audit Summary (Schedules I–IV &amp; Forms 1–30)</h2>
<ul>
  <li><strong>Schedules Audited (4 Schedules):</strong> First Schedule (Printing of Record, 11 rules, PDF pp. 59–60); Second Schedule (Advocates' Fees, Parts I–III, PDF pp. 61–62); Third Schedule (Table of Court Fees &amp; Subject Categories, Parts I–IV, PDF pp. 63–68, plus G.S.R. 240(E) substituted Part IV); Fourth Schedule (Forms Nos. 1–30, PDF pp. 68–96).</li>
  <li><strong>Forms Checked Visually on Rendered Scanned Pages (30 Forms, Nos. 1–30):</strong> Forms 1–24 and 28–29 cite their prescribing Order/Rule in their heading (all verified valid); <strong>Forms 25, 26, 27, and 30</strong> omit prescribing Order/Rule headers; <strong>Form 29</strong> retains hardcoded <code>201</code> decade prefix; <strong>Form 28</strong> hardcodes Civil SLP caption; <strong>Form 11</strong> misplaces case-number prompt and retains <em>Judicial Commissioner's Court</em>; and <strong>Form 30</strong>'s printed Note stands overridden by the 19.08.2014 Circular.</li>
</ul>

<h2>C. Records Not Available Online &amp; Page-Numbering Convention</h2>
<ul>
  <li><strong>Records Not Available / Portal Access Notes:</strong> (1) As of 17 December 2026, no 2026 G.S.R. amending notification for the <em>Supreme Court Rules, 2013</em> was found on <span class="mono">sci.gov.in</span> or <span class="mono">egazette.gov.in</span>; (2) <span class="mono">sci.gov.in/supreme-court-rules/</span> does not host G.S.R. 163(E) (07.03.2025), which was obtained directly from <span class="mono">egazette.gov.in</span>; (3) direct PDF bitstream endpoints on <span class="mono">indiacode.gov.in</span> (migrated to an Angular SPA) and <span class="mono">mca.gov.in</span> for older pre-2019 Central Acts (CPC 1908, Limitation Act 1963, Advocates Act 1961, Companies Act 2013, Arbitration Act 1996, CrPC 1973) did not serve raw PDFs via non-interactive HTTP clients in this environment, whereas full official e-Gazette / Legislative Department PDFs were obtained for the Constitution of India, BNS 2023, BNSS 2023, BSA 2023, Consumer Protection Act 2019, and Income-tax Act 2025; and (4) pp. 97–105 of the 2014 PDF (AoR Examination Regulations and Contempt Rules, 1975) were excluded as separate instruments per project scope.</li>
  <li><strong>Page-Numbering Convention:</strong> In <code>scr_2013_sci_20240116.pdf</code>, PDF pp. 1–96 correspond identically to printed Gazette pp. 1–96 (<code>PDF page = Printed page</code>), PDF p. 106 is the standalone 19.08.2014 Circular (1 p.), and PDF pp. 107–109 correspond to printed Gazette pp. 1–3 of G.S.R. 670(E).</li>
</ul>

<h2>D. Accompanying Digital Record (Pendrive) &amp; Public Verification Repository</h2>
<p>Respectfully enclosed herewith is a standalone, pendrive-ready digital archive organised into five clearly labelled folders: <code>01_Report/</code> (this PDF Report and HTML source); <code>02_Official_Sources/</code> (all 12 downloaded official PDFs and <code>SHA256SUMS.txt</code>); <code>03_Lean_Formal_Verification/</code> (the complete Lean 4.33.0 project and build guide); <code>04_Verification_Scripts_and_Audit_Data/</code> (structural indexer, quote gate, 135-mutant test suite, axiom checker, and JSON ledgers); and <code>05_Detailed_Notes/</code> (line-by-line review notes, verified non-findings log, and working consolidated diff log), accompanied by <code>00_START_HERE.txt</code>.</p>
<p>The complete open-source verification repository is publicly available at:<br/>
<a href="https://github.com/advocu/lean-supreme-court-rules-2013">https://github.com/advocu/lean-supreme-court-rules-2013</a></p>

<p style="margin-top: 16pt; text-align: right; font-style: italic; color: #1b365d;">
  Submitted with utmost respect,<br />
  <strong>Suyash Verma</strong><br />
  17 December 2026
</p>

</body>
</html>
"""


def main() -> None:
    html = build_html()
    html_path = ROOT / "report" / "report.html"
    pdf_path = ROOT / "Supreme-Court-Rules-2013-Analysis.pdf"
    html_path.write_text(html, encoding="utf-8")
    subprocess.run(
        [
            "chromium",
            "--headless",
            "--no-sandbox",
            "--disable-gpu",
            f"--print-to-pdf={pdf_path}",
            "--no-pdf-header-footer",
            str(html_path),
        ],
        check=True,
    )
    info = subprocess.check_output(["pdfinfo", str(pdf_path)]).decode("utf-8", "replace")
    print("Generated PDF:", pdf_path)
    for l in info.splitlines():
        if l.startswith(("Pages:", "Page size:", "File size:")):
            print(" ", l)


if __name__ == "__main__":
    main()
