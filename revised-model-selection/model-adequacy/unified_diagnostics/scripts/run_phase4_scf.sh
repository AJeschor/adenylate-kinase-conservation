#!/usr/bin/env bash
set -u
ROOT=/home/alx/Projects/adenylate-kinase-conservation
IQTREE="$ROOT/.conda/ak-conservation/bin/iqtree3"
ALN="$ROOT/data/processed/v2/msa/primary_linsi.fasta"
OUT="$ROOT/revised-model-selection/model-adequacy/unified_diagnostics/site_concordance"
FIXED="$ROOT/revised-model-selection/fixed_model_comparison/iqtree"
SEED=20261129; THREADS=8
mkdir -p "$OUT/scf" "$OUT/scfl" "$OUT/logs" "$OUT/provenance"
"$IQTREE" --version > "$OUT/provenance/iqtree3_version.txt" 2>&1
sha256sum "$ALN" > "$OUT/provenance/input_alignment.sha256"
MAN="$OUT/provenance/phase4_manifest.tsv"
printf 'model\tprefix\ttest\texit_code\tlog\tprefix_path\n' > "$MAN"
MODELS=(
  "fixed_QYEAST_I_G4|Q.YEAST+I+G4"
  "fixed_LG_I_R7|LG+I+R7"
  "fixed_QYEAST_I_R8|Q.YEAST+I+R8"
  "fixed_LG_I_R8|LG+I+R8"
)
for entry in "${MODELS[@]}"; do
  prefix="${entry%%|*}"; model="${entry##*|}"
  TREE="$FIXED/$prefix/$prefix.treefile"
  for test in scf scfl; do
    if [ "$test" = scf ]; then OPT=(-scf 1000); else OPT=(--scfl 1000); fi
    pre="$OUT/$test/${prefix}__${test}"
    log="$OUT/logs/${prefix}__${test}.log"
    rm -f "${pre}.ckp" "${pre}.ckp.gz" 2>/dev/null || true
    echo "RUN $model $test tree=$TREE pre=$pre"
    "$IQTREE" -s "$ALN" -st AA -m "$model" -t "$TREE" \
        -seed "$SEED" -T "$THREADS" --redo \
        "${OPT[@]}" \
        -pre "$pre" >"$log" 2>&1
    code=$?
    printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$model" "$prefix" "$test" "$code" "$log" "$pre" >> "$MAN"
    echo "EXIT $code $prefix $test"
  done
done
echo PHASE4_COMPLETE
