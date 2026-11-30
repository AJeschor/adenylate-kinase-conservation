#!/usr/bin/env bash
# QC: FreeSASA vs DSSP (mkdssp 4.6.1) accessibility cross-check (Goal 5 step 3 / Goal 7 structure QC).
# Requires the Goal 5 outputs (rsa_per_state.tsv + prepared chain-A PDBs in goal5_work/).
# QC only: not an analysis variable; secondary structure is not used.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; cd "$ROOT"
ENVBIN="$ROOT/.conda/ak-conservation/bin"; export PATH="$ENVBIN:$PATH"; PY="$ENVBIN/python"
WORK="data/processed/goal5_work"; D="$WORK/dssp"; QC="data/processed/qc"; mkdir -p "$D" "$QC"

for P in 4AKE 1AKE; do
  [ "$P" = 4AKE ] && TAG=open_4AKE || TAG=closed_1AKE
  # like-for-like: the SAME chain-A, ligand-free, altloc-resolved file FreeSASA used
  # (mkdssp prints a harmless "not an mmCIF file" diagnostic for PDB input; see manifests/test-fixtures.txt)
  mkdssp --output-format dssp "$WORK/${TAG}_chainA_nolig_altloc.pdb" "$D/${P}_chainA.dssp" 2> "$D/${P}_chainA.stderr"
  # context: full asymmetric unit from the deposited mmCIF (chains A+B)
  mkdssp --output-format dssp "data/reference/structures/$P.cif" "$D/${P}_AU.dssp" 2> "$D/${P}_AU.stderr"
done

$PY scripts/qc_sasa_crosscheck.py \
  --rsa data/processed/rsa_per_state.tsv \
  --dssp-open "$D/4AKE_chainA.dssp" --dssp-closed "$D/1AKE_chainA.dssp" \
  --dssp-open-au "$D/4AKE_AU.dssp" --dssp-closed-au "$D/1AKE_AU.dssp" \
  --out-tsv "$QC/sasa_crosscheck_residues.tsv" --out-json "$QC/sasa_crosscheck_summary.json"
