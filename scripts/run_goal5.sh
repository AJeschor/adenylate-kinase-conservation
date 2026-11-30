#!/usr/bin/env bash
# Goal 5 — Solvent accessibility / RSA (Stage D). STOP before Goal 6.
# Finding 6 closed; conda env; FreeSASA + mkdssp; Tien2013; no modeling; no extra metric; no predictive modelling.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; cd "$ROOT"
if [ -d "$ROOT/.conda/ak-conservation" ]; then ENVBIN="$ROOT/.conda/ak-conservation/bin"; PY="$ENVBIN/python"; export PATH="$ENVBIN:$PATH"; else PY=python3; fi

OPEN="data/reference/structures/4AKE.pdb"      # reference open apo chain A
CLOSED="data/reference/structures/1AKE.pdb"    # contextual closed AP5A chain A
OPENCIF="data/reference/structures/4AKE.cif"   # mkdssp prefers mmCIF
CLOSEDCIF="data/reference/structures/1AKE.cif"
CONS="data/processed/conservation_mapped_phylo.tsv"
WORK="data/processed/goal5_work"; mkdir -p "$WORK"

echo "== FreeSASA RSA (Tien2013; reference-state 4AKE primary; 1AKE + DeltaRSA contextual) =="
$PY scripts/goal5_rsa.py \
  --struct-open "$OPEN" --struct-closed "$CLOSED" \
  --conservation "$CONS" \
  --out-rsa data/processed/rsa_per_state.tsv \
  --out-combined data/processed/conservation_rsa_combined.tsv \
  --work "$WORK"

echo "== mkdssp/DSSP cross-check (mmCIF; cross-check only; NOT added metric) =="
if command -v mkdssp >/dev/null; then
  mkdssp "$OPENCIF" "$WORK/4AKE.dssp" 2>/dev/null || mkdssp "$OPEN" "$WORK/4AKE.dssp" 2>/dev/null || true
  mkdssp "$CLOSEDCIF" "$WORK/1AKE.dssp" 2>/dev/null || mkdssp "$CLOSED" "$WORK/1AKE.dssp" 2>/dev/null || true
  echo "mkdssp outputs in $WORK (cross-check; verify; no modeling)."
fi

echo "== Goal 5 complete. STOP before Goal 6 (no statistics). =="
