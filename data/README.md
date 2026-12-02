# Data

Everything the analysis reads or produces. Every file in the analysis dataset is written by a script in `scripts/` and recorded in `manifests/` with a SHA-256 checksum.

## The one thing to know first

**`data/processed/v2/` is the analysis dataset.** Everything the results are based on is there. The other files at the top level of `data/processed/` (and in `data/processed/sensitivity/`) are superseded outputs of an earlier pass of the pipeline. They are kept so the provenance record in `manifests/` stays complete, and no reported result uses them.

## Layout

```
data/
├── raw/                    Exactly as downloaded, never modified
│   ├── uniprot_*.tsv/.fasta    UniProt retrievals (the 695-entry one is current)
│   └── structures/             PDB downloads as fetched
│
├── reference/              The fixed reference points of the study
│   ├── P69441_uniprot.json     E. coli K-12 Adk entry, snapshotted
│   └── structures/             4AKE (open, apo) and 1AKE (closed, AP5A-bound)
│
└── processed/
    ├── v2/                 ← THE ANALYSIS DATASET
    │   ├── curated/            Filtered sequences and CD-HIT output
    │   ├── msa/                Alignments (primary + sensitivity variants)
    │   ├── iqtree/             Trees, model selection, per-site rates
    │   ├── conservation/       Conservation scores mapped to reference residues
    │   ├── rsa/                Solvent accessibility per residue and state
    │   ├── goal6/              Full statistical results as JSON
    │   ├── annotation_mapped.tsv   Functional/dynamics annotation, 214 residues
    │   └── logs/               Tool logs for each step
    │
    ├── qc/                 FreeSASA vs DSSP cross-check
    ├── sensitivity/        earlier-pass sensitivity inputs (superseded)
    ├── goal5_work/         prepared chain-A structures and DSSP files used by the FreeSASA–DSSP cross-check
    └── *.tsv, *.fasta      earlier-pass outputs (superseded)
```

## How the v2 files chain together

Each step consumes the previous one. The whole chain is run by `scripts/run_pipeline_v2.sh`.

1. **`raw/uniprot_*.tsv`** → 695 retrieved entries
2. **`processed/v2/curated/curated_adk_v2.fasta`** → 521 after filtering (length 150–250 aa, Pfam PF00406, exact duplicates removed)
3. **`processed/v2/curated/cdhit90` + `nr90_ref.fasta`** → 354 cluster representatives at 90% identity, plus the forced reference = **355**
4. **`processed/v2/msa/primary_linsi.fasta`** → MAFFT L-INS-i alignment, 355 × 308 columns
5. **`processed/v2/iqtree/primary.treefile` + `primary.rate`** → tree and per-site evolutionary rates (model Q.YEAST+I+G4, seed 20261129)
6. **`processed/v2/conservation/primary_phylo.tsv`** → rates mapped onto the 214 reference residues; conservation = `−rate`
7. **`processed/v2/rsa/rsa_per_state.tsv`** → relative solvent accessibility from 4AKE chain A
8. **`processed/v2/goal6/goal6_results.json`** → every statistic, at full precision

Files named `aln_*`, `model_*` and `red_*` alongside the `primary` ones are the sensitivity variants: a different alignment algorithm, a different substitution model, or a different redundancy threshold. (`data_v1_*` files are from a sensitivity analysis that was dropped; see `reports/reviews/analysis-decisions-2026-11-29.md`.)

## Key files for a reader

| File | Why you would open it |
|---|---|
| `processed/v2/annotation_mapped.tsv` | The 214 reference residues with their functional and dynamics flags, domain, and evidence tier |
| `processed/v2/conservation/primary_phylo.tsv` | Conservation score per residue |
| `processed/v2/rsa/rsa_per_state.tsv` | RSA per residue, open and closed states |
| `processed/v2/goal6/goal6_results.json` | All test statistics, effect sizes and confidence intervals |
| `reference/structures/4AKE.pdb` | The structure every RSA value comes from |

## Provenance

Every dataset has an entry in `manifests/datasets.tsv` with its checksum, parent dataset and the filters applied; every structure in `manifests/structures.tsv`; every computational run in `manifests/runs.tsv` with a matching `logs/RUN-*.log`. Since the project was placed under git, the manifests have only been appended to: corrections are added as new rows rather than edits. (One erroneous dataset row was removed before that, during the first D9 review; finding 2 in `reports/reviews/d9-review-2026-11-29.md`.)

`data/` is tracked in git (owner decision, 2026-11-30; about 21 MB) specifically so that every reported number can be traced back to the bytes it came from.
