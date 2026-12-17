# Comprehensive Line-by-Line Language, Grammatical & Structural Review

**Sole Author:** Suyash Verma  
**Date:** 17 December 2026 (IST)  
**Scope:** Complete page-by-page, line-by-line review of the main **Supreme Court Rules, 2013** (G.S.R. 368(E), PDF pp. 1–96; Circular dt. 19.08.2014, p. 106; G.S.R. 670(E), pp. 107–109) together with all five subsequent amending Gazette notifications (2024–2025). Pages 97–105 (Advocates-on-Record Examination Regulations and Contempt Rules, 1975) are strictly excluded.

Every entry below was verified directly on the rendered PNG page images (`corpus/page_images/page-XXX.png`) or in the born-digital Gazette PDFs (`sources/gazettes/*.pdf`).

---

## 1. Direct Rule Contradictions & Substantive Textual Omissions

| ID | Provision & PDF Page | Verbatim Text / Issue | Nature & Impact |
|---|---|---|---|
| L-01 | **Order VIII, r. 9(3)** (p. 14) | `if that relates to a matter pending before the Court the procedure prescribed by sub-rule (3) shall be followed;` | **Self-referential circular citation** (also **SC-01**, T2): `r. 9(3)` prescribes no pending-matter procedure and points to itself instead of `r. 8(4)` / Third Schedule Part II cl. 4. |
| L-02 | **Order XLVI, r. 7(ii)** (p. 48) vs. **rr. 28, 35** (p. 50) | r. 7(ii): `in the case of Vice-Presidential election, by twenty or more electors` vs. rr. 28 & 35: `in the case of Vice-Presidential election another ten electors` | **Direct internal contradiction** (also **SC-02**, T1): `20` vs `10` electors for Vice-Presidential election petitions; `10` matches s. 14A(1)(b) of the 1952 Act. |
| L-03 | **Order XI, r. 7** (p. 16) | `notwithstanding that it is made in an appeal or other proceeding in which a substantial question of law as to the interpretation of the Constitution is raised, may be heard and decided by a Bench of not less than five Judges.` | **Inverted bench-strength condition** (also **SC-03**, T1): `not less than five Judges` negates the `notwithstanding` concession (contrast `less than five Judges` in Order XXXVIII r. 1(2)). |
| L-04 | **Order XIX, r. 8(ii)** (p. 23 + G.S.R. 670(E) item 5(a), p. 108) | Principal text: `unless otherwise ordered by the Court transmit to the Court` + 2019 substitution of `transmit to the Court` → `if specifically ordered by the Court, transmit to the Court` | **Self-contradictory double condition** on splicing: `"unless otherwise ordered by the Court if specifically ordered by the Court, transmit to the Court"`. |
| L-05 | **Order XXXVIII, r. 7** (p. 41 + G.S.R. 670(E) item 10, p. 109) | Inserts `"initially only the spare set of the petition and of the accompanying papers"` before `"at least three copies of the petition and affidavit shall be lodged in the Registry"` | **Self-contradictory & ungrammatical splice** (**SC-07**): retains `"at least three copies"` alongside `"initially only the spare set"`. |
| L-06 | **Order VI, r. 6** & **Order XXXVIII, r. 1** (G.S.R. 688(E) items 4–5) vs. **Order II, rr. 3 & 6** | Order VI r. 6: `During the partial Court Working days, the Judge...`; Order XXXVIII r. 1: `during partial Court working days, by the Judge sitting singly` | **Holiday-coverage asymmetry (T4)**: G.S.R. 688(E) replaced `"vacation"` with `"partial Court working days"` without adding `"or holidays"` in Order VI r. 6 and Order XXXVIII r. 1, unlike Order II rr. 3 and 6. |
| L-07 | **Order XXIV, r. 3(iii)** (p. 35) vs. **Consumer Protection Act, 2019, s. 67** | `rupees fifty thousand or fifty percent of the amount whichever is less` | **Direct statutory conflict** (**SC-08**): s. 67 second proviso of the 2019 Act requires `fifty per cent.` with no Rs. 50,000 cap. |

---

## 2. Mistaken Cross-References, Off-by-One Ranges & Form Template Errors

| ID | Provision & PDF Page | Verbatim Text / Issue | Intended Reference / Correction |
|---|---|---|---|
| L-08 | **Order XVIII, r. 12** (p. 22) | `under the three preceding rules` | Resolves to Rules 9, 10, and **11** (Legal Aid Advocate fees), excluding Rule 8 (Court-fee recovery on success). Should be `rules 8, 9 and 10` (**SC-04**, T2). |
| L-09 | **Order XIX, r. 23** (p. 25) | `objected to by one party in accordance with rule 15 or rule 16` | **Off-by-one**: Document objections are in **rules 14 and 15**; Rule 16 is cost deposit (**SC-05**, T2). |
| L-10 | **G.S.R. 670(E) item 7(a)** (p. 108 → Order XXI r. 3(1)(d)(iii), p. 30) | Seeks `"the relevant provisions of the State or Local Statutes, Ordinances"` | String does not exist on p. 30 (`"the relevant provisions of the Constitution, statutes, ordinances..."`) (**SC-06**, T2). |
| L-11 | **G.S.R. 670(E) items 5(b), 5(d), 11** (pp. 108–109) | Searches `"The record,"` (r. 11(1) has no comma), `"authenticaton"` (r. 32(1) has `authentication`), and `"Explanatory Note 1"` (Third Schedule Part II has `"For the purpose of this Schedule - 1."`) | Three further mismatched amendment targets (**SC-06**, T2). |
| L-12 | **Order XL, r. 7(7)** (p. 44) | `At the hearing of the reference, except with the special permission of the Court` | Copy-paste from Article 143 Reference inside **Order XL (Transferred Cases)**; sub-rule (8) below correctly says `Transferred Case`. |
| L-13 | **Order XXII, r. 5** (p. 33) | `the petition of appeal shall state ... the petition of appeal shall not be accepted ... Where the petition of appeal is accompanied...` (×3) | Copy-paste from Order XX r. 3 into **Order XXII (Criminal SLPs)**; should read `petition for special leave to appeal`. |
| L-14 | **Form No. 29** (p. 95) | `Copy Application No. _____ of _____ 201` | Hardcoded `201` decade prefix (outdated since 2020). |
| L-15 | **Form No. 28** (pp. 93–94) | Hardcoded `CIVIL APPELLATE JURISDICTION` / `S.L.P. (Civil) No.` and `2. QUESTIONS OF LAW: The following questions of the law...` | Order XXII r. 2(1) applies Form 28 to Criminal SLPs as well; needs `[CIVIL / CRIMINAL]` option and fix `questions of law`. |
| L-16 | **Form No. 11** (p. 77) | `dated the ............ (here give number of Case in High Court, or Judicial Commissioner's Court)` | Misplaced `(here give number of Case...)` instruction after `dated the` and obsolete `Judicial Commissioner's Court`. |
| L-17 | **Form No. 10** (p. 76) & **Forms 25–27, 30** (pp. 90–92, 96) | Form 10 cites only `Order XX Rule 16 and Order XXII Rule 7(3)` (omitting `Order XVIII Rule 11(2)`) and hardcodes `Shri`; Forms 25–27, 30 lack `(S.C.R., Order ...)` headers; Form 26 restricts `made in Civil Misc. Petition No.`. | Align prescribing headers and broaden Form 10 (`Shri/Smt./Ms.`, Order XVIII r. 11(2)) and Form 26 (`Civil/Criminal Misc. Petition / Case`). |

---

## 3. Grammatical, Syntactical, Punctuation & Typographical Slips

- **G.S.R. 367(E) (p. 1):** `the19th day of August, 2014` (merged word in print).
- **Order II, r. 5 (p. 3):** `The Court shall not ordinarily, sit on Saturdays` (stray comma after `ordinarily`).
- **Order III, r. 8(i) (p. 4):** `or to be represented after such requisition as the Registrar is empowered to make in relation thereto has been complied with;` (`represented` for `re-presented`, and `is empowered ... has been`).
- **Order IV, r. 1(c) proviso (p. 4) & passim (pp. 30, 31, 46, 55, 94):** `alongwith` printed as one word; **r. 10 Explanation (c) (p. 7):** `signed by the advocate-on-record of actual appearances in the Court` (`of` instead of `showing`/`for`).
- **Order V, r. 1(24) (p. 9):** `subject to directions otherwise by the Court.` (awkward phrasing); **r. 2(35) (p. 10):** `if accused do (es) not surrender, the matter be placed` (missing `shall` before `be placed`).
- **Order VIII, r. 2(b) (p. 13):** `certified to be true translation` (missing `a`); **r. 6(3) (p. 14):** `twenty eight days` (unhyphenated vs `twenty-eight days` elsewhere); **r. 8(2) (p. 14):** `Union Territory of Delhi` (vs `State of Delhi` in Order IX r. 6, p. 15).
- **Order XI, r. 2 (p. 16):** `hardship,the` (missing space).
- **Order XIII, r. 3 (`G.S.R. 670(E)` item 4, p. 108):** `after the words ... shall be substituted` + `Advocates-On-Records` (plural `Records`).
- **Order XIV, rr. 3–4 (p. 18):** `lodgement schedule` immediately followed by `lodgment schedule` in the next sentence.
- **Order XV, r. 1(2) (p. 19):** `Where respondent appears` (missing `the`).
- **Order XVIII, r. 1(b) (p. 21):** `for the cost of respondent` (missing `the`).
- **Order XIX, r. 12(1) (p. 24):** printed `12. (i)` instead of `12. (1)` before `(2)`; **r. 11(2) (p. 24):** `Court appealed from of of the English transcript` (duplicated preposition `of of`, confirmed directly on `page-024.png`).
- **Order XX, r. 5(3) (`G.S.R. 670(E)` item 6, p. 108):** `sentence of life imprisonment of death penalty` (`of` instead of `or`).
- **Order XXII, r. 9 (p. 34):** `time,say,` (missing space).
- **Order XXIII, r. 1 (p. 34):** `communicated to aggrieved person` (missing `the`); **r. 3 (p. 34):** `demy-foolscape size,or` (`foolscape` misspelling + missing space); **G.S.R. 670(E) item 8 (p. 108):** omits `(a)` before `(b)`.
- **Order XXIV, r. 3(iii) (p. 35):** `India,payable` (missing space); **G.S.R. 670(E) item 9 (p. 108):** ends `complete in all respects,".`.
- **Order XXVI, r. 12 (p. 37):** `without the leave to the Court` (`to` instead of `of`).
- **Order XXXIII (p. 39):** `shall, apply` (stray comma between auxiliary and verb).
- **Order XXXIV, r. 4 (p. 39):** `certified copy of the handscript.` (`handscript` instead of `transcript`).
- **Order XLIII, r. 1 (p. 45):** `of reference from the President ... or from Governor` (missing `a` and `the`).
- **Order XLVIII, r. 1 (p. 51):** `'Rupa Ashok Hurrah v. Ashok Hurrah and Ors.'` (misspells `Hurra` as `Hurrah`); **r. 2(2):** `certificate of the Senior Advocate`; **r. 3:** `within reasonable time`.
- **Order L, r. 17 (p. 53):** `under article 143 and 317(1)` (`article` singular); **r. 21 (p. 53):** `the Schedule II` (vs `Second Schedule` in r. 22).
- **Order LII, r. 1 (p. 55):** `Every writ, summons, orders, warrant` (`orders` plural).
- **Order LIII, r. 3 (p. 56):** `or acknowledge the service of, notice` (stray comma) and `registered /Speed Post A.D.`.
- **G.S.R. 457(E) (16.07.2024):** `(2) 2. They shall come into force...` (merged sub-rule `(2)` and rule `2.` labels) and lowercase `in order II`.
- **G.S.R. 688(E) (05.11.2024):** r. 1(2): `publication on the Official Gazette` (`on` instead of `in`); item 4: `in rule 6,for rule 6,`; `partial Court Working days` (capital `W`).
- **G.S.R. 385(E) (14.06.2025):** Order II r. 1 prints stray comma `offices of the Court, shall, subject...`; r. 3 ends `as the Chief Justice may direct".` (period before final period omitted).

---

## 4. Schedules, Tables & Gazette Footnote Apparatus Audit

1. **First Schedule, item 8 (p. 60):** `the number of exhibit mark` (`of` instead of `or`).
2. **Second Schedule, Part I, items 1 & 6 (p. 61):** `Associate Advocate, if any Advocate-on-Record for instructing` (missing `/` or `,`); `Petitions in courts for review` (`courts` lowercase plural).
3. **Third Schedule, Part II (pp. 63–65):** Entry 4 misnests non-monetary valuation (`5,000/-`) as `Provided - (3)` (unlike Entry 3), mixes `(1) The maximum...` and `(2) That where...`, Entry 8 cites repealed `Consumer Protection Act, 1986`, and Entry 12 cites `Representation of the Peoples Act, 1951` (`Peoples` for `People`).
4. **Third Schedule, Part IV (2014 p. 67 & 2025 `G.S.R. 240(E)`):** 2014 item `2811` printed `Reinforcement of Security Interest Act, 2002` (corrected in 2025); `G.S.R. 240(E)` (21.04.2025) still retains `MRTP` (1201), `Income Tax Act, 1961` (1601, 1604), `Gold Control Act` & `Hotel Receipts Tax Act` (2407), `Forward Contracts (Regulation) Act, 1952` (4201), and prints `ent ertainment tax` (`2407`).
5. **Gazette Footnotes & Short Titles (2019–2025):** Three 2025 notifications (`G.S.R. 163(E)`, `240(E)`, `385(E)`) share the identical short title *"Supreme Court (Amendment) Rules, 2025"*; `G.S.R. 385(E)` omits `G.S.R. 240(E)` from its footnote; footnotes conflict on `27th May` vs `29th May, 2014` and `16th July` vs `29th July, 2024`; and `G.S.R. 670(E)`, `457(E)`, `688(E)` bear digital signatures dated one day after printed publication.
