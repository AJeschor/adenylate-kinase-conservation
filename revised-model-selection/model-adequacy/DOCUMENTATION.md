# Model-adequacy Batch 1 — documentation for posterity

**Date:** 2026-12-05
**Working directory:** `/home/alx/Projects/adenylate-kinase-conservation`
**Revision directory (new, isolated):** `revised-model-selection/model-adequacy/`
**Purpose:** let a later reader reconstruct what was done, what was *not* done, with which inputs, settings, outputs, and caveats — e.g. if the conversation/token budget is exhausted.

---

## 0. Hard guarantees / scope

- **Read-only w.r.t. originals.** Nothing in `data/processed/v2/`, `revised-model-selection/iqtree/`, `revised-model-selection/fixed_model_comparison/`, `revised-model-selection/independent_reproduction/`, `revised-model-selection/provenance/`, or any manuscript file was created, modified, deleted, or reverted. No original conservation table/figure/script was touched. No `sixth_draft`.
- **No conservation recalculation.** No `conservation_score = -rate`, no `Rate`/`Cat`/`C_Rate` → conservation transformation, no `n=209`, no residue mapping, no H1/H2/H3, no domain-level statistics, no structural comparisons, no moving-block bootstrap. `Rate`, `Cat`, `C_Rate` remain distinct site-rate outputs; no conservation transformation has been applied.
- **No manuscript edit.**
- **No historical provenance edits.** Known inconsistencies are documented, not corrected; correction requires explicit authorization (e.g. `revised-model-selection/provenance/run_record.json` `model_screening.candidate_count=177` vs actual original `MFP` count **176**; nested `original_baseline.candidate_count=59` is the separate original `TEST`; reproduction count **177** + reproduction-only `RTREV+F+I+R9`; `ModelFinder will test up to 1232` is not an emitted count).
- **Step-2 remains blocked** (see §7).

---

## 1. What has been done so far (pipeline history)

1. **Original baseline (frozen).** `Q.YEAST+I+G4`; original command `iqtree3 -s data/processed/v2/msa/primary_linsi.fasta -m TEST --rate -seed 20261129 -T 8 -pre data/processed/v2/iqtree/primary`. Original `logL=-80772.1166`, `k=709`, `n=308`, `AIC=162946.3342`, `BIC=165606.8739`, screening `BIC=166321.082`, `AICc` huge/unreliable; original candidate count **59**; `Q.YEAST` source; `-m TEST` not `MFP`. Outputs `data/processed/v2/iqtree/primary.*`. Unchanged.
2. **Phase 1 extended `MFP` + BIC.** `iqtree3 -s data/processed/v2/msa/primary_linsi.fasta -st AA -m MFP --merit BIC --cmin 2 --cmax 10 --rate -seed 20261129 -T 8 -pre revised-model-selection/iqtree/extended_MFP_BIC_primary --redo`. Selected **`LG+I+R8`**; `k=722`, `n=308`, `logL=-80835.11802`, `p_invar=.0465`, screening `BIC=165807.368`, reconstructed `BIC=165106.6068`, `treeLen=173.914`; original `MFP` count **176** + `Model` header; `Q.YEAST+I+G4` not in `MFP`; separate `iqtree/`,`logs/`,`provenance/`; no checkpoint reuse; `provenance/phase1_command.txt`,`parameters.json`,`run_record.json`,`output_manifest.sha256`. `exit_code=0`. **Not exactly reproducible.**
3. **Independent fresh no-checkpoint `MFP` reproduction.** `revised-model-selection/independent_reproduction/iqtree/reproduced_MFP_BIC_primary.*`; same seed/version/options/input; no checkpoint. `MFP` selects `LG+I+R8` again, **not** bitwise. `k=722`,`n=308`, `p_invar=.0551`, `Category1=.0444`, screening `BIC=165807.378`, final `BIC=165104.1806`; count **177** + `RTREV+F+I+R9`. Site-rate audit: `Rate` Pearson `.993711`, Spearman `.998294`, MAE `.038722`, RMSE `.086626`, max `.75539`; `Cat` agree `267/308`, `41/308` changed; `C_Rate` Pearson `.965322`, Spearman `.980748`, MAE `.055986`, RMSE `.142664`, max `.95194`, exact `21`, `287/308` changed; `Rate`/`Cat`/`C_Rate` byte-different; `MFP` tree `RF=134`, normalized `.19034`, `n=352`, shared `285`, original-only `67`, reproduced-only `67`, not byte-identical; near-zero original `1` vs reproduction `2`. **Selected-model agreement != numerical/tree reproducibility.**
4. **Six-model fixed-model comparison (canonical).** `revised-model-selection/fixed_model_comparison/`; template `iqtree3 -s data/processed/v2/msa/primary_linsi.fasta -st AA -m <exact-model> --rate -seed 20261129 -T 8 -pre <unique-prefix> --redo`. All six `exit_code=0`, checksums/gzip/readability/convergence/finite checks passed. `n=308`; `BIC=-2logL+k ln(308)`; `k=#branches+model`; `AIC=-2logL+2k`; `ΔBIC=BIC_model-BIC_best`; `AICc=AIC+2k(k+1)/max(n-k-1,1)`; **no `AICc` selection**. Prefixes `fixed_QYEAST_I_G4`,`fixed_LG_I_G4`,`fixed_LG_I_R7`,`fixed_LG_I_R8`,`fixed_LG_I_R9`,`fixed_QYEAST_I_R8`. Separate `Q.YEAST+I+G4 k=709` vs `LG+I+G4 k=709`.
   - `LG+I+R7` `-80455.4327 720 162350.8653 165036.5371 Δ0 len=172.2005` 2 near-zero.
   - `Q.YEAST+I+R8` `-80468.3887 722 162380.7775 165073.9095 +37.3724 len=184.2382` 2.
   - `LG+I+R9` `-80475.4242 724 162398.8483 165099.4406 +62.9035 len=174.4419` 1.
   - `LG+I+R8` fixed `-80484.7374 722 162413.4747 165106.6068 +70.0697 len=172.8888` 1.
   - `Q.YEAST+I+G4` fixed `-80764.1671 709 162946.3342 165590.975 +554.4379 len=170.3746` 3.
   - `LG+I+G4` fixed `-80794.2758 709 163006.5516 165651.1923 +614.6552 len=150.1443` 2.
   - `Q.YEAST+I+G4` vs `LG+I+G4` same `k=709`,`n=308`,`+I+G4`: `ΔlogL=-30.1087`,`ΔAIC=+60.2174`,`ΔBIC=+60.2173`.
   - `Q.YEAST+I+R8` vs `LG+I+R8` same `k=722`: `Q.YEAST` better `ΔAIC=-33.6972`,`ΔBIC=-32.6973`, but `LG+I+R7` overall.
   - `LG+I+R8` `MFP` `k=722`,`n=308`, not mixed with `MFP` screening or original `TEST`. `MFP` `LG+I+R8` `Rate` `.00969-2.87317`, `Cat` `21,14,37,39,32,92,36,37,0`, no `Rate=0`, no `nan/inf`.
5. **Model-adequacy & phylogenetic-reliability assessment (Prompt 4).** Numerical `LG+I+R7` BIC winner != adequacy. `K>=n`; `n=308` aligned columns non-independent; `n=355` total sequences; `n-k-1<0`; `n=707`,`n=352`,`n=50`,`n=295`,`n=227`,`n=209` distinct. `AICc=AIC+2k(k+1)/max(n-k-1,1)`; `n-k-1=-415` (`LG+I+R8 k=722`); `n-k-1=-402` (`Q.YEAST+I+G4 k=709`); huge `AICc` not statistically interpretable. **Composition `61/355`, `32.4%`, χ² `p<0.05`, `df=19`, across original + six fixed + both `MFP`.** No `+F/+FU/+ASC/+LM`, no `MIX`, no posterior-predictive before this batch. No branch support; unrooted; no `NaN`. No single cluster/taxon domination provable from current output. No per-parameter SE/Hessian/CI/boundary proof. `SPRNG`,`-T8`,`AVX+FMA`,`KMP/OMP`,`epsilon`,version,seed,`n`,`k` matter; bitwise reproducibility not guaranteed.
6. **Primary-model decision (Prompt 5).** **NO-GO for revised primary-model conservation recalculation.** **Option 4**: retain original **`Q.YEAST+I+G4`** as current frozen primary baseline; preserve existing conservation outputs; report extended `MFP` + six-model as separate sensitivity analyses. Not `LG+I+R8`, not `LG+I+R7`, not `Q.YEAST+I+R8`. Original retained; sensitivity runs compared against it. Conditionally **option 5** for any model change.
7. **Prompt 6 conservation recalculation.** **Not executed.** Gate unmet (no-go + no approved revised model/tree/site-rate/revision-dir/methodology + no separate explicit step-2 authorization). No original/revised conservation output created.
8. **Step-1 model-adequacy diagnostics — scope settled.** "Option B": baseline **`Q.YEAST+I+G4`** + sensitivity **`LG+I+R7`,`LG+I+R8`,`Q.YEAST+I+R8`,`LG+I+R9`,`LG+I+G4`**, six models. **Batch 1 approved & executed** (this directory). Batches 2–4 not run.

---

## 2. Batch 1 — what was run

**Purpose.** Reduce `K`, test frequency/symmetry, measure adequacy; **not** conservation; **not** step-2 authorization. Step-1 list is prioritized, not exhaustive; no silent model/removal changes.

**Syntax checks (read-only).** `iqtree3 --version` → **IQ-TREE version 3.1.4 for Linux x86 64-bit built Sep 29 2026**; `iqtree3 -h` confirmed `--symtest`, `--symtest-only`, `--symtest-pval`, `--symtest-type MAR|INT`, `--symtest-remove-bad/good`, `--symtest-keep-zero`, `-B/--ufboot`, `-b/--boot`, `--alrt`, `--lbp`, `--allnni`, `--nstop`, `-bnni`, `--mfreq`, etc. Binary `/home/alx/Projects/adenylate-kinase-conservation/.conda/ak-conservation/bin/iqtree3` (also in mamba cache `.../iqtree-3.1.4-h8471819_0/bin/iqtree3`); not on bare PATH; project env used. `uname -a` saved. Input checksum re-verified.

### Inputs (unchanged)

- Alignment `data/processed/v2/msa/primary_linsi.fasta`, **355 sequences × 308 aligned aa columns**, **SHA-256 `210b824acf7a0f4988d0e54441d9b2a40183fef5008f6320f5f5110d0536d07f`** (recomputed; saved `checksums/input_alignment.sha256`).
- Identifiers `ACCESSION|GENE|ORGANISM|len=N` (e.g. `A0ALU7|KAD_LISW6|Listeria welshimeri ...|len=215`); `n=355`,`n=308`. **No `KAD_YEAST`/`Saccharomyces` id observed; `Q.YEAST` is the substitution-matrix source, not a taxon in the alignment**; `Q.YEAST` unchanged; no `+ASC`; no `+LM`.
- Original `Q.YEAST+I+G4` + sensitivity exact strings; no silent modification.

### Models × prefixes

| Model | Prefix |
|---|---|
| `Q.YEAST+I+G4` | `fixed_QYEAST_I_G4` |
| `LG+I+G4` | `fixed_LG_I_G4` |
| `LG+I+R7` | `fixed_LG_I_R7` |
| `LG+I+R8` | `fixed_LG_I_R8` |
| `LG+I+R9` | `fixed_LG_I_R9` |
| `Q.YEAST+I+R8` | `fixed_QYEAST_I_R8` |

### Tests per model (30 runs, **all `exit_code=0`**)

- `base` — retained fixed-model run, fresh here (originals untouched).
- `symtest` — `--symtest`.
- `symtest_only` — `--symtest-only` + `--symtest-pval 0.05` (`.symtest.csv`, no tree/.iqtree).
- `plusF` — `-m <model>+F` (empirical; **+19 `k`**; no silent removal).
- `plusFU` — `-m <model>+FU`; **same `k`** observed; provenance recorded; no silent removal.

`+FO`,`+FQ`,`+ASC`,`+LM`,`MIX/FMIX`,`NONREV`,`UNREST`,`STRSYM`,`NQ.*`,`*R/*G`,`+PoMo`, reduced-`K`, partitions, concordance, bootstrap, posterior-predictive, repeated-seed, `symtest-remove-bad/good` = **Batch 2–4 / not run**.

### Command template (`M`,`P`,`T`; `PRE=revised-model-selection/model-adequacy/iqtree/P__T`)

```
iqtree3 -s data/processed/v2/msa/primary_linsi.fasta -st AA -m M[+F|+FU] \
  -seed 20261129 -T 8 --redo [ --symtest | --symtest-only --symtest-pval 0.05 ] \
  -pre revised-model-selection/model-adequacy/iqtree/P__T
# stdout+stderr -> logs/P__T.log ; raw IQ-TREE P__T.* preserved
```

`M ∈ {Q.YEAST+I+G4,LG+I+G4,LG+I+R7,LG+I+R8,LG+I+R9,Q.YEAST+I+R8}`; `+F/+FU` appended. No checkpoint reuse (`*.ckp` removed; `--redo`); unique `-pre`; `SPRNG`; `epsilon=0.01`; no `MFP/TEST`; no `.model.gz`; no `--rate` needed for adequacy; **no conservation**.

### Driver & provenance

- `scripts/run_batch1.sh` (`set -u`, not `-e`; records exit code; `rm -f *.ckp`; writes manifest).
- `provenance/batch1_manifest.tsv` `model,prefix,test,exit_code,log,prefix_path`; **30 rows, all `0`**.
- `provenance/iqtree3_version.txt`, `provenance/uname.txt`.
- `checksums/input_alignment.sha256`, `checksums/model-adequacy_outputs.sha256` (**200 files**).
- `reports/batch1_summary.tsv` (24 `.iqtree` + header; `symtest_only` excluded), `reports/batch1_symtest_summary.tsv`.
- `logs/P__T.log`, raw `iqtree/P__T.*`; nothing deleted. Timestamps in logs; runtime `Total CPU time/wall-clock`. No network/cloud. Originals unchanged.

---

## 3. Batch 1 results (read from outputs; not inferred)

**Convergence/validity.** All 30 `exit_code=0`. `.iqtree`/`.treefile` produced (except `symtest_only`). No `NaN`/`nan` in read `logL`/`Rate`; no `Rate=0`. **`K>=n` in all 24 tree `.iqtree`** ("Given that K>=n, the parameter estimates might be inaccurate."). `n=308`,`n=355`,`n-k-1<0`. **`AICc` printed but huge** (~1.17e6–1.27e6), **not statistically interpretable**; not used. `K` total distinct from `n=209`.

**Composition.** `TOTAL 32.40% 61 sequences failed composition chi2 test (p-value<5%; df=19)`, `n=355`, reconfirmed in `symtest` logs; unaffected here.

**Symmetry (`--symtest`,`--symtest-only`).** Identical across six models (alignment-level). `Noname`: `SymSig=2439,SymNon=60396,SymPval=0.415496`; `MarSig=8883,MarNon=14780,MarPval=nan`; `IntSig=43,IntNon=23620,IntPval=nan`. Symmetry not rejected at 0.05 by `SymPval`; **marginal/internal `nan` not counted as pass**; **does not remove composition**; no `--symtest-remove-*`; no silent removal; `.symtest.csv` preserved.

**Frequency sensitivity.** `+F` → `(empirical counts from alignment)`, **k+19**, `logL`/`BIC`/length change; `+FU` → same `k`, `logL`/`BIC`/length change vs base; **neither removes `61/355`**; no silent change; provenance noted.

**Numbers.** `reports/batch1_summary.tsv`. Base matches canonical `k`,`n`,`n=308`. `+F` k+19; `+FU` no k change. `AICc` huge; `n-k-1<0`. `n=308`,`n=355`,`n=50`,`n=295`,`n=227`,`n=352`,`n=707`,`n=209` distinct.

**Reproducibility caution (observed).** `base` re-run here (identical version/seed/options/input/fresh-no-checkpoint) differs **slightly** from `fixed_model_comparison` for `LG+I+R7`,`LG+I+R8`,`LG+I+R9`,`Q.YEAST+I+R8` (e.g. `LG+I+R7 -80459.4792/165044.6302` vs canonical `-80455.4327/165036.5371`; `LG+I+R9 -80444.8072/165038.2066` vs `-80475.4242/165099.4406`; `Q.YEAST+I+R8 -80468.3991/165073.9302` vs `-80468.3887/165073.9095`; `LG+I+G4`,`Q.YEAST+I+G4` match exactly). **Canonical = `fixed_model_comparison`; this batch diagnostic; no originals changed; not exact reproducibility.** `LG+I+R9+FU -80475.4241/165099.4404` ≈ canonical `LG+I+R9`. Reinforces `MFP` reproducibility finding.

**Near-zero `<0.0032` counts (caution; unrooted; no support).** `Q.YEAST+I+G4` base3/symtest2/plusF0/plusFU2; `LG+I+G4` 2/0/2/2; `LG+I+R7` 1/1/2/1; `LG+I+R8` 1/2/0/1; `LG+I+R9` 1/0/1/1; `Q.YEAST+I+R8` 2/3/2/5. Nonzero != resolution.

**Warnings.** Only `K>=n` + near-zero `<0.0032`; no `NaN`, no `Rate=0`, no checkpoint reuse, no `+ASC`. `--symtest-only` help says "then exist" (typo; harmless).

---

## 4. What was NOT done

- **No conservation**; no `conservation_score=-rate`; no `Rate/Cat/C_Rate`→conservation; no `n=209`; no gap/missing/insertion/reference mapping; no H1/H2/H3; no domain/structural/moving-block-bootstrap; original conservation untouched; `Rate`,`Cat`,`C_Rate` distinct.
- **No manuscript change; no `sixth_draft`.**
- **No Batch 2–4** (branch `-B1000 --alrt1000 -bnni -b1000`, concordance `scfl/scf/gcf`, partitions, reduced-`K`/non-reversible, `+FO/+FQ/+ASC/+LM`,`+PoMo`, alignment/gap/taxonomic sensitivity, `AliSim` posterior-predictive, `ModelTest-NG`,`PhyloNeutral`, repeated-seed/fresh `MFP`, external tools).
- **No model promotion**; `Q.YEAST+I+G4` retained; others sensitivity.
- **No provenance correction**; **no commit/push/merge**; new work uncommitted `revised-model-selection/model-adequacy/`; pre-existing untracked preserved.

---

## 5. Remaining gaps (not resolved; not executed; need authorization)

1. **Step-1 completion:** Batch 2 branch support (`-B1000 --alrt1000 -bnni`,`-b1000`,`--boot-trees`,`--tbe`,`--lbp`,`--abayes`,`--alrt 0`,`--allnni`,`--nstop`; UFBoot≥95 & SH-aLRT≥80 screening only); Batch 3 concordance `--scfl/--scf/--gcf/--cf-verbose/--df-tree/--sitelh/--lmap/--quartetlh/--treels/--terrace/--polytomy`, partitions `-p/-q/-Q/--merge/--merge-rate/--merge-model/--mrate/--mfreq/--mset/--msub`, reduced-`K`, `NONREV/UNREST/STRSYM/MIX/FMIX/NQ.*`,`+FO/+FQ/+ASC/+LM`,`+PoMo`, no silent removal; Batch 4 `AliSim`, `ModelTest-NG`,`PhyloNeutral`, `symtest-remove-bad/good`, repeated-seed + fresh `MFP`, version/thread/epsilon sensitivity.
2. **Composition `61/355`** unexplained; not shown removed by `Q.YEAST/LG`,`+I`,`+G4`,`+Rn`,`+F`,`+FU`; per-taxon cluster not asserted; no `+ASC/+LM`.
3. **`K>=n`**; `n=308`,`n=355`,`n-k-1<0`, non-independent sites, no effective sample size; `AICc` invalid; BIC arithmetic != adequacy.
4. **Tree stability** unproven; no support; `RF=134` `MFP`; near-zero recurrent; branch-length variation; unrooted; no `+ASC`.
5. **Model adequacy** `nan`, no posterior-predictive, no `+ASC/+LM/MIX`, no non-reversible, no partitions, no per-parameter uncertainty; `symtest` not removing composition.
6. **Reproducibility** not bitwise; observed base re-run + `MFP` differences; repeated-seed/fresh `MFP`; `SPRNG`,`-T8`,`AVX+FMA`,`KMP/OMP`,`epsilon`,version,seed,`n`,`k`.
7. **No conservation sensitivity** yet; cannot assert `n=209`, `conservation_score=-rate`, classifications, `Rate/Cat/C_Rate`→conservation effects; `MFP` `Cat` `41`,`C_Rate` `287`,`Rate` stats not propagated.

---

## 6. Requirements before conservation recalculation

- **Step-1 complete** + written adequacy verdict.
- **Step-2 explicit separate authorization naming:** approved model; exact approved tree + site-rate output; checksums; **revision directory**; methodology (`conservation_score=-rate`, gap/missing/insertion/reference mapping, 209-residue mapping verification, original convention, no silent change); scope (no H1/H2/H3/domain/structural/bootstrap unless asked); provenance.
- **Preserve originals; new revision dir; independent verification**; missing/duplicate/non-finite/unexplained checks; alignment-site vs reference-residue distinct; complete unique mapping; `n=209`; compare vs original `Q.YEAST+I+G4` (Pearson/Spearman/MAE/RMSE/max-abs/ranking/classification); separate `LG+I+R8` runs if compared; `Rate/Cat/C_Rate` distinct.
- **No manuscript edit** unless authorized; **no provenance correction** unless authorized.

---

## 7. Step-2 status

**NO-GO.** Conservation recalculation **not authorized** and **not executed**. Original `Q.YEAST+I+G4` conservation baseline preserved; `conservation_score=-rate` preserved in original (not recomputed); `n=209` unaffected; `n=308`,`n=355`,`n=50`,`n=295`,`n=227`,`n=352`,`n=707`,`n=209` distinct; no `Rate→conservation` change.

---

## 8. Reproducibility

```
cd /home/alx/Projects/adenylate-kinase-conservation
IQTREE=.conda/ak-conservation/bin/iqtree3
ALN=data/processed/v2/msa/primary_linsi.fasta
sha256sum "$ALN"            # expect 210b824acf7a0f4988d0e54441d9b2a40183fef5008f6320f5f5110d0536d07f
"$IQTREE" --version         # expect IQ-TREE 3.1.4 Linux x86_64
bash revised-model-selection/model-adequacy/scripts/run_batch1.sh
cat revised-model-selection/model-adequacy/provenance/batch1_manifest.tsv
sha256sum -c revised-model-selection/model-adequacy/checksums/model-adequacy_outputs.sha256
column -t -s$'\t' revised-model-selection/model-adequacy/reports/batch1_summary.tsv
column -t -s$'\t' revised-model-selection/model-adequacy/reports/batch1_symtest_summary.tsv
```

Same `3.1.4`,`-st AA`,`-seed 20261129`,`-T 8`,`--redo`,`epsilon=0.01`,`SPRNG`, no checkpoint reuse, unique `-pre`, exact models,`+F/+FU`, fresh logs. **Not bitwise-guaranteed**; exact reproducibility needs `KMP/OMP`,`AVX+FMA`, order, hardware, version, `n`,`k`, `SPRNG`.

---

## 9. Provenance facts preserved (not silently changed)

- `n=308` aligned columns (not `n=355`, not independent); `n=355` sequences; `k=#branches+model`; `K>=n`; `n-k-1<0`; `n-k-1=-415`;`n-k-1=-402`; `n=50`,`n=295`,`n=227`,`n=352`,`n=707`,`n=209` distinct; no rewrite to `n=308`.
- `BIC=-2logL+k ln(308)`; `AIC=-2logL+2k`; `ΔBIC=BIC_model-BIC_best`; `AICc=AIC+2k(k+1)/max(n-k-1,1)`; `max(...,1)`; `AICc` printed but unreliable; no `AICc` selection.
- `Q.YEAST+I+G4` `TEST` original `k=709`,`n=308`,`logL=-80772.1166`,`AIC=162946.3342`,`BIC=165606.8739`,screening `166321.082`,`candidate=59`; fixed `-80764.1671`,`165590.975`,`k=709`. Not `MFP`.
- `MFP` `--merit BIC --cmin2 --cmax10`, no `Q.YEAST+I+G4`,`Q.YEAST+I+R8` distinct; `LG+I+R8`; original `176`+header vs reproduction `177`+`RTREV+F+I+R9`; `run_record 177` unsupported; `original_baseline 59` separate; `1232` not emitted; historical unmodified.
- `MFP` `LG+I+R8` original `k=722`,`n=308`,`p_invar .0465`,`Category*`,`Cat*`,`Rate .00969-2.87317`,`Category0==p_invar`,`Cat8=0`,no `Rate=0`,no `nan/inf`,screening `165807.368` vs final `165106.6068`,reproduction `165807.378`/`165104.1806`,`.0444`; `K>=n`; `n-k-1<0`; `AICc` huge; `Rate/Cat/C_Rate` not conservation; `Cat` `41`,`C_Rate` `287`,`Rate` stats retained; `RF=134`,`.19034`,`285/352`,`67+67`,`n=352`,near-zero `1`/`2`; no support; unrooted; `Rate` no `nan/inf`.
- Fixed six exact `k`,`n`,`AIC/BIC`,`len`,near-zero,`Q.YEAST+I+G4` vs `LG+I+G4`,`Q.YEAST+I+R8` vs `LG+I+R8`,`R7/R8/R9`,`LG+I+R7` `165036.5371`,`Q.YEAST+I+G4 +554.4379`; `LG+I+R8` `MFP` vs fixed not mixed; `Q.YEAST+I+R8 k=722`; no `AICc`; `K>=n`. `MFP` `k=n`,`n=308`,`n=355`.
- `Q.YEAST`/`LG` source unchanged; no sixth draft; `Q.YEAST+I+G4` preserved; `conservation_score=-rate` preserved; no `n=209` output; no conservation; no manuscript.
- `CD-HIT-90` `data/processed/v2/curated/cdhit90.clstr` untouched; `n=355`,`n=308` unchanged; no silent removal; no `scfl`-style removal in Batch1; `Rate`,`Cat`,`C_Rate` distinct; no `Rate=0`.

---

## 10. Stopping

**Stop after reporting. No next inference, no conservation, no manuscript edit, no provenance correction, no new model, no commit/push/merge.** Await explicit instruction / explicit step-2 authorization. Originals preserved; new outputs isolated under `revised-model-selection/model-adequacy/`.
