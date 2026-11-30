#!/usr/bin/env bash
# v2 pipeline (Goals 1-5 + sensitivity inputs/scores), implementing the decisions in
# reports/reviews/analysis-decisions-2026-11-29.md:
#   e: complete UniProt retrieval (695 entries; DS-009)    b: ModelFinder BIC model, fixed seed
#   c: conservation_score = -rate                          g: isolated chain A primary; AU sensitivity
#   h: MAFFT L-INS-i for every alignment (FFT-NS-i and MUSCLE as sensitivity)
# Outputs under data/processed/v2/; v1 outputs and their records are left untouched.
# Every step appends a run record (scripts/record_run.py). No hypothesis tests here.
#
# Usage: bash scripts/run_pipeline_v2.sh RAW_TSV
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"; cd "$ROOT"
ENVBIN="$ROOT/.conda/ak-conservation/bin"; export PATH="$ENVBIN:$PATH"; PY="$ENVBIN/python"
RAW="${1:?usage: run_pipeline_v2.sh RAW_TSV}"
V2="data/processed/v2"; mkdir -p "$V2"/{curated,msa,iqtree,conservation,rsa,logs}
SEED=20261129
REC() { $PY scripts/record_run.py run "$@"; }
ts() { date -Iseconds; }
MAFFT_V="$(mafft --version 2>&1 | head -1)"; IQ_V="$(iqtree3 --version | head -1)"; MUS_V="$(muscle -version 2>&1 | head -1)"
CDHIT_V="CD-HIT 4.8.1"
LINSI=(mafft --localpair --maxiterate 1000 --thread 1 --reorder)
FFTNSI=(mafft --retree 2 --maxiterate 1000 --thread 1 --reorder)
V1SET="data/processed/curated_adk_v1_nr90_ref.fasta"

# ---------------------------------------------------------------- Goal 1: curation
t0=$(ts)
$PY scripts/curate_from_raw.py "$RAW" "$V2/curated/curated_adk_v2.fasta" \
    --manifest manifests/datasets.tsv --log "$V2/logs/curate_from_raw.log" --dataset-id DS-010 --parent DS-009 \
    | tee "$V2/logs/curation.stdout"
REC --stage B --step "v2-curation-D2" --tool "scripts/curate_from_raw.py" --tool-version "python 3.11.16" \
    --command "python scripts/curate_from_raw.py $RAW $V2/curated/curated_adk_v2.fasta --dataset-id DS-010 --parent DS-009" \
    --params "D2: length 150-250; PF00406; no non-standard AA; exact duplicates removed (first in TSV order); output sorted by accession" \
    --inputs "$RAW" --outputs "$V2/curated/curated_adk_v2.fasta" --started "$t0" --finished "$(ts)" \
    --notes "$(tail -2 "$V2/logs/curation.stdout" | head -1)"

# ------------------------------------------------------- Goal 2: CD-HIT + reference
t0=$(ts); OUTS=()
for C in 90 80 70; do
  cd-hit -i "$V2/curated/curated_adk_v2.fasta" -o "$V2/curated/cdhit$C" -c "0.$C" -n 5 -d 0 > "$V2/logs/cdhit$C.log" 2>&1
  $PY scripts/ensure_reference.py "$V2/curated/cdhit$C" "$V2/curated/curated_adk_v2.fasta" "$V2/curated/nr${C}_ref.fasta" P69441 \
      > "$V2/logs/ensure_reference_$C.log"
  OUTS+=("$V2/curated/cdhit$C" "$V2/curated/cdhit$C.clstr" "$V2/curated/nr${C}_ref.fasta")
done
NOTE=""; for C in 90 80 70; do NOTE+="${C}%: $(grep -c '^>' "$V2/curated/cdhit$C") reps -> $(grep -c '^>' "$V2/curated/nr${C}_ref.fasta") with P69441; "; done
REC --stage B --step "v2-redundancy-CD-HIT" --tool "CD-HIT + scripts/ensure_reference.py" --tool-version "$CDHIT_V" \
    --command "cd-hit -i curated_adk_v2.fasta -o cdhitC -c 0.C -n 5 -d 0 (C=90,80,70); ensure_reference.py" \
    --params "c=0.90 primary, 0.70 sensitivity, 0.80 pilot; n=5; d=0; P69441 reference-forced" \
    --inputs "$V2/curated/curated_adk_v2.fasta" --outputs "${OUTS[@]}" --started "$t0" --finished "$(ts)" --notes "$NOTE"
$PY scripts/record_run.py dataset --dataset-id DS-011 --fasta "$V2/curated/nr90_ref.fasta" --parent DS-010 \
    --clusters "$V2/curated/cdhit90.clstr" --filters "CD-HIT-90% + reference-forcing P69441 (v2 PRIMARY analysis set)"
$PY scripts/record_run.py dataset --dataset-id DS-012 --fasta "$V2/curated/nr70_ref.fasta" --parent DS-010 \
    --clusters "$V2/curated/cdhit70.clstr" --filters "CD-HIT-70% + reference-forcing P69441 (v2 sensitivity)"
$PY scripts/record_run.py dataset --dataset-id DS-013 --fasta "$V2/curated/nr80_ref.fasta" --parent DS-010 \
    --clusters "$V2/curated/cdhit80.clstr" --filters "CD-HIT-80% + reference-forcing P69441 (v2 pilot record)"

# ------------------------------------------------------------- Goal 4: alignments
t0=$(ts)
"${LINSI[@]}"  "$V2/curated/nr90_ref.fasta"          > "$V2/msa/primary_linsi.fasta"  2> "$V2/logs/mafft_primary_linsi.log"
"${LINSI[@]}"  "$V2/curated/nr70_ref.fasta"          > "$V2/msa/nr70_linsi.fasta"     2> "$V2/logs/mafft_nr70_linsi.log"
"${LINSI[@]}"  "$V2/curated/curated_adk_v2.fasta"    > "$V2/msa/pool_linsi.fasta"     2> "$V2/logs/mafft_pool_linsi.log"
"${LINSI[@]}"  "$V1SET"                              > "$V2/msa/v1set_linsi.fasta"    2> "$V2/logs/mafft_v1set_linsi.log"
"${FFTNSI[@]}" "$V2/curated/nr90_ref.fasta"          > "$V2/msa/primary_fftnsi.fasta" 2> "$V2/logs/mafft_primary_fftnsi.log"
REC --stage C --step "v2-msa-MAFFT" --tool MAFFT --tool-version "$MAFFT_V" \
    --command "mafft --localpair --maxiterate 1000 --thread 1 --reorder IN (L-INS-i; primary, nr70, pool, v1 set); mafft --retree 2 --maxiterate 1000 --thread 1 --reorder (FFT-NS-i; primary set)" \
    --params "decision h: L-INS-i for all; FFT-NS-i sensitivity" --seed "n/a (deterministic, single-threaded)" \
    --inputs "$V2/curated/nr90_ref.fasta" "$V2/curated/nr70_ref.fasta" "$V2/curated/curated_adk_v2.fasta" "$V1SET" \
    --outputs "$V2/msa/primary_linsi.fasta" "$V2/msa/nr70_linsi.fasta" "$V2/msa/pool_linsi.fasta" "$V2/msa/v1set_linsi.fasta" "$V2/msa/primary_fftnsi.fasta" \
    --started "$t0" --finished "$(ts)"
t0=$(ts)
muscle -align "$V2/curated/nr90_ref.fasta" -output "$V2/msa/primary_muscle.fasta" -threads 1 > "$V2/logs/muscle_primary.log" 2>&1
REC --stage C --step "v2-msa-MUSCLE" --tool MUSCLE --tool-version "$MUS_V" \
    --command "muscle -align nr90_ref.fasta -output primary_muscle.fasta -threads 1" --params "MUSCLE5 PPP default; sensitivity" \
    --seed "0 (MUSCLE5 default)" --inputs "$V2/curated/nr90_ref.fasta" --outputs "$V2/msa/primary_muscle.fasta" --started "$t0" --finished "$(ts)"

# variants: name -> alignment
declare -A ALN=( [primary]=primary_linsi [aln_fftnsi]=primary_fftnsi [aln_muscle]=primary_muscle
                 [red_nr70]=nr70_linsi [red_pool]=pool_linsi [data_v1]=v1set_linsi )

# ---------------------------------------- Shannon baseline + locked mapping per alignment
t0=$(ts); OUTS=()
for V in "${!ALN[@]}"; do
  $PY scripts/goal4_conservation.py "$V2/msa/${ALN[$V]}.fasta" --ref P69441 \
      --out-conservation "$V2/conservation/${V}_shannon.tsv" --out-mapping "$V2/conservation/${V}_mapping.tsv" \
      > "$V2/logs/shannon_$V.log" 2>&1
  $PY scripts/goal4_qc.py "$V2/msa/${ALN[$V]}.fasta" > "$V2/logs/qc_$V.log"
  OUTS+=("$V2/conservation/${V}_shannon.tsv" "$V2/conservation/${V}_mapping.tsv")
done
REC --stage C --step "v2-shannon-mapping" --tool "scripts/goal4_conservation.py + goal4_qc.py" --tool-version "python 3.11.16" \
    --command "goal4_conservation.py MSA --ref P69441 --out-conservation V_shannon.tsv --out-mapping V_mapping.tsv (per variant)" \
    --params "Shannon baseline (unweighted, gaps excluded); P69441 column->residue mapping" --outputs "${OUTS[@]}" --started "$t0" --finished "$(ts)"

# ---------------------------------------------------------- annotation (reference-keyed)
t0=$(ts)
$PY scripts/goal4_annotate.py --mapping "$V2/conservation/primary_mapping.tsv" --uniprot data/reference/P69441_uniprot.json \
    --structure-open data/reference/structures/4AKE.pdb --structure-closed data/reference/structures/1AKE.pdb \
    --out "$V2/annotation_mapped.tsv" > "$V2/logs/annotate.log"
REC --stage C --step "v2-annotation" --tool "scripts/goal4_annotate.py" --tool-version "python 3.11.16" \
    --command "goal4_annotate.py --mapping primary_mapping.tsv --uniprot P69441_uniprot.json ..." \
    --inputs "$V2/conservation/primary_mapping.tsv" data/reference/P69441_uniprot.json --outputs "$V2/annotation_mapped.tsv" \
    --started "$t0" --finished "$(ts)"

# ------------------------------------------- IQ-TREE primary: ModelFinder + tree + rates
t0=$(ts)
iqtree3 -s "$V2/msa/primary_linsi.fasta" -m TEST --rate -seed $SEED -T 8 -pre "$V2/iqtree/primary" > "$V2/logs/iqtree_primary.stdout" 2>&1
BEST="$(grep -m1 'Best-fit model according to BIC' "$V2/iqtree/primary.iqtree" | awk '{print $NF}')"
REC --stage C --step "v2-iqtree-primary" --tool "IQ-TREE" --tool-version "$IQ_V" \
    --command "iqtree3 -s primary_linsi.fasta -m TEST --rate -seed $SEED -T 8 -pre v2/iqtree/primary" \
    --params "decision b: ModelFinder (-m TEST) BIC-best = $BEST; ML tree under it; empirical-Bayes site rates on final tree" \
    --seed "$SEED" --inputs "$V2/msa/primary_linsi.fasta" \
    --outputs "$V2/iqtree/primary.iqtree" "$V2/iqtree/primary.treefile" "$V2/iqtree/primary.rate" --started "$t0" --finished "$(ts)"

# --------------------------------------------------- IQ-TREE sensitivity runs (parallel)
t0=$(ts)
iqtree3 -s "$V2/msa/primary_linsi.fasta" -te "$V2/iqtree/primary.treefile" -m LG+I+G4 --rate -seed $SEED -T 2 \
    -pre "$V2/iqtree/model_LG" > "$V2/logs/iqtree_model_LG.stdout" 2>&1 &
iqtree3 -s "$V2/msa/primary_linsi.fasta" -te "$V2/iqtree/primary.treefile" -m BLOSUM62+F+I+G4 --rate -seed $SEED -T 2 \
    -pre "$V2/iqtree/model_BLOSUM62F" > "$V2/logs/iqtree_model_BLOSUM62F.stdout" 2>&1 &
for V in aln_fftnsi aln_muscle red_nr70 red_pool data_v1; do
  iqtree3 -s "$V2/msa/${ALN[$V]}.fasta" -m "$BEST" --rate -seed $SEED -T 2 -pre "$V2/iqtree/$V" > "$V2/logs/iqtree_$V.stdout" 2>&1 &
done
wait
OUTS=(); for V in model_LG model_BLOSUM62F aln_fftnsi aln_muscle red_nr70 red_pool data_v1; do OUTS+=("$V2/iqtree/$V.rate" "$V2/iqtree/$V.iqtree"); done
REC --stage F1 --step "v2-iqtree-sensitivity" --tool "IQ-TREE" --tool-version "$IQ_V" \
    --command "model_LG / model_BLOSUM62F: iqtree3 -s primary_linsi.fasta -te primary.treefile -m {LG+I+G4,BLOSUM62+F+I+G4} --rate; aln_*/red_*/data_v1: iqtree3 -s MSA -m $BEST --rate (own ML tree); all -seed $SEED -T 2" \
    --params "model sensitivity on the fixed primary tree; alignment/redundancy/dataset sensitivity under the primary model" \
    --seed "$SEED" --outputs "${OUTS[@]}" --started "$t0" --finished "$(ts)"

# --------------------------------- per-variant phylo conservation tables (-rate; gap rule)
t0=$(ts); OUTS=()
for V in primary model_LG model_BLOSUM62F aln_fftnsi aln_muscle red_nr70 red_pool data_v1; do
  A="$V"; case "$V" in model_*) A=primary;; esac
  $PY scripts/goal4_iqtree_conservation.py --rate-file "$V2/iqtree/$V.rate" --mapping "$V2/conservation/${A}_mapping.tsv" \
      --conservation-in "$V2/conservation/${A}_shannon.tsv" --out "$V2/conservation/${V}_phylo.tsv" > "$V2/logs/phylo_$V.log"
  OUTS+=("$V2/conservation/${V}_phylo.tsv")
done
REC --stage C --step "v2-conservation-tables" --tool "scripts/goal4_iqtree_conservation.py" --tool-version "python 3.11.16" \
    --command "goal4_iqtree_conservation.py --rate-file V.rate --mapping A_mapping.tsv --conservation-in A_shannon.tsv --out V_phylo.tsv" \
    --params "decision c: conservation_score = -rate; gap rule > 0.5 flagged" --outputs "${OUTS[@]}" --started "$t0" --finished "$(ts)"

# ---------------------------------------------------------------- Goal 5: RSA (A and AU)
t0=$(ts)
$PY scripts/goal5_rsa.py --struct-open data/reference/structures/4AKE.pdb --struct-closed data/reference/structures/1AKE.pdb \
    --conservation "$V2/conservation/primary_phylo.tsv" --annotation "$V2/annotation_mapped.tsv" --assembly chainA \
    --out-rsa "$V2/rsa/rsa_per_state.tsv" --out-combined "$V2/rsa/conservation_rsa_combined.tsv" --work "$V2/rsa/work" > "$V2/logs/rsa_chainA.log"
$PY scripts/goal5_rsa.py --struct-open data/reference/structures/4AKE.pdb --struct-closed data/reference/structures/1AKE.pdb \
    --conservation "$V2/conservation/primary_phylo.tsv" --annotation "$V2/annotation_mapped.tsv" --assembly au \
    --out-rsa "$V2/rsa/rsa_per_state_au.tsv" --out-combined "$V2/rsa/conservation_rsa_combined_au.tsv" --work "$V2/rsa/work" > "$V2/logs/rsa_au.log"
REC --stage D --step "v2-rsa-freesasa" --tool "FreeSASA (python) + scripts/goal5_rsa.py" --tool-version "freesasa 2.2.1; python 3.11.16" \
    --command "goal5_rsa.py --assembly {chainA,au} --annotation annotation_mapped.tsv --conservation primary_phylo.tsv" \
    --params "decision g: isolated chain A primary, full AU sensitivity; ligands/waters removed; altloc A; Tien2013 MaxASA; FreeSASA defaults" \
    --inputs data/reference/structures/4AKE.pdb data/reference/structures/1AKE.pdb "$V2/conservation/primary_phylo.tsv" "$V2/annotation_mapped.tsv" \
    --outputs "$V2/rsa/rsa_per_state.tsv" "$V2/rsa/conservation_rsa_combined.tsv" "$V2/rsa/rsa_per_state_au.tsv" "$V2/rsa/conservation_rsa_combined_au.tsv" \
    --started "$t0" --finished "$(ts)"
echo "== v2 pipeline complete; best model: $BEST =="
