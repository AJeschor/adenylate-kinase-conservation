# Scripts

Reproducible, deterministic, scripted CLI; no undocumented manual steps. Project
env: **`.conda/ak-conservation`** (micromamba 2.10.0; Python 3.11.16) — run with
`.tools/bin/micromamba run -p .conda/ak-conservation ...` or activate. Prefer the
conda env; `.venv`/`tools/mafft-7.526` are fallbacks (note: the existing MSA and
Shannon baseline, RUN-008, were produced with these fallbacks before the conda
env existed). No extra metric; no docking; no predictive modelling; no fabricated outputs.

## Current progress (corrected 2026-11-29)
- **Finding 6 CLOSED**; **Goal 1–3 done**; **Goal 4 EXECUTED**, but the
  phylogeny-aware scores are **provisional**:
  - the IQ-TREE rates on disk came from an interactive `/tmp` run with
    `-m BLOSUM62+I+G4`, not from this script;
  - ModelFinder selected Q.YEAST+I+G4;
  - RUN-009 checksums are stale;
  - `1/rate` leaves the 14 invariant reference residues undefined (`NO_RATE`).

  See the status correction in `docs/execution_steps.md`.
- **Goal 5 outputs exist** (`run_goal5.sh` / `goal5_rsa.py`), but they are
  **provisional** with **no run record**. Known defects: empty `domain`,
  hard-coded `qc_flag`, DSSP comparison not implemented.
- **Goals 6–8 not run.**
- Pipelines: `bash scripts/run_goal4.sh`, then `bash scripts/run_goal5.sh`. Both
  should be re-run with run records once the open D5 decisions are made.
- Known script issue: `run_goal4.sh` masks failures with `|| true` (QC and both
  IQ-TREE phases) and hard-codes the phase-2 model.

## Stage B (dataset)
| Script | Stage | Purpose |
|---|---|---|
| `curate_sequences.py` | B1 | UniProt retrieval (raw TSV + FASTA + manifest); **fixed `write_fasta` no-duplication**. |
| `regenerate_raw_fasta.py` | B1 | Regenerate correct raw FASTA from raw TSV (no network). |
| `curate_from_raw.py` | B1-D2 | **Reproducible curation** raw→curated 389 (length/PF00406/no-ambig/no-dup; checksums; manifest; log); verified==existing. |
| `ensure_reference.py` | B2 | Post-CD-HIT **reference-forcing P69441** → 277→278. |

## Goal 4 (Stage C)
| Script | Purpose |
|---|---|
| `run_goal4.sh` | **Full Goal 4**, conda env; MAFFT → QC → Shannon → **IQ-TREE 3.1.4 `--rate` two-phase** → mapping → annotation (hard-codes phase-2 model `BLOSUM62+F+I+G4`; was **not** the source of the rates on disk). |
| `goal4_qc.py` | Alignment QC + objective-1 check. |
| `goal4_conservation.py` | **Shannon baseline + locked mapping**; phylogeny-aware **not fabricated** (delegates to `goal4_iqtree_conservation.py`); replaces Rate4Site. |
| `goal4_iqtree_conservation.py` | **PRIMARY phylogeny-aware via IQ-TREE 3 `.rate`**; `conservation_raw`=rate preserved; `conservation_score` higher=more conserved; Shannon merged; model-dependence caveat; `[@Wong2026IQTREE3]`. |
| `goal4_annotate.py` | Functional/dynamic annotation table; named sources; **no computed contacts/dynamics; no ACT_SITE; no UniProt Variant**; `not_assessed`. |

Rate4Site: investigated and abandoned; see `reports/reviews/rate4site-decision-record.md`.

Gap rule (pre-registered 2026-11-29): `goal4_iqtree_conservation.py` defines `GAP_EXCLUSION_THRESHOLD = 0.5` (sensitivity analyses at 0.3 and 0.2) and writes `gap_occupancy`/`gap_excluded`. `goal5_rsa.py` applies the same rule in `included`/`exclude_reason`, and flags rows without a conservation score instead of including them. See `reports/reviews/gap-occupancy-rule.md`.

## Goal 5 (Stage D) — outputs provisional; no run record
| Script | Purpose |
|---|---|
| `run_goal5.sh` | FreeSASA RSA (4AKE reference + 1AKE, ΔRSA) → mkdssp files for cross-check; stop before Goal 6. |
| `run_sasa_crosscheck.sh` | FreeSASA vs DSSP QC (RUN-013). mkdssp runs on the same prepared chain-A files (like-for-like) plus the full asymmetric unit (context). Called at the end of `run_goal5.sh`. |
| `qc_sasa_crosscheck.py` | Per-residue comparison + summary (ρ, class agreement, κ, flagged residues, AU-contact residues) → `data/processed/qc/`. QC only; not an analysis variable. |
| `goal5_rsa.py` | Chain A, HETATM removed, altloc blank/A; FreeSASA default parameters; Tien 2013 theoretical MaxASA; writes `rsa_per_state.tsv` + `conservation_rsa_combined.tsv`. **Known defects:** `domain` empty, `qc_flag` hard-coded `PASS`, rows with undefined conservation marked `included=yes`. |

## Goal 7 (Stage F1) — sensitivity inputs
| Script | Purpose |
|---|---|
| `run_sensitivity_inputs.sh` | CD-HIT-70%/80% + reference forcing; MAFFT (locked parameters) on the nr70 set and the 389 pool; MUSCLE 5.3 on the primary 278 set → `data/processed/sensitivity/` (RUN-010–012). **No conservation scoring and no statistics.** |

## Results compendium
| Script | Purpose |
|---|---|
| `compile_results.py` | Recomputes every descriptive and QC result from `data/` and writes `results/*.md` + `results/tables/*.tsv`, with status labels and source checksums, for the written Results section. It asserts consistency with earlier records and runs **no hypothesis tests**. Re-run after any pipeline change. |

## External tools (cited; see methods + references.bib)
CD-HIT 4.8.1 `[@Fu2012CDHIT;@Li2006CDHIT]`; MAFFT 7.526 `[@Katoh2013MAFFT]`; **IQ-TREE 3.1.4 `[@Wong2026IQTREE3]` (+ ModelFinder, Kalyaanamoorthy et al. 2017 — not yet in references.bib)**; FreeSASA 2.2.1 `[@Mitternacht2016FreeSASA]`; mkdssp/DSSP 4.6.1 `[@Kabsch1983DSSP;@Touw2015DSSP]`; MUSCLE 5.3 `[@Edgar2022MUSCLE5]` (installed 2026-11-29; sensitivity); Rate4Site not used `[@Pupko2002Rate4Site]`.

## Provenance
Runs RUN-001–009 recorded in `manifests/runs.tsv` + `logs/RUN-*.log` (**gaps:** the Goal 5 run and the interactive `/tmp` IQ-TREE runs have no records; RUN-009 output checksums are stale) (command, version, params, seeds, in/out SHA-256, dates, exit, env). Datasets `manifests/datasets.tsv`; structures `manifests/structures.tsv`. Goal 4 outputs saved `data/processed/` + `data/reference/`.
