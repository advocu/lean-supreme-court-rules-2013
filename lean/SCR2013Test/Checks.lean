/-
  SCR2013Test.Checks — Sanity examples exercising SCR2013.Proofs.
  Sole Author: Suyash Verma
-/
import SCR2013

namespace SCR2013Test.Checks

open SCR2013
open SCR2013.Proofs

example : isSelfReferentialLoop o8Rule9Sub3Spec := sc01_order8_rule9_3_self_referential
example : o46Rule7ii.minElectors ≠ o46Rule28_VP.minElectors := sc02_vp_elector_thresholds_differ.1
example : isVacuousNotwithstanding o11Rule7Bench := sc03_order11_rule7_vacuous_notwithstanding
example : scr2013PreDeposit 200000 < cpa2019PreDeposit 200000 :=
  sc08_predeposit_strictly_below_statutory_above_100k 200000 (by decide)
example : refilingAuthorityFor 60 = .registrar := rfl
example : refilingAuthorityFor 61 = .chamberJudge := rfl

end SCR2013Test.Checks
