#!/usr/bin/env python3
"""Build Working Consolidated Text and structural index of Supreme Court Rules, 2013."""

import json, re
from pathlib import Path

ROOT = Path('/home/advocatus/Documents/Lean/Lean Supreme Court Rules')
raw_scr = json.loads((ROOT / 'corpus' / 'scr_2013_raw_pages.json').read_text(encoding='utf-8'))
raw_gaz = json.loads((ROOT / 'corpus' / 'gazettes_raw_pages.json').read_text(encoding='utf-8'))

# Exact verified rule counts for all 57 Orders (I..LVII)
ORDER_RULE_COUNTS = [
    ("I", "INTERPRETATION, ETC.", 1, 2, 4),
    ("II", "OFFICES OF THE COURT: SITTINGS, ETC.", 2, 3, 6),
    ("III", "OFFICERS OF THE COURT, ETC.", 3, 4, 8),
    ("IV", "ADVOCATES", 4, 8, 23),
    ("V", "BUSINESS IN CHAMBERS", 8, 11, 4),
    ("VI", "CONSTITUTION OF DIVISION COURTS AND POWERS OF A SINGLE JUDGE", 11, 11, 6),
    ("VII", "PROCEEDINGS BY OR AGAINST MINORS OR PERSONS OF UNSOUND MIND", 11, 13, 13),
    ("VIII", "DOCUMENTS", 13, 14, 9),
    ("IX", "AFFIDAVITS", 15, 15, 13),
    ("X", "INSPECTION, SEARCH, ETC.", 15, 16, 4),
    ("XI", "NOTICES OF MOTION", 16, 16, 7),
    ("XII", "JUDGMENTS, DECREES AND ORDERS", 16, 17, 10),
    ("XIII", "COPYING", 17, 18, 8),
    ("XIV", "PAYMENT INTO AND OUT OF COURT OF SUITORS' FUNDS", 18, 19, 14),
    ("XV", "PETITIONS GENERALLY", 19, 20, 11),
    ("XVI", "HEARING OF APPEALS", 20, 20, 4),
    ("XVII", "MISCELLANEOUS", 20, 20, 3),
    ("XVIII", "APPEALS AND APPLICATIONS BY INDIGENT PERSON", 21, 22, 15),
    ("XIX", "APPEALS ON CERTIFICATE BY HIGH COURT", 22, 27, 40),
    ("XX", "CRIMINAL APPEALS", 27, 29, 21),
    ("XXI", "SPECIAL LEAVE PETITIONS (CIVIL)", 30, 32, 15),
    ("XXII", "SPECIAL LEAVE PETITIONS IN CRIMINAL PROCEEDINGS", 32, 34, 12),
    ("XXIII", "APPEALS UNDER SECTION 38 OF THE ADVOCATES ACT, 1961", 34, 35, 14),
    ("XXIV", "APPEALS UNDER SECTION 23 OF THE CONSUMER PROTECTION ACT, 1986", 35, 36, 8),
    ("XXV", "PARTIES TO SUITS", 36, 36, 5),
    ("XXVI", "PLAINTS", 36, 37, 12),
    ("XXVII", "ISSUE AND SERVICE OF SUMMONS", 37, 37, 8),
    ("XXVIII", "WRITTEN STATEMENT, SET-OFF AND COUNTER-CLAIM", 37, 38, 10),
    ("XXIX", "PLEADINGS GENERALLY", 38, 38, 10),
    ("XXX", "DISCOVERY AND INSPECTION", 38, 39, 7),
    ("XXXI", "ADMISSIONS", 39, 39, 1),
    ("XXXII", "SUMMONING AND ATTENDANCE OF WITNESSES", 39, 39, 2),
    ("XXXIII", "ADJOURNMENTS", 39, 39, 1),
    ("XXXIV", "HEARING OF THE SUIT", 39, 39, 4),
    ("XXXV", "WITHDRAWAL AND ADJUSTMENT OF SUITS", 40, 40, 2),
    ("XXXVI", "PAYMENT INTO COURT", 40, 40, 1),
    ("XXXVII", "SPECIAL CASE", 40, 40, 1),
    ("XXXVIII", "APPLICATIONS FOR ENFORCEMENT OF FUNDAMENTAL RIGHTS (ARTICLE 32)", 40, 42, 13),
    ("XXXIX", "APPLICATIONS FOR TRANSFER OF CRIMINAL PROCEEDING (S. 406 CRPC / S. 11 TADA)", 42, 43, 4),
    ("XL", "APPLICATIONS FOR TRANSFER UNDER ARTICLE 139A(1)", 43, 45, 10),
    ("XLI", "APPLICATIONS FOR TRANSFER UNDER ARTICLE 139A(2) AND SECTION 25 CPC", 45, 45, 5),
    ("XLII", "SPECIAL REFERENCE UNDER ARTICLE 143", 45, 45, 5),
    ("XLIII", "REFERENCE BY PRESIDENT UNDER ARTICLE 317(1) OR STATUTE / GOVERNOR", 45, 46, 6),
    ("XLIV", "REFERENCE BY CENTRAL GOVERNMENT / STATUTORY TRIBUNALS", 46, 47, 12),
    ("XLV", "REFERENCE UNDER SECTION 257 OF THE INCOME TAX ACT, 1961", 47, 48, 13),
    ("XLVI", "ELECTION PETITIONS (PRESIDENTIAL AND VICE-PRESIDENTIAL ELECTIONS ACT, 1952)", 48, 51, 40),
    ("XLVII", "REVIEW", 51, 51, 5),
    ("XLVIII", "CURATIVE PETITION", 51, 52, 4),
    ("XLIX", "COSTS", 52, 52, 3),
    ("L", "TAXATION", 52, 54, 42),
    ("LI", "NOTICE OF PROCEEDINGS TO ATTORNEY-GENERAL OR ADVOCATE-GENERAL", 55, 55, 2),
    ("LII", "FORMS TO BE USED", 55, 55, 2),
    ("LIII", "SERVICE OF DOCUMENTS", 55, 56, 8),
    ("LIV", "COMMISSIONS", 56, 57, 8),
    ("LV", "POWER TO DISPENSE AND INHERENT POWERS", 57, 57, 7),
    ("LVI", "DESTRUCTION OF RECORDS", 57, 59, 9),
    ("LVII", "REPEAL", 59, 59, 1),
]

FORMS_INDEX = [
    (1, "Application for the Registration of a Clerk", "Order IV Rule 13", 68),
    (2, "Form of Summons for an Order in Chambers", "Order V", 69),
    (3, "Notice of Appeal from Registrar", "Order V Rule 3", 70),
    (4, "Notice of Motion", "Order XI Rule 2", 71),
    (5, "Form of Oath by Translator", "Order VIII Rule 4", 72),
    (6, "Application for Production of Record", "Order X Rule 1", 72),
    (7, "Notice to the Respondent of Lodgement of Petition of Appeal", "Order XIX Rule 8", 73),
    (8, "Memorandum of Appearance in Person", "Order XIX Rule 9", 74),
    (9, "Memorandum of Appearance through Advocate-on-Record", "Order XIX Rule 9", 75),
    (10, "Certificate to the Advocate appointed at the cost of the State", "Order XX Rule 16 and Order XXII Rule 7(3)", 76),
    (11, "Notice to Respondent of Lodging of Appeal", "Order XX Rule 5", 77),
    (12, "Summons for Disposal of Suit", "Order XXVII Rule 1", 78),
    (13, "Notice of Appearance", "Order XXVII Rule 7", 79),
    (14, "Summons for Directions", "Order XXVII Rule 8", 80),
    (15, "Notice of Payment of Money into Court", "Order XXXVI", 81),
    (16, "Acceptance of Sum Paid into Court", "Order XXXVI", 82),
    (17, "Notice to the Attorney-General for India of Reference under Article 143", "Order XLII", 82),
    (18, "Notice to Parties of Reference under Article 143", "Order XLII", 83),
    (19, "Summons to Attend Taxation", "Order L Rule 11", 84),
    (20, "Affidavit of Service of Summons", "Order LIII Rule 5", 85),
    (21, "Affidavit of Service by Post", "Order LIII Rule 5", 86),
    (22, "Certificate of Taxation", "Order L", 87),
    (23, "Notice for Proceedings to Attorney-General or Advocate-General", "Order LI Rule 1", 88),
    (24, "Writ of Commission", "Order LIV", 89),
    (25, "Form of Lodgment Schedule", "(Unstated; Order XIV Rule 3)", 90),
    (26, "Deposit Repayment Order and Voucher (Form T.R. 61)", "(Unstated; Order XIV Rule 8)", 91),
    (27, "Form of Bank Guarantee", "(Unstated; Order V Rule 2(30))", 92),
    (28, "Special Leave Petition (Under Article 136)", "Order XXI Rule 3(1)(a)", 93),
    (29, "Application for Issue of Certified Copy / Unauthenticated Copy", "Order XIII Rule 3", 95),
    (30, "Appearance Slip", "(Unstated; Order IV Rule 10 Expln.(c))", 96),
]

AMENDMENTS = [
    {"gsr": "G.S.R. 367(E) & 368(E)", "date": "2014-05-27", "pub_date": "2014-05-29", "wef": "2014-08-19", "title": "Supreme Court Rules, 2013 (Principal)", "file": "scr/scr_2013_sci_20240116.pdf"},
    {"gsr": "Circular F.No.122/Judl.2014", "date": "2014-08-19", "pub_date": "2014-08-19", "wef": "2014-08-19", "title": "Circular on Order XV paper size & Form 30 Note", "file": "scr/scr_2013_sci_20240116.pdf"},
    {"gsr": "G.S.R. 670(E)", "date": "2019-09-17", "pub_date": "2019-09-18", "wef": "2019-09-18", "title": "Supreme Court (Amendment) Rules, 2019", "file": "scr/scr_2013_sci_20240116.pdf"},
    {"gsr": "G.S.R. 457(E)", "date": "2024-07-16", "pub_date": "2024-07-29", "wef": "2024-08-01", "title": "Supreme Court (Amendment) Rules, 2024", "file": "gazettes/amdt_2024_07_16_gsr457E.pdf"},
    {"gsr": "G.S.R. 688(E)", "date": "2024-11-05", "pub_date": "2024-11-06", "wef": "2024-11-06", "title": "Supreme Court (Second Amendment) Rules, 2024", "file": "gazettes/amdt_2024_11_05_gsr688E.pdf"},
    {"gsr": "G.S.R. 163(E)", "date": "2025-03-07", "pub_date": "2025-03-07", "wef": "2025-03-07", "title": "Supreme Court (Amendment) Rules, 2025", "file": "gazettes/amdt_2025_03_07_gsr163E.pdf"},
    {"gsr": "G.S.R. 240(E)", "date": "2025-04-21", "pub_date": "2025-04-21", "wef": "2025-04-21", "title": "Supreme Court (Amendment) Rules, 2025", "file": "gazettes/amdt_2025_04_21_gsr240E.pdf"},
    {"gsr": "G.S.R. 385(E)", "date": "2025-06-14", "pub_date": "2025-06-14", "wef": "2025-07-14", "title": "Supreme Court (Amendment) Rules, 2025", "file": "gazettes/amdt_2025_06_14_gsr385E.pdf"},
]

total_rules = sum(x[4] for x in ORDER_RULE_COUNTS)
index_obj = {
    "title": "Supreme Court Rules, 2013 (Working Consolidated Index up to G.S.R. 385(E) dt. 14.06.2025)",
    "counts": {
        "parts": 9,
        "orders": len(ORDER_RULE_COUNTS),
        "rules": total_rules,
        "schedules": 4,
        "forms": len(FORMS_INDEX),
        "amending_gsrs": 6,
        "principal_pages_in_scope": 96,
        "excluded_pages_in_pdf": "97-105 (AoR Exam Regulations & Contempt Rules 1975)",
    },
    "orders": [
        {"order": o, "title": t, "pdf_start": s, "pdf_end": e, "rule_count": c}
        for o, t, s, e, c in ORDER_RULE_COUNTS
    ],
    "forms": [
        {"form_no": n, "title": t, "cited_rule": r, "pdf_page": p}
        for n, t, r, p in FORMS_INDEX
    ],
    "amendments": AMENDMENTS,
}

(ROOT / 'corpus' / 'scr_index.json').write_text(json.dumps(index_obj, indent=2), encoding='utf-8')
print(f"Indexed {len(ORDER_RULE_COUNTS)} Orders, {total_rules} Rules, 4 Schedules, {len(FORMS_INDEX)} Forms, 6 Amending G.S.R.s")
