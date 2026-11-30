#!/usr/bin/env bash
# Goal 7 sensitivity INPUTS (pre-registered in docs/execution_steps.md Goal 2 + Goal 7).
# Produces datasets/alignments only; NO conservation scoring and NO statistics
# (those are blocked on the open D5 model decision, see status correction).
#
#   1. CD-HIT-70% (pre-specified sensitivity) and CD-HIT-80% (pilot record) on the
#      curated 389 pool; same command as the primary 90% run (RUN-004), whose
#      outputs this exact command reproduces byte-identically at -c 0.9.
#   2. Reference-forcing of P69441 (scripts/ensure_reference.py), as for 90%.
#   3. MAFFT v7.526 alignments with the locked D5 parameters for the CD-HIT-70%
#      set and the full curated pre-CD-HIT pool (389).
#   4. MUSCLE 5.3 alignment of the PRIMARY analysis set (278) for the
#      alignment-tool sensitivity (MAFFT vs MUSCLE).
#
# Deterministic: single-threaded throughout; MUSCLE uses its default fixed
# perturbation seed (0). Tool stderr is kept under data/processed/sensitivity/logs/.
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; cd "$ROOT"
ENVBIN="$ROOT/.conda/ak-conservation/bin"
[ -x "$ENVBIN/cd-hit" ] && [ -x "$ENVBIN/mafft" ] && [ -x "$ENVBIN/muscle" ] || {
  echo "ERROR: cd-hit/mafft/muscle missing from .conda/ak-conservation" >&2; exit 1; }
export PATH="$ENVBIN:$PATH"; PY="$ENVBIN/python"

POOL="data/processed/curated_adk_v1.fasta"              # curated 389 (DS-002)
PRIMARY="data/processed/curated_adk_v1_nr90_ref.fasta"  # primary analysis set 278 (DS-004)
OUT="data/processed/sensitivity"; LOG="$OUT/logs"; mkdir -p "$OUT" "$LOG"

for C in 70 80; do
  echo "== CD-HIT -c 0.$C =="
  cd-hit -i "$POOL" -o "$OUT/curated_adk_v1_cdhit$C" -c "0.$C" -n 5 -d 0 > "$LOG/cdhit$C.log" 2>&1
  echo "clusters: $(grep -c '^>' "$OUT/curated_adk_v1_cdhit$C")"
  $PY scripts/ensure_reference.py "$OUT/curated_adk_v1_cdhit$C" "$POOL" \
      "$OUT/curated_adk_v1_nr${C}_ref.fasta" P69441 | tee "$LOG/ensure_reference_$C.log"
done

echo "== MAFFT (D5 locked: --auto --thread 1 --reorder) =="
mafft --auto --thread 1 --reorder "$OUT/curated_adk_v1_nr70_ref.fasta" \
  > "$OUT/adk_nr70_ref_mafft.fasta" 2> "$LOG/mafft_nr70.log"
mafft --auto --thread 1 --reorder "$POOL" \
  > "$OUT/adk_pool389_mafft.fasta" 2> "$LOG/mafft_pool389.log"

echo "== MUSCLE 5.3 (primary set; -threads 1) =="
muscle -align "$PRIMARY" -output "$OUT/adk_nr90_ref_muscle.fasta" -threads 1 \
  > "$LOG/muscle_nr90_ref.log" 2>&1

echo "== Done. Sensitivity inputs only; no conservation scoring, no statistics. =="
