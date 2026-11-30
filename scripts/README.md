# Scripts

Reproducible, deterministic, scripted CLI; no undocumented manual steps. Project
env: **`.conda/ak-conservation`** (micromamba 2.10.0; Python 3.11.16) — run with
`.tools/bin/micromamba run -p .conda/ak-conservation ...` or activate. Prefer the
conda env; `.venv`/`tools/mafft-7.526` are untouched fallbacks. No extra metric;
no docking; no predictive modelling; no fabricated outputs.

## Current progress
- **Finding 6 CLOSED**; **Goal 1–3 done**; **Goal 4 EXECUTED**; **STOPPED before Goal 5**; Goal 5–8 not run.
- Run pipeline: `bash scripts/run_goal4.sh` (**stop before Goal 5**).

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
| `run_goal4.sh` | **Full Goal 4**, conda env; MAFFT → QC → Shannon → **IQ-TREE 3.1.4 `--rate` two-phase** → mapping → annotation → **stop before Goal 5**. |
| `goal4_qc.py` | Alignment QC + objective-1 check. |
| `goal4_conservation.py` | **Shannon baseline + locked mapping**; phylogeny-aware **not fabricated** (delegates to `goal4_iqtree_conservation.py`); replaces Rate4Site. |
| `goal4_iqtree_conservation.py` | **PRIMARY phylogeny-aware via IQ-TREE 3 `.rate`**; `conservation_raw`=rate preserved; `conservation_score` higher=more conserved; Shannon merged; model-dependence caveat; `[@Wong2026IQTREE3]`. |
| `goal4_annotate.py` | Functional/dynamic annotation table; named sources; **no computed contacts/dynamics; no ACT_SITE; no UniProt Variant**; `not_assessed`. |

## External tools (cited; see methods + references.bib)
CD-HIT 4.8.1 `[@Fu2012CDHIT;@Li2006CDHIT]`; MAFFT 7.526 `[@Katoh2013MAFFT]`; **IQ-TREE 3.1.4 `[@Wong2026IQTREE3;@Nguyen2015IQTREE]`**; FreeSASA 2.2.1 `[@Mitternacht2016FreeSASA]`; mkdssp/DSSP 4.6.1 `[@Kabsch1983DSSP;@Touw2015DSSP]`; MUSCLE `[@Edgar2004MUSCLE]`; Rate4Site replaced `[@Pupko2002Rate4Site]`.

## Provenance
All runs recorded `manifests/runs.tsv` + `logs/RUN-*.log` (command, version, params, seeds, in/out SHA-256, dates, exit, env). Datasets `manifests/datasets.tsv`; structures `manifests/structures.tsv`. Goal 4 outputs saved `data/processed/` + `data/reference/`.
