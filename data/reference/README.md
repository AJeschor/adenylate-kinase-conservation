# Reference data — materials already generated (for replication)

> **Status note (2026-11-29).** Parts of this README predate later work:
> - **Analysis set.** The primary analysis set is now **278** sequences: the 277
>   CD-HIT-90% representatives plus the reference-forced P69441
>   (`data/processed/curated_adk_v1_nr90_ref.fasta`, DS-004).
> - **Structures.** 4AKE/1AKE **are now included** under `data/reference/structures/`.
> - **Environment.** The authoritative spec is `configs/environment.yml` (pinned,
>   includes IQ-TREE 3.1.4) together with `manifests/conda-linux-64.explicit.txt`.
>   The `environment.yml` copied here is an earlier, unpinned draft.
> - **Defective raw FASTA.** `uniprot_bacterial_adk_reviewed_raw.fasta` here is the
>   **defective pre-fix version**, with each sequence written twice (review
>   finding 1). The corrected file is
>   `data/raw/uniprot_bacterial_adk_reviewed_20261129-075011.fasta`.
> - **Old manifest.** `datasets_manifest.tsv` here contains the superseded
>   `…073852` row; use `manifests/datasets.tsv`.

These files are the data products from the steps completed so far (Stages A–B1/B2/D3/D4). They are provided so that the executed steps can be replicated or audited. Nothing in this directory has been git-tracked (`data/reference/*` is ignored by `.gitignore` except `.gitkeep`); treat these as working materials, not archived releases.

## Files

| File | Origin | Description |
|---|---|---|
| `uniprot_bacterial_adk_reviewed_raw.tsv` | Stage B1 — UniProtKB REST API | Raw retrieval: 500 reviewed bacterial adenylate kinase sequences. Query: `(taxonomy_id:2) AND (reviewed:true) AND (protein_name:"adenylate kinase" OR gene:adk)`. Retrieved 2026-11-29. |
| `uniprot_bacterial_adk_reviewed_raw.fasta` | Stage B1 | Same 500 sequences in FASTA format. Headers: `>accession|entry_name|organism`. |
| `curated_adk_389.fasta` | Stage B1 (D2 filters) | Curated set: 389 sequences. Filters applied: Bacteria only; reviewed (Swiss-Prot); PF00406 domain present; length 150–250 aa; exact sequence duplicates removed. 3 fragments and 1 length outlier excluded; 107 strain-level exact duplicates collapsed. |
| `curated_adk_nr90.fasta` | Stage B2 (D3: CD-HIT 90%) | Non-redundant set: 277 cluster representatives from CD-HIT at 90% sequence identity. Primary analysis set. |
| `cdhit_90_clusters.clstr` | Stage B2 (D3) | CD-HIT cluster output at 90% identity (277 clusters from 389 sequences). |
| `datasets_manifest.tsv` | Stage B/A5 | Dataset manifest rows (DS-001) with accessions, query, retrieval date, file paths, SHA-256 checksums, filters applied, taxon scope, reviewed status. |
| `environment.yml` | Stage A (A2) | micromamba/conda environment specification (conda-forge + bioconda). Python 3.11, Biopython 1.88, NumPy, SciPy, pandas, scikit-learn, statsmodels, matplotlib, seaborn; CD-HIT 4.8.1, MAFFT 7.526, FreeSASA 2.2.1, mkdssp/DSSP 4.6.1. |

## Replication notes

- To recreate the curated set: re-run `scripts/curate_sequences.py` (or re-query UniProt with the same query) and re-apply the D2 filters.
- To recreate the non-redundant set: run `cd-hit -i curated_adk_389.fasta -o curated_adk_nr90 -c 0.90 -n 5 -d 0` (CD-HIT v4.8.1).
- PDB structures 4AKE (open) and 1AKE (closed) are not included here; download them from the RCSB Protein Data Bank (see `manuscript/Appendices.md`, Appendix A2).
- No residue modeling was performed; missing residues/atoms were excluded (decision D10).

## SHA-256 checksums

Recorded in `manifests/datasets.tsv` (DS-001 row) for the raw TSV and FASTA. Verify after copying if needed.
