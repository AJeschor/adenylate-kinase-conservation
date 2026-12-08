#!/usr/bin/env bash
# Batch 2 branch-support + topology diagnostics (IQ-TREE 3.1.4).
# READ-ONLY w.r.t. originals; writes only under model-adequacy/batch2_branch_support/.
set -u
ROOT=/home/alx/Projects/adenylate-kinase-conservation
IQTREE="$ROOT/.conda/ak-conservation/bin/iqtree3"
ALN="$ROOT/data/processed/v2/msa/primary_linsi.fasta"
OUT="$ROOT/revised-model-selection/model-adequacy/batch2_branch_support"
SEED=20261129; THREADS=8
mkdir -p "$OUT/iqtree" "$OUT/logs" "$OUT/provenance"
"$IQTREE" --version > "$OUT/provenance/iqtree3_version.txt" 2>&1
sha256sum "$ALN" > "$OUT/provenance/input_alignment.sha256"
MAN="$OUT/provenance/batch2_manifest.tsv"
printf 'model\tprefix\ttest\texit_code\tlog\tprefix_path\n' > "$MAN"

MODELS=(
  "fixed_QYEAST_I_G4|Q.YEAST+I+G4"
  "fixed_LG_I_R7|LG+I+R7"
  "fixed_QYEAST_I_R8|Q.YEAST+I+R8"
  "fixed_LG_I_R8|LG+I+R8"
)

for entry in "${MODELS[@]}"; do
  prefix="${entry%%|*}"; model="${entry##*|}"
  pre="$OUT/iqtree/${prefix}__ufboot_alrt"
  log="$OUT/logs/${prefix}__ufboot_alrt.log"
  rm -f "${pre}.ckp" "${pre}.ckp.gz" 2>/dev/null || true
  echo "RUN $model -B 1000 --alrt 1000 -bnni --boot-trees pre=$pre"
  "$IQTREE" -s "$ALN" -st AA -m "$model" \
      -seed "$SEED" -T "$THREADS" --redo \
      -B 1000 --alrt 1000 -bnni --boot-trees \
      -pre "$pre" >"$log" 2>&1
  code=$?
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$model" "$prefix" "ufboot_alrt" "$code" "$log" "$pre" >> "$MAN"
  echo "EXIT $code $prefix"
done
echo BATCH2_COMPLETE
