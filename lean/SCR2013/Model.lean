/-
  SCR2013.Model — Formal domain model for Supreme Court Rules, 2013 verification.
  Sole Author: Suyash Verma
-/

namespace SCR2013

/-- Verbatim source citation anchored to an official PDF page and printed page. -/
structure Cite where
  id : String
  finding : String
  sourceFile : String
  pdfPage : Nat
  printedPage : Nat
  provision : String
  quote : String
  deriving Repr, DecidableEq

/-- Sub-rule identifier for Order VIII Rules 8 and 9. -/
inductive O8SubRule where
  | r8_1 | r8_2 | r8_3 | r8_4 | r8_5 | r8_6
  | r9_1 | r9_2 | r9_3
  deriving Repr, DecidableEq

/-- Procedural citation target for pending-matter fee deficiency in Order VIII. -/
structure PendingProcedureSpec where
  cite : Cite
  caller : O8SubRule
  citedTarget : O8SubRule
  hasIndependentPendingStep : Bool
  deriving Repr, DecidableEq

def isSelfReferentialLoop (s : PendingProcedureSpec) : Prop :=
  s.caller = s.citedTarget ∧ s.hasIndependentPendingStep = false

/-- Election petition petitioner-elector threshold under Order XLVI / 1952 Act. -/
inductive ElectionOffice where
  | presidential
  | vicePresidential
  deriving Repr, DecidableEq

structure ElectorRule where
  cite : Cite
  office : ElectionOffice
  minElectors : Nat
  deriving Repr, DecidableEq

def satisfiesThreshold (req actual : Nat) : Prop := actual ≥ req

/-- Bench-size specification relative to Constitutional baseline (Art. 145(3) = 5). -/
inductive BenchBound where
  | atLeast (k : Nat)
  | strictlyLessThan (k : Nat)
  deriving Repr, DecidableEq

def BenchBound.allows (b : BenchBound) (n : Nat) : Prop :=
  match b with
  | .atLeast k => n ≥ k
  | .strictlyLessThan k => n < k

def satisfiesArt145_3 (n : Nat) : Prop := n ≥ 5

/-- A `notwithstanding Art. 145(3)` bench rule is vacuous if every bench it allows already satisfies Art. 145(3). -/
def isVacuousNotwithstanding (b : BenchBound) : Prop :=
  ∀ n : Nat, b.allows n → satisfiesArt145_3 n

/-- Topic classification for Order XVIII Rules 8..12. -/
inductive O18Topic where
  | courtFeeRecoveryOnSuccess
  | courtFeeOnFailureOrWithdrawal
  | centralGovtCourtFeeMotion
  | legalAidAdvocateStateCost
  | centralGovtPartyQuestions
  deriving Repr, DecidableEq

structure O18RuleEntry where
  ruleNo : Nat
  topic : O18Topic
  deriving Repr, DecidableEq

def precedingKRules (r k : Nat) : List Nat :=
  (List.range k).map (fun i => r - k + i)

/-- Topic classification for Order XIX Rules 13..16. -/
inductive O19Topic where
  | settlementOfIndex
  | respondentObjectionToDoc
  | appellantObjectionToDoc
  | depositOfEstimatedCost
  deriving Repr, DecidableEq

structure O19RuleEntry where
  ruleNo : Nat
  topic : O19Topic
  deriving Repr, DecidableEq

/-- Amendment splice check record (G.S.R. 670(E) vs principal 2014 text). -/
structure SpliceTargetCheck where
  citeGazette : Cite
  citePrincipal : Cite
  itemLabel : String
  soughtSnippet : String
  actualSnippet : String
  exactMatchFound : Bool
  deriving Repr, DecidableEq

/-- Consumer appeal pre-deposit calculation (Order XXIV r. 3(iii) vs CPA 2019 s. 67). -/
def scr2013PreDeposit (awardedAmount : Nat) : Nat :=
  Nat.min 50000 (awardedAmount / 2)

def cpa2019PreDeposit (awardedAmount : Nat) : Nat :=
  awardedAmount / 2

/-- Gazette notification metadata for short-title and footnote audits. -/
structure GazetteRecord where
  gsr : String
  year : Nat
  pubDate : String
  shortTitle : String
  citedIn2025_385E_Footnote : Bool
  deriving Repr, DecidableEq

/-- Defect cure & re-filing condonation jurisdiction partition (Orders III, V, VIII). -/
inductive RefilingAuthority where
  | registrar
  | chamberJudge
  deriving Repr, DecidableEq

def refilingAuthorityFor (delayDays : Nat) : RefilingAuthority :=
  if delayDays ≤ 60 then .registrar else .chamberJudge

/-- Statute status record for external Act cross-reference audit. -/
inductive ActStatus where
  | inForce
  | repealedAndReplaced (replacement : String) (effectiveDate : String)
  deriving Repr, DecidableEq

structure CitedActEntry where
  cite : Cite
  citedActName : String
  status : ActStatus
  deriving Repr, DecidableEq

/-- Form heading audit record (Fourth Schedule Forms 1..30). -/
structure FormAuditEntry where
  formNo : Nat
  hasPrescribingOrderHeader : Bool
  hasStaleDecadePrefix : Bool
  hardcodedCivilOnlyDespiteCriminalUse : Bool
  noteOverriddenBy2014Circular : Bool
  deriving Repr, DecidableEq

end SCR2013
