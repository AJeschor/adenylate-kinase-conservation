# Appendices

> **File references.** Files named in these appendices are supplied with the
> submission and are referred to by filename alone. A few repository names were
> given an explicit extension when copied (for example `cdhit90.fasta`,
> `cdhit90.clstr.txt` and `4AKE_chainA.dssp.txt`); their contents are
> byte-identical to the originals, whose names the run manifests record.

## Appendix A — Accession lists

### A1. UniProt sequences used

Raw retrieval (reviewed bacterial adenylate kinase, Bacteria, tax_id:2):
- Source: UniProtKB REST API, cursor pagination; UniProt release 2026_04
- Query: `(taxonomy_id:2) AND (reviewed:true) AND (protein_name:"adenylate kinase" OR gene:adk)`
- Retrieved: 695 records (= `x-total-results`), 2026-11-30 (DS-009; RUN-014)
- Raw file: `uniprot_bacterial_adk_reviewed_20261130-040612.tsv` (SHA-256: `5ad79a4b07a6e1f7b479985eb56e7039fa78c509b3dc1c9bac237c17e3a00c0d`)
- Raw FASTA: `uniprot_bacterial_adk_reviewed_20261130-040612.fasta` (SHA-256: `80f5ab20939f179cdf1a2d037f26427549251e90d340830efd023d1f2b27ff9c`)

Curated set (after the curation filters: length 150–250 aa, PF00406 domain present, standard amino acids only, exact duplicates removed keeping the first occurrence; sorted by accession):
- Count: 521 sequences
- File: `curated_adk_v2.fasta` (SHA-256 `39c36cf35fdcd447af27f80a4b4db02ee4b0d6a97df46a81612bfb834a7b0951`; DS-010; RUN-015)

Full curated pool (pre-CD-HIT sensitivity dataset): the 521-sequence curated set before any CD-HIT reduction (exact duplicates removed during curation; near-duplicates not removed). Sensitivity analysis `red_pool`; not a substitute for the primary CD-HIT-90% set.

Non-redundant set (CD-HIT 90% identity; **primary**):
- Count: **354 CD-HIT-90% cluster representatives** (one per cluster; 253 genera, 353 distinct taxonomy IDs; not assumed phylogenetically independent)
- **P69441 is not itself a CD-HIT-90% representative** (its cluster representative is A4W7F8, 95.79% identity); it is **reference-forced** (`ensure_reference.py`) → **analysis set 355**. File: `nr90_ref.fasta` (SHA-256 `d183bb65fd58c59a04099d4f38c342f470351c874831c48c9ae9ef914a9617a9`; DS-011).
- CD-HIT output: `cdhit90.fasta` (+ cluster file `cdhit90.clstr.txt`); command `cd-hit -i curated_adk_v2.fasta -o cdhit90 -c 0.9 -n 5 -d 0` on accession-sorted input (RUN-016).

Sensitivity redundancy datasets: **CD-HIT-70%** (193 representatives → 194 with P69441; `nr70_ref.fasta`, DS-012) and the full curated pool (521); CD-HIT-80% pilot recorded (280 → 281; `nr80_ref.fasta`, DS-013).

Excluded sequences (curated set; 174 of 695):
| Accession | Name | Organism | Reason |
|---|---|---|---|
| P53398 | KAD_STRGR | Streptomyces griseus | Length 36 aa (fragment) |
| P43417 | KAD_STRSC | Streptomyces scabiei | Length 70 aa (fragment) |
| P35141 | KAD_STACA | Staphylococcus carnosus | Length 40 aa (fragment) |
| Q9PKR0 | KAD_CHLMU | Chlamydia muridarum | Length 253 aa (out of range) |
| P69442 | KAD_ECO57 | Escherichia coli O157:H7 | Exact sequence duplicate of P69441 |
| ... | ... | ... | ... |

(Full exclusion list: 170 exact-duplicate entries + 4 length exclusions = 174 excluded from 695; `dataset_excluded_sequences.tsv`.)

Representative accessions in the non-redundant set include (first 20, CD-HIT output order):
A0ALU7, A0K9X1, A0KL52, A0KY01, A0L8G8, A0LIL1, A0LRP1, A0PM98, A0PXW7, A0QSH8,
A0RQ72, A1ALW2, A1AVD5, A1BGN6, A1JNB1, A1K5I5, A1QZK3, A1SNJ7, A1STI3, A1T4T2

### A2. PDB structures used

| PDB ID | Chain | Conformation | Organism | Resolution | Ligands (original state) | Ligands (for SASA) | Source |
|---|---|---|---|---|---|---|---|
| 4AKE | A | Open (apo) | Escherichia coli K-12 | 2.20 Å | none | removed | RCSB PDB |
| 1AKE | A | Closed | Escherichia coli K-12 | 2.00 Å | Ap5A (PDB component AP5) | removed | RCSB PDB |

The reference structure is 4AKE open apo chain A. Chain A of each structure contains residues 1–214 with no missing residues or atoms (no REMARK 465/470), and no modelling was performed. The original ligand state was recorded and ligands were removed for SASA. 4AKE has no alternate conformations; in 1AKE the ARG167 side chain has altlocs A and B at occupancy 0.50 each, and altloc A was selected. 1AKE has two copies in the asymmetric unit and chain A was used.

The four structure files (`4AKE.pdb`, `4AKE.cif`, `1AKE.pdb`, `1AKE.cif`; raw copies in `data/raw/structures/`) were retrieved on 2026-11-29 from `https://files.rcsb.org/download/<PDB>.{pdb,cif}`. Their SHA-256 checksums, retrieval dates and provenance are recorded in `structures.tsv` (STR-001 for 4AKE, STR-002 for 1AKE), following the schema in `structures.schema.yml`. The P69441 UniProt snapshot is `P69441_uniprot.json` (sha256 `43e7e0ba2bf6b254752c11889687ac9a01f15e7207ad0925f595908b3f74ee82`; retrieved 2026-11-29).

State-assignment rationale: 4AKE is the apo open conformation of *E. coli* adenylate kinase; 1AKE is the Ap5A-bound closed structure, interpreted by its authors as a catalytic transition-state model. The inhibitor is Ap5A (P¹,P⁵-bis(adenosine-5′)-pentaphosphate, also written P1,P5-bis(adenosine-5′)-pentaphosphate), a bisubstrate mimic whose PDB chemical-component label is AP5. Ligands were removed for SASA and the original ligand state recorded. The AMP+AMPPNP-bound closed structure is PDB 1ANK, not 1AKE. 1AKE has two copies in the asymmetric unit, and chain A was used. Conformational assignments were confirmed against the primary literature (Ping et al. 2013; Onuk et al. 2017; Kubitzki et al. 2008) rather than from PDB titles alone.

## Appendix B — Per-residue conservation and RSA data tables

All tables are produced by `run_pipeline_v2.sh` under `data/processed/v2/`, with run records RUN-019–024. Column definitions follow; the same columns are written for every sensitivity variant. Variant tables are named on the pattern `<variant>_phylo.tsv`, `<variant>_mapping.tsv` and `<variant>_shannon.tsv`, where `<variant>` is a placeholder, not part of any filename, standing for one of `primary`, `aln_fftnsi`, `aln_muscle`, `red_nr70`, `red_pool`, `model_LG` or `model_BLOSUM62F`. Only the `primary` member of each family is reproduced in `appendix/`; the six variant sets remain in the project repository under `data/processed/v2/conservation/`.

### B1. Conservation table (per reference residue)

File: `primary_phylo.tsv` (214 reference residues; RUN-023). Shannon baseline over all 308 alignment columns: `primary_shannon.tsv` (RUN-019).

| Column | Description |
|---|---|
| residue_id | PDB residue identifier (structure:chain:resseq) |
| alignment_column | MSA column index |
| aa | Amino acid one-letter code |
| reference_resnum | P69441 residue number (1–214) |
| site_rate_raw | IQ-TREE 3 `--rate` empirical-Bayes posterior mean site rate (higher = faster) [@Wong2026IQTREE3] |
| conservation_raw | The raw site rate, preserved |
| conservation_score | **−rate**; higher = more conserved; invariant sites score 0 (the maximum) |
| conservation_norm | Min–max normalised score (descriptive only; not used in tests) |
| conservation_entropy | Shannon entropy baseline for the column (bits) |
| gap_occupancy | Gap fraction: (gap or non-standard characters) / all aligned sequences at this column |
| gap_excluded | `yes` if gap_occupancy > 0.5, the pre-registered primary cut-off (`gap-occupancy-rule.md`) |
| qc_flag | QC status (`PASS` for all 214 primary rows) |

Note: conservation-score directionality is defined once ("higher = more conserved") and applied consistently.

### B2. RSA table (per structure, per residue)

File: `rsa_per_state.tsv` (isolated chain A; 4AKE + 1AKE, 428 rows; RUN-024). Asymmetric-unit sensitivity: `rsa_per_state_au.tsv`.

| Column | Description |
|---|---|
| residue_id | PDB residue identifier (structure:chain:resseq) |
| aa | Amino acid one-letter code |
| pdb_id | PDB ID (4AKE or 1AKE) |
| conformation | open or closed |
| sasa | Residue solvent-accessible surface area (Å²; FreeSASA, Lee–Richards, probe 1.4 Å) |
| maxasa / maxasa_source | Maximum accessible surface area (Å², Tien et al. 2013 theoretical scale) and its source |
| rsa | SASA / MaxASA |
| rsa_clamped | RSA after range check (values outside [0,1] flagged) |
| rel_total_freesasa | FreeSASA's own relative SASA (used only for the MaxASA-scale sensitivity analysis) |
| main_chain / side_chain / polar / apolar | FreeSASA SASA components (Å²) |
| buried_exposed | RSA class: buried < 0.10, partially_exposed 0.10–0.25, exposed > 0.25 |
| ligand_state | Original ligand context (apo / holo; ligands removed for SASA) |
| qc_flag | QC status |

### B3. Combined conservation–RSA table (input to the statistical analysis)

File: `conservation_rsa_combined.tsv` (214 rows; 209 included, 5 excluded by the gap rule; RUN-024). Asymmetric-unit version: `conservation_rsa_combined_au.tsv`.

| Column | Description |
|---|---|
| residue_id / reference_resnum / aa | Residue identifiers |
| conservation_raw / conservation_score / conservation_norm / conservation_entropy | As in B1 |
| gap_occupancy / gap_excluded | As in B1 |
| rsa_open | RSA in 4AKE (open; reference state) |
| rsa_closed | RSA in 1AKE (closed) |
| delta_rsa | RSA_open − RSA_closed (contextual only) |
| buried_exposed_open | RSA class in 4AKE |
| domain | Adk domain (CORE / NMP 30–59 / LID 122–159; from the annotation table) |
| maxasa_source | MaxASA scale used |
| qc_flag | QC status |
| included | `yes` only if no exclusion reason applies |
| exclude_reason | Semicolon-separated: `no_RSA`, `unmapped`, `conservation_score_undefined`, `gap_occupancy>T` |

Missing residues/atoms in either structure are excluded with documented QC flags; no residue modelling is performed (none were missing in chain A of 4AKE or 1AKE). The primary conservation–RSA analysis uses reference-state RSA (4AKE open); `rsa_closed` and `delta_rsa` are contextual, and ΔRSA is an accessibility change, not an added metric or predictor. Buried < 0.10 / partial 0.10–0.25 / exposed > 0.25; highly conserved = top quartile.

### B4. Residue mapping table

Reference verified **P69441 == 4AKE-A == 1AKE-A (214; residues 1–214 identical)**; reference→structure map `residue_mapping_reference.tsv`.

File: `primary_mapping.tsv` (214 rows; RUN-019). Columns `column_id`, `alignment_column`, `pdb_chain` (A), `pdb_resseq`, `insertion_code`, `aa`, `reference_resnum`, `reference_aa`; reference **P69441 (1–214) ↔ 4AKE chain A** (+1AKE chain A); unmapped/missing excluded with QC; no modelling.

### B5. Functional / dynamic annotation table

File: `annotation_mapped.tsv` (RUN-020); one row per reference residue; `nucleotide_binding`, `catalytic`, `p_loop`, `dgfpr_loop`, `lys13`, `conserved_arg_cluster`, `d_orienting`, `characterised_mutation`, `interaction_surface`, `conformational_transition`, `hinge`, `domain`, `modified_residue`, `evidence_tier`, `source`, `cross_species_mapping`, `annotation_confidence`, `qc_flag`; named sources (see Methods); annotation only; no computed contacts or dynamics; `not_assessed` where no source applies.

### B6. SASA cross-check (QC only; RUN-013)

Files: `sasa_crosscheck_residues.tsv` (per residue) and `sasa_crosscheck_summary.json`. DSSP inputs: `{4AKE,1AKE}_chainA.dssp.txt` (same prepared chain-A files as FreeSASA) and `{4AKE,1AKE}_AU.dssp.txt` (full asymmetric unit; context).

| Column | Description |
|---|---|
| sasa_freesasa / acc_dssp | Residue SASA (Å²) from FreeSASA / DSSP ACC |
| rsa_freesasa / rsa_dssp / rsa_diff | Tien-normalised RSA from each tool, and their difference |
| class_freesasa / class_dssp / class_agree | Pre-registered RSA class from each tool; agreement |
| acc_dssp_au / au_minus_isolated | Chain A ACC in the full AU, and its difference from the isolated chain |
| flag | `class_disagree`; `abs_rsa_diff>0.1`; `crystal_contact_in_AU` (AU ACC ≥ 10 Å² lower) |

Summary: 4AKE ρ = 0.995, class agreement 98.1%, κ = 0.968; 1AKE ρ = 0.997, 96.7%, κ = 0.948. Disagreements are borderline. AU contacts affect 21 residues in 4AKE (NMP 30–58; R88, R156, D158, R167) and 7 in 1AKE.

### B7. Sensitivity alignments (RUN-017–018; `data/processed/v2/msa/`)

| File | Content | n × width |
|---|---|---|
| `primary_fftnsi.fasta` | MAFFT FFT-NS-i (`--retree 2 --maxiterate 1000`), primary set | 355 × 315 |
| `primary_muscle.fasta` | MUSCLE 5.3 `-align` [@Edgar2022MUSCLE5], primary set | 355 × 343 |
| `nr70_linsi.fasta` | MAFFT L-INS-i, CD-HIT-70% + P69441 | 194 × 314 |
| `pool_linsi.fasta` | MAFFT L-INS-i, full curated pool | 521 × 306 |

Each was scored with IQ-TREE 3 under the primary model on its own maximum-likelihood tree (RUN-022) and mapped to the reference (RUN-023). Tool logs: `data/processed/v2/logs/`.

## Appendix C — Custom scripts and computational methods

### C1. Scripts created for this project

| Script | Path | Purpose |
|---|---|---|
| Sequence retrieval | `curate_sequences.py` | Queries the UniProtKB REST API with cursor pagination (asserts records = `x-total-results`); writes raw TSV + FASTA; appends a dataset manifest row with checksums and dates |
| Curation | `curate_from_raw.py` | Curation filters (length 150–250 aa, PF00406, standard amino acids, exact duplicates); output sorted by accession |
| Reference forcing | `ensure_reference.py` | Appends P69441 to a CD-HIT output when it is not a representative |
| CD-HIT redundancy reduction | External tool (CD-HIT v4.8.1 [@Fu2012CDHIT; @Li2006CDHIT]) via `run_pipeline_v2.sh` | **90% identity (primary)**; 70% and the full pool as sensitivity; 80% pilot record |
| Multiple sequence alignment | External tools (MAFFT v7.526 [@Katoh2013MAFFT]; MUSCLE 5.3 [@Edgar2022MUSCLE5]) via `run_pipeline_v2.sh` | **L-INS-i fixed for every alignment**, single-threaded; FFT-NS-i and MUSCLE as sensitivity |
| Shannon baseline and mapping | `goal4_conservation.py`, `goal4_qc.py` | Shannon entropy per column; residue mapping `column→pdb_chain→pdb_resseq→icode→aa`, P69441↔4AKE-A (+1AKE-A); alignment QC |
| Phylogeny-aware conservation | External tool (IQ-TREE 3.1.4 [@Wong2026IQTREE3]; ModelFinder [@Kalyaanamoorthy2017ModelFinder]) + `goal4_iqtree_conservation.py` | ModelFinder BIC model, fixed seed, `--rate` empirical-Bayes site rates; score = −rate; gap flags |
| Annotation | `goal4_annotate.py` | Functional/dynamics annotation table from named sources |
| SASA/RSA calculation | `goal5_rsa.py` (FreeSASA v2.2.1 [@Mitternacht2016FreeSASA] Python module) | Per-residue SASA→RSA (Tien MaxASA); **4AKE reference state primary** + 1AKE + ΔRSA contextual; isolated chain A (primary) or asymmetric unit (`--assembly au`); ligands removed; no modelling |
| SASA QC cross-check | `run_sasa_crosscheck.sh` + `qc_sasa_crosscheck.py` (mkdssp/DSSP v4.6.1 [@Kabsch1983DSSP; @Touw2015DSSP]) | FreeSASA vs DSSP agreement on identical chain-A inputs (ρ, class agreement, κ, flags) + asymmetric-unit contact context; QC only (RUN-013) |
| Statistical analysis | `goal6_analysis.py` (pre-registered; committed in `0a81615` before its first run, RUN-025; re-run without `data_v1` as RUN-026, see the deviation in `analysis-decisions-2026-11-29.md`) | **H1 Spearman + Mann–Whitney U**; **H2 permutation + enrichment**; **H3 descriptive**; effect sizes + CIs; **BH-FDR**; 19 sensitivity analyses; **no predictive modelling** |
| Pipeline driver | `run_pipeline_v2.sh` + `record_run.py` | Curation through RSA with automatic run records (RUN-015–024) |
| Results compendium | `compile_results.py` | Descriptive and QC results 01–06, computed from `data/` with source checksums |
| Figure generation | `goal9_figures.py` | Builds every figure from the frozen result tables in `results/tables/`; recomputes no statistic |

### C2. Reproducibility record

- Results compendium for the Results section: `results/` (01–06 generated by `compile_results.py`, 07–08 by `goal6_analysis.py`; every value is computed from `data/`, with source checksums)
- Environment specification: `environment.yml` (micromamba/conda, conda-forge + bioconda channels)
- Resolved package versions: `software-versions.md`; explicit lock `conda-linux-64.explicit.txt` (181 packages, including IQ-TREE 3.1.4 and MUSCLE 5.3)
- Run records: `logs/RUN-*.log` + `runs.tsv` (the reported results come from RUN-013 and RUN-014 onward); pre-registration and decision records in `reports/reviews/` (including `gap-occupancy-rule.md` and `analysis-decisions-2026-11-29.md`)
- Per-run manifests: `runs.schema.yml` template (tool, version, command, parameters, input/output hashes, timestamps, exit codes)
- Data manifests: `datasets.tsv` (DS-009–DS-013 for the analysis data), `structures.tsv`, schema templates `datasets.schema.yml`, `structures.schema.yml`; independent-review template, reviewer assignment and approval records

All custom scripts are written in Python 3. External CLI tools (CD-HIT [@Fu2012CDHIT], MAFFT [@Katoh2013MAFFT], MUSCLE 5.3 [@Edgar2022MUSCLE5], IQ-TREE 3 [@Wong2026IQTREE3], FreeSASA [@Mitternacht2016FreeSASA], mkdssp [@Kabsch1983DSSP; @Touw2015DSSP]) are called via scripted command lines with parameters recorded in run manifests; there are no web-only primary analyses and no undocumented manual steps in the analysis pipeline.

## Appendix D — Data products and results (summary)

| Content | Location | Record |
|---|---|---|
| Raw retrieval, 695 entries (UniProt 2026_04; `x-total-results` = 695) | `uniprot_bacterial_adk_reviewed_20261130-040612.{tsv,fasta}` | DS-009; RUN-014 |
| Curated pool, 521 (sorted by accession) | `curated_adk_v2.fasta` | DS-010; RUN-015 |
| CD-HIT 90% / 80% / 70% (354 / 280 / 193 representatives; +P69441 → 355 / 281 / 194) | `cdhit{90,80,70}.fasta` (+ `cdhit{90,80,70}.clstr.txt`), `nr{90,80,70}_ref.fasta` | DS-011–013; RUN-016 |
| Alignments: primary L-INS-i (355 × 308); FFT-NS-i; MUSCLE 5.3; nr70 and pool L-INS-i | `data/processed/v2/msa/` | RUN-017–018 |
| Shannon baseline + P69441 mapping, per alignment | `primary_shannon.tsv`, `primary_mapping.tsv`; six further variants in the repository under `data/processed/v2/conservation/` | RUN-019 |
| Annotation | `annotation_mapped.tsv` | RUN-020 |
| IQ-TREE primary (ModelFinder BIC: Q.YEAST+I+G4; seed 20261129) and 6 sensitivity runs | `data/processed/v2/iqtree/` | RUN-021–022 |
| Conservation tables (score = −rate; gap flags), primary + 6 variants | `primary_phylo.tsv`; six further variants in the repository under `data/processed/v2/conservation/` | RUN-023 |
| RSA, isolated chain A (primary) and asymmetric unit (sensitivity); combined tables | `data/processed/v2/rsa/` | RUN-024 |
| Hypothesis tests (H1–H3) and 19 sensitivity analyses | `07_hypothesis_tests.md`, `08_sensitivity_analyses.md`, `results/tables/goal6_*.tsv`, `goal6_results.json` | RUN-026 |
| Descriptive and QC results | `results/01`–`06`, `results/tables/` | `compile_results.py` |

## Appendix E — Supplementary figures

Both figures are produced by `goal9_figures.py` from the same frozen result
tables as the main-text figures, and neither recomputes a statistic. They are
referred to in the Results as Supplementary Figure S1 and Supplementary Figure
S2. The captions below are the authored captions generated with the figures.

![**Supplementary Figure S1. Conservation and solvent accessibility along the adenylate kinase sequence.** Per-residue conservation (upper panel) and RSA (lower panel), both as defined in Figure 1, for the 209 analysed residues of *E. coli* K-12 adenylate kinase (UniProt P69441), with bars coloured by structural domain and the domain architecture shown beneath (CORE: 1–29, 60–121, 160–185, 191–214; NMP: 30–59; LID: 122–159). The dashed line in the lower panel marks the exposed threshold (RSA > 0.25). Triangles mark the 19 conserved-and-exposed residues. The hatched band covers the five residues removed by the pre-registered gap rule (A186, E187, A188, G189, N190), which are excluded from all statistics. All estimates are associations; conservation alone is not evidence of function and no causal interpretation is implied.](figures/S1_per_residue_track.png)

![**Supplementary Figure S2. Residues carrying functional annotation are more conserved than the remainder; residues in the mobile domains are not.** Cliff's δ comparing conservation (as defined in Figure 1) between annotated and unannotated residues, for each testable annotation family, with 95% bootstrap CIs and Benjamini–Hochberg-adjusted q values from a permutation test on δ (10,000 permutations; family of 20 tests). Positive δ indicates greater conservation among annotated residues, and the number of annotated residues is given beside each family label. Membership of the conformational-transition ("dynamics") set is identical to membership of the LID and NMP domains, so that row is a contrast of domain location rather than an independent test of dynamic behaviour, and it overlaps the per-domain analyses in Figure 2; its estimate is δ = 0.147 (−0.011 to 0.304, q = 0.0904). Annotation is drawn from UniProt and the primary literature and is independent of the conservation estimates. Five reference residues (A186, E187, A188, G189, N190) were removed by the pre-registered gap rule (alignment column gap fraction > 0.5) and are not included. All estimates are associations; conservation alone is not evidence of function and no causal interpretation is implied.](figures/S2_annotation_effects.png)
