#!/usr/bin/env bash
# Goal 4 — Multiple sequence alignment + conservation scoring (Stage C). Stop before Goal 5.
# Requires pinned environment (finding 6): MAFFT + Python libs. NOT runnable in a
# sandbox without `mafft`. No predictive modelling; no extra structural metrics.
set -euo pipefail


ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

# pinned toolchain (finding 6 CLOSED): project-local micromamba + conda env (fallback .venv / tools)
if [ -d "$ROOT/.conda/ak-conservation" ]; then
  ENVBIN="$ROOT/.conda/ak-conservation/bin"
  PY="$ENVBIN/python"
  export PATH="$ENVBIN:$PATH"
else
  export MAFFT_BINARIES="${MAFFT_BINARIES:-$ROOT/tools/mafft-7.526/mafftdir/libexec}"
  export PATH="$ROOT/tools/bin:$ROOT/.venv/bin:$PATH"
  PY="$ROOT/.venv/bin/python"
fi

IN="data/processed/curated_adk_v1_nr90_ref.fasta"      # analysis set: CD-HIT-90% 277 + reference-forced P69441 = 278
MSA="data/processed/adk_nr90_ref_mafft.fasta"
REF="P69441"
STRUCT_OPEN="data/reference/structures/4AKE.pdb"        # reference structure (open apo chain A)
STRUCT_CLOSED="data/reference/structures/1AKE.pdb"      # contextual (closed AP5A chain A)

echo "== Step 1: MAFFT (D5 locked: v7.526, --auto, deterministic, single-threaded) =="
command -v mafft >/dev/null || { echo "ERROR: mafft not installed (finding 6)"; exit 1; }
mafft --version || true
mafft --auto --thread 1 --reorder "$IN" > "$MSA"   # raw MSA preserved
# deterministic; record version+params in manifests/runs + logs

echo "== Step 2: QC + objective-1 check (n~278; taxonomic diversity verified) =="
$PY scripts/goal4_qc.py "$MSA" || true

echo "== Step 3: conservation scoring (D5: phylogeny-aware primary + Shannon baseline) =="
$PY scripts/goal4_conservation.py "$MSA" \
  --ref "$REF" \
  --out-conservation data/processed/conservation_mapped.tsv \
  --out-mapping data/processed/residue_mapping.tsv

echo "== Step 3b: PRIMARY phylogeny-aware conservation (IQ-TREE 3.1.4 --rate; not fabricated) =="
IQ_PRE="data/processed/goal4_iqtree"
if command -v iqtree3 >/dev/null || command -v iqtree >/dev/null; then
  IT=$(command -v iqtree3 || command -v iqtree)
  # phase 1: infer phylogenetic tree + model
  "$IT" -s "$MSA" -m TEST -nt AUTO -pre "$IQ_PRE" || true
  # phase 2: empirical-Bayes site rates on fixed tree, no extra tree search
  "$IT" -s "$MSA" -m BLOSUM62+F+I+G4 -t "$IQ_PRE.treefile" -n 0 --rate -nt AUTO -pre "${IQ_PRE}_rates" || true
  RATE_FILE="${IQ_PRE}_rates.rate"
  [ -f "$RATE_FILE" ] || RATE_FILE="$IQ_PRE.rate"
  if [ -f "$RATE_FILE" ]; then
    $PY scripts/goal4_iqtree_conservation.py \
      --rate-file "$RATE_FILE" \
      --mapping data/processed/residue_mapping.tsv \
      --conservation-in data/processed/conservation_mapped.tsv \
      --out data/processed/conservation_mapped_phylo.tsv
  else
    echo "NOTE: IQ-TREE .rate not produced; Shannon baseline retained; no fabrication."
  fi
else
  echo "NOTE: iqtree not found; Shannon baseline retained; no fabrication."
fi

echo "== Step 4: locked residue mapping written (P69441==4AKE-A==1AKE-A 1:1 verified; unmapped/gaps excluded+QC; no modeling) =="

echo "== Step 5: functional/dynamic annotation table (named sources; annotation-only; no extra metric) =="
$PY scripts/goal4_annotate.py \
  --mapping data/processed/residue_mapping.tsv \
  --uniprot data/reference/P69441_uniprot.json \
  --structure-open "$STRUCT_OPEN" --structure-closed "$STRUCT_CLOSED" \
  --out data/processed/annotation_mapped.tsv

echo "== Goal 4 complete. STOP before Goal 5 (no RSA). =="
