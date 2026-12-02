# Scripts

Reproducible, deterministic, scripted CLI; no undocumented manual steps. Project
env: **`.conda/ak-conservation`** (micromamba 2.10.0; Python 3.11.16) — run with
`.tools/bin/micromamba run -p .conda/ak-conservation ...` or activate. Prefer the
conda env; `.venv`/`tools/mafft-7.526` are fallbacks (note: the existing MSA and
Shannon baseline, RUN-008, were produced with these fallbacks before the conda
env existed). No extra metric; no docking; no predictive modelling; no fabricated outputs.

## Current status (2026-11-30)

**Goals 1–8 complete on the v2 dataset.** Everything reported in `results/` comes
from `run_pipeline_v2.sh` followed by `goal6_analysis.py`. Results are FINAL
for v2 and pending the D9 independent review (Gate F).

- **One entry point for the pipeline:** `bash scripts/run_pipeline_v2.sh RAW_TSV`
  — curation through RSA, with a run record written at every step.
- **One entry point for the statistics:** `python scripts/goal6_analysis.py`
  — pre-registered H1–H3 plus 19 sensitivity analyses. Takes 10–15 minutes.
- Conservation is `−rate` (finite at invariant sites), the substitution model is
  the BIC choice from ModelFinder (Q.YEAST+I+G4) under a fixed seed, and the
  tree and `.rate` file are preserved in the project. These close the three
  defects recorded in the earlier status correction.
- `goal5_rsa.py` now fills `domain` from the annotation table, derives `qc_flag`
  rather than hard-coding it, applies the gap rule, and flags rows without a
  conservation score instead of including them.

The v1-era scripts below (`run_goal4.sh`, `run_goal5.sh`,
`run_sensitivity_inputs.sh`) are **superseded** by `run_pipeline_v2.sh` and are
retained for provenance. Do not use them to regenerate results. `run_goal4.sh`
in particular masks failures with `|| true` and hard-codes its phase-2 model,
which is part of why it was replaced.

## Stage B (dataset)
| Script | Stage | Purpose |
|---|---|---|
| `curate_sequences.py` | B1 | UniProt retrieval (raw TSV + FASTA + manifest); **fixed `write_fasta` no-duplication**. |
| `regenerate_raw_fasta.py` | B1 | Regenerate correct raw FASTA from raw TSV (no network). |
| `curate_from_raw.py` | B1-D2 | **Reproducible curation** raw→curated (length 150–250 aa / PF00406 / no ambiguous / no exact duplicates; checksums; manifest; log). Output sorted by accession. v2: 695 → 521. |
| `ensure_reference.py` | B2 | Post-CD-HIT **reference-forcing P69441**. v2: 354 → 355. |

## Goal 4 (Stage C) — v1-era; superseded by `run_pipeline_v2.sh`
| Script | Purpose |
|---|---|
| `run_goal4.sh` | **Full Goal 4**, conda env; MAFFT → QC → Shannon → **IQ-TREE 3.1.4 `--rate` two-phase** → mapping → annotation (hard-codes phase-2 model `BLOSUM62+F+I+G4`; was **not** the source of the rates on disk). |
| `goal4_qc.py` | Alignment QC + objective-1 check. |
| `goal4_conservation.py` | **Shannon baseline + locked mapping**; phylogeny-aware **not fabricated** (delegates to `goal4_iqtree_conservation.py`). |
| `goal4_iqtree_conservation.py` | **PRIMARY phylogeny-aware via IQ-TREE 3 `.rate`**; `conservation_raw`=rate preserved; `conservation_score` higher=more conserved; Shannon merged; `[@Wong2026IQTREE3]`. |
| `goal4_annotate.py` | Functional/dynamic annotation table; named sources; **no computed contacts/dynamics; no ACT_SITE; no UniProt Variant**; `not_assessed`. |

Gap rule (pre-registered 2026-11-29): `goal4_iqtree_conservation.py` defines `GAP_EXCLUSION_THRESHOLD = 0.5` (sensitivity analyses at 0.3 and 0.2) and writes `gap_occupancy`/`gap_excluded`. `goal5_rsa.py` applies the same rule in `included`/`exclude_reason`, and flags rows without a conservation score instead of including them. See `reports/reviews/gap-occupancy-rule.md`.

## Goal 5 (Stage D) — v1-era driver; `goal5_rsa.py` is still current
| Script | Purpose |
|---|---|
| `run_goal5.sh` | FreeSASA RSA (4AKE reference + 1AKE, ΔRSA) → mkdssp files for cross-check; stop before Goal 6. |
| `run_sasa_crosscheck.sh` | FreeSASA vs DSSP QC (RUN-013). mkdssp runs on the same prepared chain-A files (like-for-like) plus the full asymmetric unit (context). Called at the end of `run_goal5.sh`. |
| `qc_sasa_crosscheck.py` | Per-residue comparison + summary (ρ, class agreement, κ, flagged residues, AU-contact residues) → `data/processed/qc/`. QC only; not an analysis variable. |
| `goal5_rsa.py` | Chain A, HETATM removed, altloc blank/A; FreeSASA default parameters; Tien 2013 theoretical MaxASA; writes `rsa_per_state.tsv` + `conservation_rsa_combined.tsv`. `--assembly {chainA,au}` selects the isolated chain (primary, decision g) or the full asymmetric unit (sensitivity). Fills `domain` from the annotation table, derives `qc_flag`, applies the gap rule, and excludes rows without a conservation score. Called twice by `run_pipeline_v2.sh`. |

## Goal 7 (Stage F1) — v1-era sensitivity inputs; superseded by `run_pipeline_v2.sh`
| Script | Purpose |
|---|---|
| `run_sensitivity_inputs.sh` | CD-HIT-70%/80% + reference forcing; MAFFT (locked parameters) on the nr70 set and the 389 pool; MUSCLE 5.3 on the primary 278 set → `data/processed/sensitivity/` (RUN-010–012). **No conservation scoring and no statistics.** |

## v2 pipeline and pre-registered analysis (2026-11-29; primary)
Decisions: `reports/reviews/analysis-decisions-2026-11-29.md`.

| Script | Purpose |
|---|---|
| `curate_sequences.py` | UniProt retrieval with **cursor pagination**; asserts records = `x-total-results` (v1 had silently fetched 1 of 2 pages). |
| `curate_from_raw.py` | D2 curation; output **sorted by accession**. This was the unrecorded manual step behind v1; CD-HIT representatives depend on input order. |
| `run_pipeline_v2.sh RAW_TSV` | Full v2 pipeline into `data/processed/v2/`: curation → CD-HIT 90/80/70 + P69441 → MAFFT L-INS-i (primary, nr70, pool) + FFT-NS-i + MUSCLE → Shannon + mapping → annotation → IQ-TREE (ModelFinder BIC, seed 20261129; LG and BLOSUM62F on the fixed primary tree; own trees for alignment and redundancy variants) → −rate conservation tables → RSA (isolated chain A + asymmetric unit). Each step is auto-recorded. |
| `record_run.py` | Appends run records (`manifests/runs.tsv`, `logs/RUN-NNN.log`) and dataset rows, with checksums computed at run time. |
| `goal6_analysis.py` | **Pre-registered** H1–H3 tests + 19 sensitivity analyses (committed in `0a81615` before its first run, RUN-025; `data_v1` dropped afterwards as a recorded deviation and re-run as RUN-026) → `results/07`, `results/08`, `results/tables/goal6_*`, `data/processed/v2/goal6/goal6_results.json`. |

## Results compendium
| Script | Purpose |
|---|---|
| `compile_results.py` | Recomputes every descriptive and QC result from `data/processed/v2/` and writes `results/*.md` + `results/tables/*.tsv`, with status labels and source checksums, for the written Results section. It asserts consistency with earlier records and runs **no hypothesis tests**. Re-run after any pipeline change. |

## External tools (cited; see methods + references.bib)
CD-HIT 4.8.1 `[@Fu2012CDHIT;@Li2006CDHIT]`; MAFFT 7.526 `[@Katoh2013MAFFT]`; **IQ-TREE 3.1.4 `[@Wong2026IQTREE3]` + ModelFinder `[@Kalyaanamoorthy2017ModelFinder]`**; FreeSASA 2.2.1 `[@Mitternacht2016FreeSASA]`; mkdssp/DSSP 4.6.1 `[@Kabsch1983DSSP;@Touw2015DSSP]`; MUSCLE 5.3 `[@Edgar2022MUSCLE5]` (installed 2026-11-29; sensitivity).

## Provenance
Runs **RUN-001–026** recorded in `manifests/runs.tsv` + `logs/RUN-*.log` (command, version, params, seeds, in/out SHA-256, dates, exit, env). Every v2 step is auto-recorded by `record_run.py`. Two v1-era gaps remain in the record and are left as found: the original Goal 5 run and the interactive `/tmp` IQ-TREE runs have no records, and RUN-009's output checksums are stale. Neither affects a reported result — all results come from the v2 runs. Datasets `manifests/datasets.tsv`; structures `manifests/structures.tsv`; v2 outputs under `data/processed/v2/`.
