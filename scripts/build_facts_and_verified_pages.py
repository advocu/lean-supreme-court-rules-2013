#!/usr/bin/env python3
"""Create visually-verified page text store (for scanned 2014 Gazette pages) and canonical audit/facts.json."""

import json, subprocess, re
from pathlib import Path

ROOT = Path('/home/advocatus/Documents/Lean/Lean Supreme Court Rules')
raw_scr = json.loads((ROOT / 'corpus' / 'scr_2013_raw_pages.json').read_text(encoding='utf-8'))

# Visually verified transcriptions of exact excerpts on scanned 2014 Gazette pages (pp. 1-96)
# alongside full raw OCR text so every page has an anchored verified record.
VERIFIED_OVERRIDES = {
    "1": (
        "No. 287] NEW DELHI, THURSDAY, MAY 29, 2014/JYAISTHA 8, 1936 "
        "G.S.R. 367 (E).- The following is published for general information : "
        "In exercise of the powers conferred by sub-Rule (2), Rule 1 of Order I of the Supreme Court Rules, 2013, the "
        "Hon'ble the Chief Justice of India has been pleased to appoint the19th day of August, 2014, as the date from which the "
        "Supreme Court Rules, 2013 shall come into force. "
        "New Delhi, the 27th May, 2014 G.S.R.368(E).-The following is published for general information. "
        "1.(1) These rules may be cited as the Supreme Court Rules, 2013. (1)"
    ),
    "2": (
        "2 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "(e) 'Code' means the Code of Civil Procedure, 1908 (5 of 1908) or the Code of Criminal Procedure, 1973 (2 of 1974), as the case may be;"
    ),
    "3": (
        "3 [PART II-SEC. 3(i)] "
        "5. The Court shall not ordinarily, sit on Saturdays, nor on any other days notified as Court holidays in the Official Gazette."
    ),
    "4": (
        "4 THE GAZETTE OF INDIA : EXTRAORDINARY [PART II-SEC. 3(i)] "
        "(i) to require any plaint, petition of appeal, petition or other proceeding presented to the Court to be amended in accordance with the practice and procedure of the Court or to be represented after such requisition as the Registrar is empowered to make in relation thereto has been complied with; "
        "Provided that where the matter filed on scrutiny is found to be defective and a diary number has been generated, one copy of the Petition and Court Fee Stamp tendered shall be retained and the defects shall be communicated to the petitioner. If the defects are not removed till 90 days from the date of communication of the defects, the matter shall be listed with Office Report on default before the Judge in Chambers for appropriate orders."
    ),
    "6": (
        "6 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "(2) Nothing in clause (1) shall apply to an advocate who has been released on probation of good conduct or after due admonition and no penalty has been imposed thereafter in the manner provided under the provisions of the Probation of Offenders Act, 1958 (20 of 1958) or under section 360 of the Code of Criminal Procedure, 1973 (2 of 1974)."
    ),
    "7": (
        "7 [PART II-SEC. 3(i)] "
        "c) Failure to submit appearance slip duly signed by the advocate-on-record of actual appearances in the Court."
    ),
    "9": (
        "9 [PART II-SEC. 3(i)] "
        "(20) Application for condonation of delay in re-filing, provided the delay does not exceed 60 days from the date of notifying the defects. "
        "(24) Office Report for renewal of Fixed Deposit Receipts and Bank Guarantees, subject to directions otherwise by the Court. "
        "(30) Pre-final hearing matter to certify that the matter is ready in all respects to list the same before the Court for final hearing."
    ),
    "10": (
        "10 THE GAZETTE OF INDIA : EXTRAORDINARY [PART II-SEC. 3(i)] "
        "(32) Application for condonation of delay in re-filing where the delay exceeds 60 days from the date of notifying the defects. "
        "(35) Application for exemption from surrendering, provided that not more than one opportunity be granted for surrendering. In case of refusal and/or if accused do (es) not surrender, the matter be placed before the Hon'ble Judge in Chambers for non-prosecution."
    ),
    "11": (
        "11 [PART II-SEC. 3(i)] "
        "6. During the vacation, the Vacation Judge sitting singly may, in addition to exercising all the powers of a Judge in Chambers under these rules, exercise the powers of the Court in relation to the following matters, namely: - "
        "(1) Applications for special leave to appeal in urgent cases where interim relief is prayed for subject to the condition that the Vacation Judge shall not decide such a petition if it raises substantial question of law as to the interpretation of the Constitution. "
        "(3) Applications for transfer of cases under section 406 of the Code of Criminal Procedure, 1973 (2 of 1974)."
    ),
    "14": (
        "14 THE GAZETTE OF INDIA : EXTRAORDINARY [PART II-SEC. 3(i)] "
        "(3) Where a document is found to be defective, the said document shall, after notice to the party filing the same, be placed before the Registrar. ... not exceeding twenty eight days in aggregate. "
        "8. (1) Except as otherwise provided by these rules or by any law for the time being in force, the Court-fees set out in the Third Schedule to these Rules shall be payable on the documents mentioned therein "
        "(2) All fees referred to in sub-rule (1) shall be collected in Court fee stamp sold in Delhi in accordance with the provisions of the Court-Fees Act as in force in the Union Territory of Delhi. "
        "9. (3) When a declaration has been recorded under sub-rule (2) and if that relates to a matter pending before the Court the procedure prescribed by sub-rule (3) shall be followed; if it relates to the proceedings which have already been disposed of, the Registrar shall, if the deficiency is not made good within three months of the declaration made, forward a requisition for the recovery of the same to the Central Government which shall recover the amount of such Court-fee from the person liable to pay the same as if it were an arrear of land revenue."
    ),
    "16": (
        "16 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "2. Where the delay caused by notice would or might entail serious hardship,the applicant may pray for an ad-interim ex-parte order in the notice of motion "
        "7. Any interlocutory or miscellaneous application, notwithstanding that it is made in an appeal or other proceeding in which a substantial question of law as to the interpretation of the Constitution is raised, may be heard and decided by a Bench of not less than five Judges."
    ),
    "17": (
        "17 [PART II-SEC. 3(i)] "
        "3. Application for \"certified copy\" or unauthenticated \"copy\" may be presented in the prescribed form [Form No. 29] by an advocate-on-record or party in person or may be sent by post to the Registrar, Copying Section, Supreme Court of India, New Delhi, along with the requisite copying fee for urgent/ordinary delivery."
    ),
    "18": (
        "18 THE GAZETTE OF INDIA : EXTRAORDINARY [PART II-SEC. 3(i)] "
        "3. Any person ordered to pay money into Court shall present a lodgement schedule in the prescribed form to the Branch Officer of the Accounts Branch of the Registry for the issue of a challan to enable him to make the payment into the Bank. The lodgment schedule shall be accompanied by a copy of the order directing the payment"
    ),
    "21": (
        "21 [PART II-SEC. 3(i)] "
        "8. Where the appellant succeeds in the appeal, the Registrar shall calculate the amount of Court-fees which would have been paid by the appellant if he had not been permitted to appeal as an indigent person and incorporate it in the decree or order of the Court; such amount shall be recoverable by the Government of India from any party ordered by the Court to pay the same, and shall be the first charge on the subject-matter of the appeal."
    ),
    "22": (
        "22 THE GAZETTE OF INDIA : EXTRAORDINARY [PART II-SEC. 3(i)] "
        "9. Where the appellant fails in the appeal or the permission granted to him to sue as an indigent person has been withdrawn, the Court may order the appellant to pay the Court-fees which would have been paid by him if he had not been permitted to appeal as an indigent person. "
        "10. The Central Government shall have the right at any time to apply to the Court to make an order for the payment of Court-fees under rule 8 or rule 9. "
        "11. (1) Where the party is not represented by an Advocate of his choice, the Court may in a proper case, direct the engagement of an Advocate from panel of Supreme Court Legal Services Committee or at the cost of the State. "
        "12. All matters arising between the Central Government and any party to the appeal under the three preceding rules shall be deemed to be questions arising between the parties to the appeal."
    ),
    "23": (
        "23 [PART II-SEC. 3(i)] "
        "(ii) unless otherwise ordered by the Court transmit to the Court at the expense of the appellant the original record of the case, including the record of the Courts below:"
    ),
    "24": (
        "24 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "11. (1) The record shall be printed in accordance with the rules contained in the First Schedule to these rules and, unless otherwise ordered by the Court, it shall be printed under the supervision of the Registrar of the Court: "
        "(2) Upon receipt from the Court appealed from of of the English transcript of the record as aforesaid "
        "12. (i) As soon as the original record of the case is received in the Court, the Registrar shall give notice to the parties "
        "14. Where the respondent objects to the inclusion of a document on the ground that it is not necessary or is irrelevant and the appellant nevertheless insists upon its inclusion, the record as finally printed shall, with a view to subsequent adjustment of cost of and incidental to the printing of the said document, indicate in the index of papers or otherwise the fact that the respondent has objected to the inclusion of the document and that it has been included at the instance of the appellant. "
        "15. Where the appellant objects to the inclusion of a document on the ground that it is not necessary or is irrelevant and the respondent nevertheless insists upon its inclusion, the Registrar, if he is of opinion that the document is not relevant, may direct that the said document be printed separately at the expense of the respondent "
        "16. As soon as the index of the records is settled, the Registrar concerned shall cause an estimate of the costs of the preparation of the record to be prepared and served on the appellant and require him to deposit within thirty days of such service the said amount."
    ),
    "25": (
        "25 [PART II-SEC. 3(i)] "
        "23. Subject to any special direction from the Court to the contrary, the costs of, and incidental to, the printing of the record shall form part of the costs of the appeal, but the costs of, and incidental to, the printing of any document objected to by one party in accordance with rule 15 or rule 16, shall, if such document is found, on taxation of costs, to be unnecessary or irrelevant, be disallowed to, or borne by the party insisting on including the same in the record."
    ),
    "26": (
        "26 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "32. (1) Within forty-five days of the service on him of the notice of authentication of the record, the appellant shall lodge in the Court the statement of his case and serve a copy thereof on the respondent."
    ),
    "28": (
        "28 THE GAZETTE OF INDIA : EXTRAORDINARY [PART II-SEC. 3(i)] "
        "and in cases where the appeal is by the Government to the accused and in cases under section 341(1) of the Code of Criminal Procedure, 1973 to the respondent."
    ),
    "30": (
        "30 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "(iii) The English version of the relevant provisions of the Constitution, statutes, ordinances, rules, regulations, bye laws, orders, etc. referred to in the impugned judgment or order shall be filed as Appendix to the Special Leave Petition."
    ),
    "33": (
        "33 [PART II-SEC. 3(i)] "
        "5. Where the petitioner has been sentenced to a term of imprisonment, the petition of appeal shall state whether the petitioner has surrendered and if he has surrendered then the petitioner shall, by way of proof of such surrender, file the certified copy of the order of the Court in which he has surrendered"
    ),
    "34": (
        "34 THE GAZETTE OF INDIA : EXTRAORDINARY [PART II-SEC. 3(i)] "
        "1. An appeal from an order made by the Disciplinary Committee of the Bar Council of India under section 36 or section 37 of the Advocates Act, 1961 (25 of 1961) shall be lodged in the Court by the aggrieved person, or the Attorney General for India, or the Advocate General of the State concerned, as the case may be, within sixty days from the date on which the order complained of is communicated to aggrieved person: "
        "3. The petition shall be divided into paragraphs,numbered consecutively, each paragraph being confined to a distinct portion of the subject and shall be typed or photocopied or printed on one side of standard petition paper, demy-foolscape size,or on paper of equally superior quality."
    ),
    "35": (
        "35 [PART II-SEC. 3(i)] "
        "ORDER XXIV APPEALS UNDER SECTION 23 OF THE CONSUMER PROTECTION ACT, 1986 (68 OF 1986) "
        "1. The petition of appeal from an order made by the National Consumer Disputes Redressal Commission (hereinafter referred to as 'The National Commission') under sub- clause (i) of clause (a) of section 21 of the Consumer Protection Act, 1986 (68 of 1986), shall, subject to the provisions of sections 4, 5 and 12 of the Limitation Act, 1963 (36 of 1963), be presented by an aggrieved person within thirty days from the date of the order sought to be appealed against: "
        "3. The petition of appeal shall be accompanied by: - (i) an authenticated copy of the order appealed from; (ii) at least three spare sets of the petition and the papers filed with it; and (iii) a Bank draft for rupees fifty thousand or fifty percent of the amount whichever is less, required to be paid by the person intending to appeal, in terms of the order of the National Commission, drawn in favour of the Registrar, Supreme Court of India,payable at New Delhi."
    ),
    "39": (
        "39 [PART II-SEC. 3(i)] "
        "In suits instituted before the Court, Order XVII in the First Schedule to the Code with respect to adjournments shall, apply, "
        "4. The party to any suit or matter in which the evidence has been taken in shorthand, and the witness whose evidence has been taken, shall be entitled upon payment of the prescribed fee to be furnished with a certified copy of the handscript."
    ),
    "40": (
        "40 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "(2) All interlocutory and miscellaneous applications connected with a petition under article 32 of the Constitution, may be heard and decided by a Division Court of less than five Judges, and, during vacation, by the Vacation Judge sitting singly, notwithstanding that in the petition a substantial question of law as to the interpretation of the Constitution is raised."
    ),
    "41": (
        "41 [PART II-SEC. 3(i)] "
        "7. A petition for a direction, or order, or writ including writs in the nature of mandamus, prohibition, quo-warranto or certiorari shall set out the name and description of the petitioner, the nature of the fundamental right infringed, the relief sought and the grounds on which it is sought and shall be accompanied by an affidavit verifying the facts relied on and at least three copies of the petition and affidavit shall be lodged in the Registry. The petition shall also state whether the petitioner has moved the High Court concerned for similar relief and, if so, with what result."
    ),
    "42": (
        "42 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "ORDER XXXIX APPLICATIONS FOR TRANSFER OF CRIMINAL PROCEEDING UNDER SECTION 406 OF THE CRIMINAL PROCEDURE CODE, 1973 AND SECTION 11 OF THE TERRORIST AFFECTED AREAS (SPECIAL COURTS) ACT, 1984"
    ),
    "44": (
        "44 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "in accordance with the provisions of rules 12 to 15 of Order XIX and the First Schedule to the Rules, "
        "(7) At the hearing of the reference, except with the special permission of the Court, no party shall be allowed to advance any proposition or urge any ground not taken in the written briefs "
        "(8) No party to the Transferred Case shall be entitled to be heard by the Court unless he has previously lodged his written brief."
    ),
    "47": (
        "47 [PART II-SEC. 3(i)] "
        "ORDER XLV REFERENCE UNDER SECTION 257 OF THE INCOME TAX ACT, 1961 "
        "1. A reference under section 257 of the Income Tax Act, 1961, shall be forwarded to the Registrar of the Supreme Court."
    ),
    "48": (
        "48 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "(i) in the case of Presidential election, by twenty or more electors joined together as petitioners; "
        "(ii) in the case of Vice-Presidential election, by twenty or more electors joined together as petitioners."
    ),
    "50": (
        "50 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "28. ... on the application made within fourteen days of the publication of such notice in the Official Gazette by any other candidate or in the case of Presidential election, another twenty electors, and in the case of Vice-Presidential election another ten electors who might himself or themselves have been a petitioner or petitioners ... "
        "35. ... and any candidate or in the case of Presidential election, twenty electors, and in the case of Vice-Presidential election, ten electors who might have been a petitioner or petitioners may, within fourteen days after such publication, apply to be substituted"
    ),
    "51": (
        "51 [PART II-SEC. 3(i)] "
        "1. Curative Petitions shall be governed by Judgment of the Court dated 10th April, 2002 delivered in the case of 'Rupa Ashok Hurrah v. Ashok Hurrah and Ors.' in Writ Petition (C) No. 509 of 1997."
    ),
    "53": (
        "53 [PART II-SEC. 3(i)] "
        "21. Where an appeal is compromised prior to its being set down for hearing the fees to be allowed to advocate under item 1 of Part I of the Schedule II shall be half the amounts specified therein subject to the terms of the compromise."
    ),
    "55": (
        "55 [PART II-SEC. 3(i)] "
        "1. Every writ, summons, orders, warrant or other mandatory process shall bear the attestation of the Chief Justice, and shall be signed by the Registrar with the day and the year of signing, and shall be sealed with the seal of the Court."
    ),
    "56": (
        "56 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "4. The Court may, when the commission is not one for examination on interrogatories, order that the Commissioner shall have all the powers of a Court under Chapter X of the Indian Evidence Act, 1872 (1 of 1872), to decide question as to the admissibility of evidence and to disallow any question put to a witness. "
        "5. Except where the notice or process has been served through Registry, the party required to effect the service shall file an affidavit of service, along with such proof thereof as may be available stating the manner in which the service has been effected."
    ),
    "57": (
        "57 [PART II-SEC. 3(i)] "
        "6. Nothing in these rules shall be deemed to limit or otherwise affect the inherent powers of the Court to make such orders as may be necessary for the ends of justice or to prevent abuse of the process of the Court. "
        "7. At any time before or as soon after the commencement of arguments at the final hearing of a case as may be feasible, the Court will ascertain from the counsel of each party to be heard the time which the counsel's arguments on the matter are likely to take."
    ),
    "58": (
        "58 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "15. Affidavit of service, if any, filed under Rule 5, Order LIII of these Rules."
    ),
    "60": (
        "60 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "8. Each document shall have a heading which shall consist of the number of exhibit mark and the description of the document in the Index, without the date."
    ),
    "61": (
        "61 [PART II-SEC. 3(i)] "
        "Associate Advocate, if any Advocate-on-Record for instructing. "
        "6. Petitions in courts for review."
    ),
    "64": (
        "64 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "8. Petition of Appeal under Consumer Protection Act, 1986 5000/- "
        "12 Appeal under Section 116A of the Representation of the Peoples Act, 1951 20,000/-"
    ),
    "65": (
        "65 [PART II-SEC. 3(i)] "
        "For the purpose of this Schedule - 1. Matter disposed of after hearing the Caveator shall be treated to have reached \"after notice\" stage."
    ),
    "67": (
        "67 [PART II-SEC. 3(i)] "
        "2811 Matters relating to Securitisation and Reconstruction of Financial Assets and Reinforcement of Security Interest Act, 2002."
    ),
    "76": (
        "76 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "NO. 10 Certificate to the Advocate appointed at the cost of the State [S.C.R., Order XX Rule 16 and Order XXII Rule 7(3)]"
    ),
    "77": (
        "77 [PART II-SEC. 3(i)] "
        "NO. 11 Notice to Respondent of Lodging of Appeal (S.C.R., Order XX Rule 5) "
        "dated the .................. (here give number of Case in High Court, or Judicial Commissioner's Court)"
    ),
    "93": (
        "93 [PART II-SEC. 3(i)] "
        "NO.28 IN THE SUPREME COURT OF INDIA [S.C.R., Order XXI Rule 3(1) (a)] CIVIL APPELLATE JURISDICTION SPECIAL LEAVE PETITION (Under Article 136 of the Constitution of India) S.L.P. (Civil) No. ..................... of ...................."
    ),
    "94": (
        "94 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "2. QUESTIONS OF LAW : The following questions of the law arise for consideration by this Hon'ble Court :"
    ),
    "95": (
        "95 [PART II-SEC. 3(i)] "
        "NO. 29 Application for Issue of Certified copy/Unauthenticated \"Copy\" IN THE SUPREME COURT OF INDIA ( S.C.R., Order XIII, Rule 3 ) Copy Application No.________ of _____ 201"
    ),
    "96": (
        "96 THE GAZETTE OF INDIA: EXTRAORDINARY [PART II-SEC. 3(i)] "
        "No. 30 Appearance Slip Note : Court Master shall ensure to record appearance in the Record of Proceedings only of Senior Advocate/AOR/Advocate who are physically present and arguing in the Court at the time of hearing of the matter and one Advocate/AOR each for assistance in Court to such arguing Senior Advocate/AOR/Advocate, as the case may be."
    ),
    "106": (
        "F.No.122/Judl.2014 Dated: August 19, 2014 CIRCULAR "
        "1. The provisions of Order XV (Petitions Generally) of the Supreme Court Rules, 2013 as regards size of the paper to be used for filing the petition shall continue to be governed as per the Supreme Court Rules, 1966, until further orders. "
        "2. The Note appended to Form 30, Fourth Schedule, Supreme Court Rules, 2013 shall be read as under until further orders: "
        "\"Note: Court Master shall ensure to record appearance in the Record of Proceedings of all the Senior Advocate (s)/AOR/Advocate(s) who are physically present and appearing in the Court at the time of hearing, duly recognized by the AOR.\""
    ),
}

verified_pages = {}
for pnum in list(range(1, 97)) + [106, 107, 108, 109]:
    key = str(pnum)
    verified_pages[key] = {
        "raw_ocr": raw_scr["pages"][key],
        "verified_text": VERIFIED_OVERRIDES.get(key, raw_scr["pages"][key]),
        "mode": "born_digital" if pnum >= 107 else ("scanned_visual" if key in VERIFIED_OVERRIDES else "raw_ocr"),
    }

(ROOT / 'corpus' / 'scr_2013_verified_pages.json').write_text(
    json.dumps(verified_pages, indent=2, ensure_ascii=False), encoding='utf-8'
)

# Canonical verbatim facts table linked to Lean 4 and Report
FACTS = [
    # SC-01 (T1): Order VIII Rule 9(3) self-referential loop
    {
        "id": "F_SC01_R9_3",
        "finding": "SC-01",
        "tier": "T1",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 14,
        "printedPage": 14,
        "provision": "Order VIII, Rule 9(3)",
        "quote": "When a declaration has been recorded under sub-rule (2) and if that relates to a matter pending before the Court the procedure prescribed by sub-rule (3) shall be followed;",
    },
    # SC-02 (T1): Order XLVI Rules 7(ii), 28, 35 Vice-Presidential elector count 20 vs 10
    {
        "id": "F_SC02_R7_II",
        "finding": "SC-02",
        "tier": "T1",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 48,
        "printedPage": 48,
        "provision": "Order XLVI, Rule 7(ii)",
        "quote": "(ii) in the case of Vice-Presidential election, by twenty or more electors joined together as petitioners.",
    },
    {
        "id": "F_SC02_R28",
        "finding": "SC-02",
        "tier": "T1",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 50,
        "printedPage": 50,
        "provision": "Order XLVI, Rule 28",
        "quote": "in the case of Presidential election, another twenty electors, and in the case of Vice-Presidential election another ten electors",
    },
    {
        "id": "F_SC02_R35",
        "finding": "SC-02",
        "tier": "T1",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 50,
        "printedPage": 50,
        "provision": "Order XLVI, Rule 35",
        "quote": "in the case of Presidential election, twenty electors, and in the case of Vice-Presidential election, ten electors",
    },
    # SC-03 (T1): Order XI Rule 7 vs Order XXXVIII Rule 1(2) & Art. 145(3)
    {
        "id": "F_SC03_O11_R7",
        "finding": "SC-03",
        "tier": "T1",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 16,
        "printedPage": 16,
        "provision": "Order XI, Rule 7",
        "quote": "Any interlocutory or miscellaneous application, notwithstanding that it is made in an appeal or other proceeding in which a substantial question of law as to the interpretation of the Constitution is raised, may be heard and decided by a Bench of not less than five Judges.",
    },
    {
        "id": "F_SC03_O38_R1_2",
        "finding": "SC-03",
        "tier": "T1",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 40,
        "printedPage": 40,
        "provision": "Order XXXVIII, Rule 1(2)",
        "quote": "may be heard and decided by a Division Court of less than five Judges, and, during vacation, by the Vacation Judge sitting singly, notwithstanding that in the petition a substantial question of law as to the interpretation of the Constitution is raised.",
    },
    {
        "id": "F_SC03_COI_145_3",
        "finding": "SC-03",
        "tier": "T1",
        "sourceFile": "statutes/constitution_india.pdf",
        "mode": "born_digital",
        "pdfPage": 97,
        "printedPage": 66,
        "provision": "Constitution of India, Article 145(3)",
        "quote": "of Judges who are to sit for the purpose of deciding any case involving a substantial question of law as to the interpretation of this Constitution or for the purpose of hearing any reference under article 143 shall be five:",
    },
    # SC-04 (T2): Order XVIII Rules 8, 9, 10, 11, 12
    {
        "id": "F_SC04_O18_R8",
        "finding": "SC-04",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 21,
        "printedPage": 21,
        "provision": "Order XVIII, Rule 8",
        "quote": "Where the appellant succeeds in the appeal, the Registrar shall calculate the amount of Court-fees",
    },
    {
        "id": "F_SC04_O18_R11",
        "finding": "SC-04",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 22,
        "printedPage": 22,
        "provision": "Order XVIII, Rule 11(1)",
        "quote": "direct the engagement of an Advocate from panel of Supreme Court Legal Services Committee or at the cost of the State.",
    },
    {
        "id": "F_SC04_O18_R12",
        "finding": "SC-04",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 22,
        "printedPage": 22,
        "provision": "Order XVIII, Rule 12",
        "quote": "All matters arising between the Central Government and any party to the appeal under the three preceding rules shall be deemed to be questions arising between the parties to the appeal.",
    },
    # SC-05 (T2): Order XIX Rule 23 cites rule 15 or rule 16 instead of 14 or 15
    {
        "id": "F_SC05_O19_R14",
        "finding": "SC-05",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 24,
        "printedPage": 24,
        "provision": "Order XIX, Rule 14",
        "quote": "Where the respondent objects to the inclusion of a document on the ground that it is not necessary or is irrelevant",
    },
    {
        "id": "F_SC05_O19_R16",
        "finding": "SC-05",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 24,
        "printedPage": 24,
        "provision": "Order XIX, Rule 16",
        "quote": "As soon as the index of the records is settled, the Registrar concerned shall cause an estimate of the costs of the preparation of the record to be prepared",
    },
    {
        "id": "F_SC05_O19_R23",
        "finding": "SC-05",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 25,
        "printedPage": 25,
        "provision": "Order XIX, Rule 23",
        "quote": "any document objected to by one party in accordance with rule 15 or rule 16, shall, if such document is found, on taxation of costs, to be unnecessary or irrelevant",
    },
    # SC-06 (T2): G.S.R. 670(E) four unexecutable/mismatched amendment targets
    {
        "id": "F_SC06_GSR670_5B",
        "finding": "SC-06",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "born_digital",
        "pdfPage": 108,
        "printedPage": 2,
        "provision": "G.S.R. 670(E), Item 5(b)",
        "quote": "in rule 11, in sub-rule (1), for the words “The record,”, the words “The record, if specifically ordered by the Court,” shall be substituted;",
    },
    {
        "id": "F_SC06_O19_R11_1",
        "finding": "SC-06",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 24,
        "printedPage": 24,
        "provision": "Order XIX, Rule 11(1)",
        "quote": "The record shall be printed in accordance with the rules contained in the First Schedule to these rules",
    },
    {
        "id": "F_SC06_GSR670_5D",
        "finding": "SC-06",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "born_digital",
        "pdfPage": 108,
        "printedPage": 2,
        "provision": "G.S.R. 670(E), Item 5(d)",
        "quote": "in rule 32, in sub-rule (1), after the words “authenticaton of the record,”, the words “if requisitioned by the Court,” shall be inserted.",
    },
    {
        "id": "F_SC06_O19_R32_1",
        "finding": "SC-06",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 26,
        "printedPage": 26,
        "provision": "Order XIX, Rule 32(1)",
        "quote": "Within forty-five days of the service on him of the notice of authentication of the record",
    },
    {
        "id": "F_SC06_GSR670_7A",
        "finding": "SC-06",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "born_digital",
        "pdfPage": 108,
        "printedPage": 2,
        "provision": "G.S.R. 670(E), Item 7(a)",
        "quote": "in rule 3, in sub-rule (1), in clause (d), in sub-clause (iii), for the words “the relevant provisions of the State or Local Statutes, Ordinances”, the words “relevant provisions of the State Acts, and Ordinances” shall be substituted;",
    },
    {
        "id": "F_SC06_O21_R3",
        "finding": "SC-06",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 30,
        "printedPage": 30,
        "provision": "Order XXI, Rule 3(1)(d)(iii)",
        "quote": "The English version of the relevant provisions of the Constitution, statutes, ordinances, rules, regulations, bye laws, orders, etc. referred to in the impugned judgment or order shall be filed as Appendix to the Special Leave Petition.",
    },
    {
        "id": "F_SC06_GSR670_11",
        "finding": "SC-06",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "born_digital",
        "pdfPage": 109,
        "printedPage": 3,
        "provision": "G.S.R. 670(E), Item 11",
        "quote": "In the said rules, in Third Schedule, in Part II, Explanatory Note 1 shall be omitted.",
    },
    {
        "id": "F_SC06_SCH3_P65",
        "finding": "SC-06",
        "tier": "T2",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 65,
        "printedPage": 65,
        "provision": "Third Schedule, Part II end",
        "quote": "For the purpose of this Schedule - 1. Matter disposed of after hearing the Caveator shall be treated to have reached \"after notice\" stage.",
    },
    # SC-07 (T3): G.S.R. 670(E) Items 4, 6, 8, 9, 10 broken splices
    {
        "id": "F_SC07_GSR670_4",
        "finding": "SC-07",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "born_digital",
        "pdfPage": 108,
        "printedPage": 2,
        "provision": "G.S.R. 670(E), Item 4",
        "quote": "In the said rules, in Order XIII in rule 3, after the words “an advocate-on-record”, the words “or an advocate who argued the matter or an advocate authorized by the Advocates-On-Records in the case” shall be substituted.",
    },
    {
        "id": "F_SC07_GSR670_6",
        "finding": "SC-07",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "born_digital",
        "pdfPage": 108,
        "printedPage": 2,
        "provision": "G.S.R. 670(E), Item 6",
        "quote": "The Registrar shall call the original record of the case, including the record of the Courts below, in the criminal appeals involving sentence of life imprisonment of death penalty:",
    },
    {
        "id": "F_SC07_GSR670_10",
        "finding": "SC-07",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "born_digital",
        "pdfPage": 109,
        "printedPage": 3,
        "provision": "G.S.R. 670(E), Item 10",
        "quote": "after the words “verifying the facts relied on and”, the words “initially only the spare set of the petition and of the accompanying papers” shall be inserted;",
    },
    # SC-08 (T1/T3): Order XXIV & Consumer Protection Act 2019 s. 67 conflict
    {
        "id": "F_SC08_O24_R3",
        "finding": "SC-08",
        "tier": "T1",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 35,
        "printedPage": 35,
        "provision": "Order XXIV, Rule 3(iii)",
        "quote": "a Bank draft for rupees fifty thousand or fifty percent of the amount whichever is less, required to be paid by the person intending to appeal, in terms of the order of the National Commission",
    },
    {
        "id": "F_SC08_CPA2019_67",
        "finding": "SC-08",
        "tier": "T1",
        "sourceFile": "statutes/consumer_protection_2019_egazette.pdf",
        "mode": "born_digital",
        "pdfPage": 27,
        "printedPage": 27,
        "provision": "Consumer Protection Act, 2019, s. 67",
        "quote": "unless that person has deposited fifty per cent. of that amount in the manner as may be prescribed.",
    },
    {
        "id": "F_SC08_CPA2019_107",
        "finding": "SC-08",
        "tier": "T3",
        "sourceFile": "statutes/consumer_protection_2019_egazette.pdf",
        "mode": "born_digital",
        "pdfPage": 38,
        "printedPage": 38,
        "provision": "Consumer Protection Act, 2019, s. 107(1)",
        "quote": "107. (1) The Consumer Protection Act, 1986 is hereby repealed.",
    },
    # SC-09 (T3): Repealed CrPC 1973 & Evidence Act 1872 citations
    {
        "id": "F_SC09_O1_R2_E",
        "finding": "SC-09",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 2,
        "printedPage": 2,
        "provision": "Order I, Rule 2(1)(e)",
        "quote": "'Code' means the Code of Civil Procedure, 1908 (5 of 1908) or the Code of Criminal Procedure, 1973 (2 of 1974), as the case may be;",
    },
    {
        "id": "F_SC09_BNSS_531",
        "finding": "SC-09",
        "tier": "T3",
        "sourceFile": "statutes/bnss_2023_egazette.pdf",
        "mode": "born_digital",
        "pdfPage": 195,
        "printedPage": 195,
        "provision": "BNSS, 2023, s. 531(1)",
        "quote": "531. (1) The Code of Criminal Procedure, 1973 is hereby repealed.",
    },
    {
        "id": "F_SC09_O54_R4",
        "finding": "SC-09",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 56,
        "printedPage": 56,
        "provision": "Order LIV, Rule 4",
        "quote": "have all the powers of a Court under Chapter X of the Indian Evidence Act, 1872 (1 of 1872)",
    },
    {
        "id": "F_SC09_BSA_170",
        "finding": "SC-09",
        "tier": "T3",
        "sourceFile": "statutes/bsa_2023_egazette.pdf",
        "mode": "born_digital",
        "pdfPage": 42,
        "printedPage": 42,
        "provision": "BSA, 2023, s. 170(1)",
        "quote": "170. (1) The Indian Evidence Act, 1872 is hereby repealed.",
    },
    # SC-10 (T3): Order XLV & GSR 240(E) repealed Income-tax Act 1961 & MRTP/Forward Contracts
    {
        "id": "F_SC10_O45_R1",
        "finding": "SC-10",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 47,
        "printedPage": 47,
        "provision": "Order XLV, Rule 1",
        "quote": "A reference under section 257 of the Income Tax Act, 1961, shall be forwarded to the Registrar of the Supreme Court.",
    },
    {
        "id": "F_SC10_IT2025_536",
        "finding": "SC-10",
        "tier": "T3",
        "sourceFile": "statutes/income_tax_2025_egazette.pdf",
        "mode": "born_digital",
        "pdfPage": 376,
        "printedPage": 376,
        "provision": "Income-tax Act, 2025, s. 536(1)",
        "quote": "536. (1) The Income-tax Act, 1961 is hereby repealed.",
    },
    {
        "id": "F_SC10_GSR240_1201",
        "finding": "SC-10",
        "tier": "T3",
        "sourceFile": "gazettes/amdt_2025_04_21_gsr240E.pdf",
        "mode": "born_digital",
        "pdfPage": 2,
        "printedPage": 2,
        "provision": "G.S.R. 240(E), Third Schedule Part IV, 1201",
        "quote": "COMPETITION LAWS/MRTP",
    },
    {
        "id": "F_SC10_GSR240_2407",
        "finding": "SC-10",
        "tier": "T3",
        "sourceFile": "gazettes/amdt_2025_04_21_gsr240E.pdf",
        "mode": "born_digital",
        "pdfPage": 3,
        "printedPage": 3,
        "provision": "G.S.R. 240(E), Third Schedule Part IV, 2407",
        "quote": "ent ertainment tax, terminal tax, octroi, toll tax, professional tax, Gold Control Act, Hotel Receipts Tax Act",
    },
    # SC-11 (T2/T3): Forms 28, 29, 30 & Circular 19.08.2014
    {
        "id": "F_SC11_FORM29",
        "finding": "SC-11",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 95,
        "printedPage": 95,
        "provision": "Fourth Schedule, Form No. 29",
        "quote": "Copy Application No.________ of _____ 201",
    },
    {
        "id": "F_SC11_FORM30",
        "finding": "SC-11",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 96,
        "printedPage": 96,
        "provision": "Fourth Schedule, Form No. 30",
        "quote": "record appearance in the Record of Proceedings only of Senior Advocate/AOR/Advocate who are physically present and arguing",
    },
    {
        "id": "F_SC11_CIRC_106",
        "finding": "SC-11",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 106,
        "printedPage": 1,
        "provision": "Circular dt. 19.08.2014",
        "quote": "2. The Note appended to Form 30, Fourth Schedule, Supreme Court Rules, 2013 shall be read as under until further orders:",
    },
    # SC-12 (T1/T3/T4): 2025 Duplicate Short Titles, Omitted Footnote, GSR 688(E) defects
    {
        "id": "F_SC12_GSR163_TITLE",
        "finding": "SC-12",
        "tier": "T1",
        "sourceFile": "gazettes/amdt_2025_03_07_gsr163E.pdf",
        "mode": "born_digital",
        "pdfPage": 1,
        "printedPage": 1,
        "provision": "G.S.R. 163(E), r. 1(1)",
        "quote": "These rules may be called the Supreme Court (Amendment) Rules, 2025.",
    },
    {
        "id": "F_SC12_GSR240_TITLE",
        "finding": "SC-12",
        "tier": "T1",
        "sourceFile": "gazettes/amdt_2025_04_21_gsr240E.pdf",
        "mode": "born_digital",
        "pdfPage": 1,
        "printedPage": 1,
        "provision": "G.S.R. 240(E), r. 1(1)",
        "quote": "These rules may be called the Supreme Court (Amendment) Rules, 2025.",
    },
    {
        "id": "F_SC12_GSR385_TITLE",
        "finding": "SC-12",
        "tier": "T1",
        "sourceFile": "gazettes/amdt_2025_06_14_gsr385E.pdf",
        "mode": "born_digital",
        "pdfPage": 1,
        "printedPage": 1,
        "provision": "G.S.R. 385(E), r. 1(1)",
        "quote": "These rules may be called the Supreme Court (Amendment) Rules, 2025.",
    },
    {
        "id": "F_SC12_GSR385_NOTE",
        "finding": "SC-12",
        "tier": "T3",
        "sourceFile": "gazettes/amdt_2025_06_14_gsr385E.pdf",
        "mode": "born_digital",
        "pdfPage": 2,
        "printedPage": 2,
        "provision": "G.S.R. 385(E), Footnote",
        "quote": "G.S.R. 457(E), dated the 16th July, 2024, G.S.R. 688(E), dated the 5th November, 2024 and G.S.R. 163 (E), dated the 7th March, 2025.",
    },
    {
        "id": "F_SC12_GSR688_ON",
        "finding": "SC-12",
        "tier": "T3",
        "sourceFile": "gazettes/amdt_2024_11_05_gsr688E.pdf",
        "mode": "born_digital",
        "pdfPage": 1,
        "printedPage": 1,
        "provision": "G.S.R. 688(E), r. 1(2)",
        "quote": "They shall come into force from the date of their publication on the Official Gazette.",
    },
    {
        "id": "F_SC12_GSR688_R6",
        "finding": "SC-12",
        "tier": "T3",
        "sourceFile": "gazettes/amdt_2024_11_05_gsr688E.pdf",
        "mode": "born_digital",
        "pdfPage": 2,
        "printedPage": 2,
        "provision": "G.S.R. 688(E), Item 4",
        "quote": "In Order VI of said rules, in rule 6,for rule 6, (a) in the opening paragraph, for the words “During the vacation, the Vacation Judge”, the words “During the partial Court Working days, the Judge”, shall be substituted;",
    },
    # SC-13 (T3): Headline misprints
    {
        "id": "F_SC13_HANDSCRIPT",
        "finding": "SC-13",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 39,
        "printedPage": 39,
        "provision": "Order XXXIV, Rule 4",
        "quote": "entitled upon payment of the prescribed fee to be furnished with a certified copy of the handscript.",
    },
    {
        "id": "F_SC13_HURRAH",
        "finding": "SC-13",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 51,
        "printedPage": 51,
        "provision": "Order XLVIII, Rule 1",
        "quote": "delivered in the case of 'Rupa Ashok Hurrah v. Ashok Hurrah and Ors.' in Writ Petition (C) No. 509 of 1997.",
    },
    {
        "id": "F_SC13_ORDERS",
        "finding": "SC-13",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 55,
        "printedPage": 55,
        "provision": "Order LII, Rule 1",
        "quote": "Every writ, summons, orders, warrant or other mandatory process shall bear the attestation of the Chief Justice",
    },
    {
        "id": "F_SC13_PEOPLES",
        "finding": "SC-13",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 64,
        "printedPage": 64,
        "provision": "Third Schedule, Part II, Entry 12",
        "quote": "Appeal under Section 116A of the Representation of the Peoples Act, 1951",
    },
    {
        "id": "F_SC13_REINFORCE",
        "finding": "SC-13",
        "tier": "T3",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 67,
        "printedPage": 67,
        "provision": "Third Schedule, Part IV, 2811 (2014)",
        "quote": "Matters relating to Securitisation and Reconstruction of Financial Assets and Reinforcement of Security Interest Act, 2002.",
    },
    # NF-02, NF-03, NF-04, NF-07 Verified Non-Findings
    {
        "id": "F_NF02_O3_90",
        "finding": "NF-02",
        "tier": "Sound",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 4,
        "printedPage": 4,
        "provision": "Order III, Rule 8(vii) proviso",
        "quote": "If the defects are not removed till 90 days from the date of communication of the defects, the matter shall be listed with Office Report on default before the Judge in Chambers for appropriate orders.",
    },
    {
        "id": "F_NF02_O5_60A",
        "finding": "NF-02",
        "tier": "Sound",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 9,
        "printedPage": 9,
        "provision": "Order V, Rule 1(20)",
        "quote": "Application for condonation of delay in re-filing, provided the delay does not exceed 60 days from the date of notifying the defects.",
    },
    {
        "id": "F_NF02_O5_60B",
        "finding": "NF-02",
        "tier": "Sound",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 10,
        "printedPage": 10,
        "provision": "Order V, Rule 2(32)",
        "quote": "Application for condonation of delay in re-filing where the delay exceeds 60 days from the date of notifying the defects.",
    },
    {
        "id": "F_NF03_O18_R10",
        "finding": "NF-03",
        "tier": "Sound",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 22,
        "printedPage": 22,
        "provision": "Order XVIII, Rule 10",
        "quote": "The Central Government shall have the right at any time to apply to the Court to make an order for the payment of Court-fees under rule 8 or rule 9.",
    },
    {
        "id": "F_NF04_O19_R36",
        "finding": "NF-04",
        "tier": "Sound",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "born_digital",
        "pdfPage": 108,
        "printedPage": 2,
        "provision": "G.S.R. 670(E), Item 5(e)",
        "quote": "subject to the provision of rule 1(30) of Order V of the rules.",
    },
    {
        "id": "F_NF07_O56_15",
        "finding": "NF-07",
        "tier": "Sound",
        "sourceFile": "scr/scr_2013_sci_20240116.pdf",
        "mode": "scanned_visual",
        "pdfPage": 58,
        "printedPage": 58,
        "provision": "Order LVI, Part I, Item 15",
        "quote": "15. Affidavit of service, if any, filed under Rule 5, Order LIII of these Rules.",
    },
]

# Verify exact page numbers for born-digital statute PDFs dynamically right now so we never guess a page number!
stat_dir = ROOT / 'sources' / 'statutes'
for f in FACTS:
    if f['sourceFile'].startswith('statutes/'):
        pdf_path = ROOT / 'sources' / f['sourceFile']
        txt = subprocess.check_output(['pdftotext', str(pdf_path), '-']).decode('utf-8', 'replace')
        pages = txt.split('\x0c')
        qnorm = re.sub(r'\s+', ' ', f['quote']).strip()
        found_page = None
        for idx, p in enumerate(pages, 1):
            if qnorm in re.sub(r'\s+', ' ', p):
                found_page = idx
                break
        if found_page is None:
            print("WARNING NOT FOUND:", f['id'], f['sourceFile'], qnorm[:60])
        else:
            f['pdfPage'] = found_page
            # Extract printed page if visible at top/bottom, else keep pdfPage
            m_pg = re.search(r'(?:^|\n)\s*(\d{1,3})\s*(?:\n|$)', pages[found_page-1])
            f['printedPage'] = int(m_pg.group(1)) if m_pg else found_page
            print(f"Located {f['id']} -> {f['sourceFile']} PDF p.{found_page} (printed {f['printedPage']})")

(ROOT / 'audit' / 'facts.json').write_text(json.dumps(FACTS, indent=2, ensure_ascii=False), encoding='utf-8')
print("Total canonical facts:", len(FACTS))
