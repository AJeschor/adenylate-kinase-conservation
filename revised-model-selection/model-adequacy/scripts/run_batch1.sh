#!/usr/bin/env bash
# Batch 1 model-adequacy diagnostics (IQ-TREE 3.1.4).
# READ-ONLY w.r.t. originals; writes only under revised-model-selection/model-adequacy/.
# Per model+test: unique -pre, fresh no-checkpoint output, logs captured, exit codes recorded.
set -u

ROOT=/home/alx/Projects/adenylate-kinase-conservation
IQTREE="$ROOT/.conda/ak-conservation/bin/iqtree3"
ALN="$ROOT/data/processed/v2/msa/primary_linsi.fasta"
OUT="$ROOT/revised-model-selection/model-adequacy"
SEED=20261129
THREADS=8

mkdir -p "$OUT/iqtree" "$OUT/logs" "$OUT/provenance"

# record environment + input checksum
"$IQTREE" --version > "$OUT/provenance/iqtree3_version.txt" 2>&1
sha256sum "$ALN" > "$OUT/checksums/input_alignment.sha256"
uname -a > "$OUT/provenance/uname.txt" 2>&1

MANIFEST="$OUT/provenance/batch1_manifest.tsv"
printf 'model\tprefix\ttest\texit_code\tlog\tprefix_path\n' > "$MANIFEST"

MODELS=(
  "fixed_QYEAST_I_G4|Q.YEAST+I+G4"
  "fixed_LG_I_G4|LG+I+G4"
  "fixed_LG_I_R7|LG+I+R7"
  "fixed_LG_I_R8|LG+I+R8"
  "fixed_LG_I_R9|LG+I+R9"
  "fixed_QYEAST_I_R8|Q.YEAST+I+R8"
)

run_one () {
  local model="$1" prefix="$2" test="$3"; shift 3
  local extra=("$@")
  local pre="$OUT/iqtree/${prefix}__${test}"
  local log="$OUT/logs/${prefix}__${test}.log"
  # fresh no-checkpoint: remove any pre-existing checkpoint for this prefix
  rm -f "${pre}.ckp" "${pre}.ckp.gz" 2>/dev/null || true
  echo "RUN $model test=$test pre=$pre"
  "$IQTREE" -s "$ALN" -st AA -m "$model" \
      -seed "$SEED" -T "$THREADS" --redo \
      "${extra[@]}" \
      -pre "$pre" >"$log" 2>&1
  local code=$?
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' \
    "$model" "$prefix" "$test" "$code" "$log" "$pre" >> "$MANIFEST"
  echo "EXIT $code $prefix $test"
}

for entry in "${MODELS[@]}"; do
  prefix="${entry%%|*}"
  model="${entry##*|}"

  # base fixed-model retained run (fresh, in new dir; originals untouched)
  run_one "$model" "$prefix" "base"

  # symmetry / adequacy
  run_one "$model" "$prefix" "symtest"      --symtest
  run_one "$model" "$prefix" "symtest_only" --symtest-only

  # frequency sensitivity (model string +F / +FU); provenance recorded; no silent removal
  run_one "${model}+F"  "$prefix" "plusF"
  run_one "${model}+FU" "$prefix" "plusFU"
done

echo "BATCH1_COMPLETE manifest=$MANIFEST"
