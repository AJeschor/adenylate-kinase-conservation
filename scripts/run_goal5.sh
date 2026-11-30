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

echo "== FreeSASA vs mkdssp/DSSP cross-check (QC only; NOT an added metric) =="
# Replaces the earlier block, which ran mkdssp on the full asymmetric unit (chains A+B)
# with errors suppressed and no comparison, so it was not like-for-like with FreeSASA.
# Legacy outputs goal5_work/{4AKE,1AKE}.dssp are kept as-is.
bash scripts/run_sasa_crosscheck.sh

echo "== Goal 5 complete. STOP before Goal 6 (no statistics). =="
