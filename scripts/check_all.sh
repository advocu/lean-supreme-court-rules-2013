#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
echo "=== 1. Clean Isolated Lean 4 Rebuild ==="
TMP_LEAN="$(mktemp -d)"
trap 'rm -rf "$TMP_LEAN"' EXIT
cp -a "$ROOT/lean/." "$TMP_LEAN/"
rm -rf "$TMP_LEAN/.lake"
(
  cd "$TMP_LEAN"
  LEAN_NUM_THREADS=1 lake build SCR2013 SCR2013Test 2>&1 | tee "$ROOT/audit/clean_build.log"
)
if grep -qiE "\berror:|warning:" "$ROOT/audit/clean_build.log"; then
  echo "FAIL: warnings or errors found in clean_build.log"
  exit 1
fi

echo "=== 2. Byte-for-Byte Quote Gate ==="
python3 "$ROOT/scripts/verify_quotes.py" | tee "$ROOT/audit/quote_gate.log"

echo "=== 3. Planted-Error Mutation Suite ==="
python3 "$ROOT/scripts/mutation_tests.py" | tee "$ROOT/audit/mutation_suite.log"

echo "=== 4. Forbidden Tokens & Axiom Verification ==="
python3 "$ROOT/scripts/verify_axioms.py" | tee "$ROOT/audit/axioms_gate.log"

echo "=== 5. Strict Authorship & Isolation Grep Gate ==="
FORBIDDEN_REGEX='[A]bhijeet|[A]wasthi|[M]PHC|[M]adhya [P]radesh|[R]egistrar [G]eneral of [I]ndia'
HITS="$(grep -rnE --exclude-dir=.lake --exclude-dir=.git --exclude-dir=page_images --exclude-dir=report_pages "$FORBIDDEN_REGEX" "$ROOT" || true)"
if [ -n "$HITS" ]; then
  echo "FAIL: forbidden template/authorship strings found:"
  printf '%s\n' "$HITS"
  exit 1
fi
echo "Authorship & Isolation Grep Gate: 0 forbidden occurrences"
echo "ALL GATES PASSED."
