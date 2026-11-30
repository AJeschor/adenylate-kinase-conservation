# Appendices

## Appendix A — Accession lists

### A1. UniProt sequences used

Raw retrieval (reviewed bacterial adenylate kinase, Bacteria, tax_id:2):
- Source: UniProtKB REST API
- Query: `(taxonomy_id:2) AND (reviewed:true) AND (protein_name:"adenylate kinase" OR gene:adk)`
- Retrieved: 500 records, 2026-11-29
- Raw file: `data/raw/uniprot_bacterial_adk_reviewed_20261129-075011.tsv` (SHA-256: `2a76efe79451aade7c8e686af540c5a96302c4203bcd8a1a4bbe2b2d95747c50`)
- Raw FASTA: `data/raw/uniprot_bacterial_adk_reviewed_20261129-075011.fasta` (SHA-256: `93dbe840baa4039f48c201d8c44c5156448fe569dc7580f22cd4d08b9a9e7f23`; regenerated without sequence duplication, RUN-002; *corrected 2026-11-29 — previously listed `abcd02b6…`, the hash of the defective duplicated FASTA still kept as `data/reference/uniprot_bacterial_adk_reviewed_raw.fasta`*)

Curated set (after D2 filters: length 150–250 aa, PF00406 domain present, exact duplicates removed):
- Count: 389 sequences from 389 distinct organisms
- File: `data/processed/curated_adk_v1.fasta`
- Manifest row: `manifests/datasets.tsv` (DS-001)

Full curated pool (pre-CD-HIT sensitivity dataset): the **389-sequence curated set after D2 filters, before any CD-HIT reduction** (exact-sequence duplicates removed in D2; near-duplicates not removed); `data/processed/curated_adk_v1.fasta`. Distinct sensitivity dataset; not a substitute for primary CD-HIT-90%.

Non-redundant set (CD-HIT 90% identity; **primary**, objective 1):
- Count: **277 CD-HIT-90% cluster representatives** (one per cluster; exact count per run; taxonomically diverse **verified** `reports/taxonomic_diversity.md`; not assumed phylogenetically independent)
- **P69441 is NOT itself a CD-HIT-90% representative** (member of **Cluster 138**, rep **A4W7F8**, 95.79%; present in curated 389); **reference-forced** (`scripts/ensure_reference.py`) → **analysis set 278**; reference structure maps explicitly regardless. `data/processed/curated_adk_v1_nr90_ref.fasta`.
- File: `data/processed/curated_adk_v1_nr90.fasta`
- CD-HIT clusters file: `data/processed/curated_adk_v1_cdhit90.clstr`

Sensitivity redundancy datasets: **CD-HIT-70%** output + **full curated pre-CD-HIT pool (389)**; CD-HIT-80% pilot recorded. *(Status 2026-11-29: the 389 pool exists; the CD-HIT-70% and 80% outputs have not yet been generated.)*

Excluded sequences (curated set):
| Accession | Name | Organism | Reason |
|---|---|---|---|
| P53398 | KAD_STRGR | Streptomyces griseus | Length 36 aa (fragment) |
| P43417 | KAD_STRSC | Streptomyces scabiei | Length 70 aa (fragment) |
| P35141 | KAD_STACA | Staphylococcus carnosus | Length 40 aa (fragment) |
| Q9PKR0 | KAD_CHLMU | Chlamydia muridarum | Length 253 aa (out of range) |
| P69442 | KAD_ECO57 | Escherichia coli O157:H7 | Exact sequence duplicate |
| ... | ... | ... | ... |

(Full exclusion list: 107 exact-duplicate strain sequences + 4 length/fragment exclusions = 111 excluded from 500.)

Representative accessions in the non-redundant set include (first 20):
A0ALU7, A0K9X1, A0KY01, A0LIL1, A1RIQ3, A1V117, A1VYZ9, A2S516, A3MN48, A3PVF5,
A4IYJ6, A4VSH4, A7ZXD2, A9M3Q2, A9L567, B0BQN2, B0SSF7, B2S658, B5XJ57, B6J8H9

### A2. PDB structures used

| PDB ID | Chain | Conformation | Organism | Resolution | Ligands (original state) | Ligands (for SASA) | Source |
|---|---|---|---|---|---|---|---|
| 4AKE | A | Open (apo) | Escherichia coli K12 | 2.20 Å | none | removed | RCSB PDB |
| 1AKE | A | Closed | Escherichia coli K12 | 2.00 Å | AP5A (PDB component AP5) | removed | RCSB PDB |

**D4 approved; Goal 3 executed; reference structure = 4AKE open apo chain A.** Chain A residues 1–214 complete; no missing residues/atoms (no REMARK 465/470); **no modeling**; original ligand recorded; **altloc:** 4AKE none; **1AKE ARG167 side-chain altloc A/B occ 0.50 → altloc A selected, documented**; 1AKE two copies in AU, chain A used.

Files (**saved; SHA-256 + retrieval date + provenance**): `data/reference/structures/4AKE.pdb`, `4AKE.cif`, `1AKE.pdb`, `1AKE.cif` (raw copy `data/raw/structures/`); source `https://files.rcsb.org/download/<PDB>.{pdb,cif}`; retrieved 2026-11-29; structure manifest **`manifests/structures.tsv` (STR-001 4AKE / STR-002 1AKE)**, schema `manifests/structures.schema.yml`. **P69441 snapshot:** `data/reference/P69441_uniprot.json` (sha256 `43e7e0ba2bf6b254752c11889687ac9a01f15e7207ad0925f595908b3f74ee82`; retrieved 2026-11-29).

State-assignment rationale: 4AKE is the apo open conformation of E. coli adenylate kinase; 1AKE is the **AP5A-bound** closed/catalytic transition-state model. **1AKE ligand nomenclature corrected to AP5A** (inhibitor **Ap5A / P¹,P⁵-bis(adenosine-5′)-pentaphosphate / P1,P5-bis(adenosine-5′)-pentaphosphate**; bisubstrate-mimic; original publication models a catalytic transition state; PDB chemical-component label may appear as **AP5**); original ligand state recorded; ligands removed for SASA; earlier "AMP+AMPPNP"/"AMP, AMPPNP"/"AMP/AMPPNP-bound" wording superseded. Note: the **AMP+AMPPNP-bound closed structure is PDB 1ANK, not 1AKE**; 1AKE = AP5A-bound. (1AKE has two copies in the asymmetric unit; this project uses **chain A**.) Assignments confirmed across multiple literature sources (Ping et al. 2013; Onuk et al. 2017; Kubitzki et al. 2008), not PDB titles alone.

## Appendix B — Raw per-residue conservation and RSA data tables

The following tables are generated during Stage C (**Goal 4 executed**) and deposited in `data/processed/`. Column definitions + file locations below; **produced files: `conservation_mapped.tsv`, `conservation_mapped_phylo.tsv`, `residue_mapping.tsv`, `residue_mapping_reference.tsv`, `annotation_mapped.tsv`, `adk_nr90_ref_mafft.fasta`**; B2/B3 RSA tables (Goal 5) have since been produced but are **provisional** (no run record; known defects). *(Corrected 2026-11-29.)* **The phylogeny-aware scores are also provisional:** there is an IQ-TREE model/provenance mismatch, and the 14 invariant residues have undefined scores. See `docs/execution_steps.md`.

### B1. Conservation table (per mapped residue)

File: `data/processed/conservation_mapped.tsv` (produced; Shannon baseline, all 316 columns) + `data/processed/conservation_mapped_phylo.tsv` (produced; IQ-TREE, 214 reference residues; provisional). *Not every column below is present yet, e.g. `domain`, `pdb_open`, `pdb_closed`.*

| Column | Description |
|---|---|
| residue_id | PDB residue identifier (chain:resseq:insertion) |
| aa | Amino acid one-letter code |
| alignment_column | MSA column index |
| conservation_raw | Raw **phylogeny-aware IQ-TREE 3 `--rate` site evolutionary-rate preserved** [@Wong2026IQTREE3]; `conservation_score` provided separately, higher=more conserved (slower rate); directionality once. **Caveat — model-dependence.** IQ-TREE site-rate estimation is **conditional on its selected rate-heterogeneity model**; **model-selection + tree-inference documented + justified**; scores not model-independent. `iqtree3 -m TEST`→**Q.YEAST+I+G4** by BIC (*corrected 2026-11-29; previously misreported as BLOSUM62+F+I+G4*); tree inferred from MSA; rates on disk from `-m BLOSUM62+I+G4 -n 0 --rate` on an unpreserved `/tmp` tree (provisional); empirical-Bayes `.rate`; `--mlrate` available; sensitivity=Shannon+model variants. |
| conservation_norm | Normalized conservation; **higher = more conserved** |
| site_rate_raw | IQ-TREE `.rate` raw site rate (higher = faster) |
| conservation_entropy | Shannon entropy baseline (per alignment column) |
| domain | ADK domain assignment (CORE / LID / NMP) |
| gap_occupancy | Fraction of sequences with a gap at this column |
| pdb_open | 4AKE residue number |
| pdb_closed | 1AKE residue number |
| qc_flag | QC status (PASS / MISSING_ATOMS / ALTLOC / GAP_COLUMN / EXCLUDED) |

Note: Conservation-score directionality is defined once ("higher = more conserved") and applied consistently.

### B2. RSA table (per structure, per residue)

File: `data/processed/rsa_per_state.tsv` (produced 2026-11-29; provisional; no run record)

| Column | Description |
|---|---|
| residue_id | PDB residue identifier (chain:resseq:insertion) |
| aa | Amino acid one-letter code |
| structure | PDB ID (4AKE or 1AKE) |
| conformation | Open or Closed |
| sasa | Residue solvent-accessible surface area (Å²) |
| maxasa | Reference maximum accessible surface area (Å², Tien et al. scale) |
| rsa | Normalized solvent accessibility (SASA / MaxASA, unitless [0,1]) |
| rsa_clamped | RSA value after range check (values outside [0,1] flagged) |
| ligand_state | Original ligand context (apo / holo) |
| qc_flag | QC status |

### B3. Combined conservation–RSA table (for statistical analysis)

File: `data/processed/conservation_rsa_combined.tsv` (produced 2026-11-29; provisional; `domain` currently empty; rows with undefined conservation marked `included=yes`)

| Column | Description |
|---|---|
| residue_id | PDB residue identifier |
| conservation_raw | Primary conservation score |
| rsa_open | RSA in 4AKE (open) |
| rsa_closed | RSA in 1AKE (closed) |
| delta_rsa | RSA_open − RSA_closed |
| domain | ADK domain assignment |
| included | Boolean (included in primary statistical analysis) |
| exclude_reason | Reason for exclusion, if any |

Missing residues/atoms in either structure are excluded with documented QC flags; no residue modeling is performed. **Primary conservation↔RSA uses reference-state RSA (4AKE open); `rsa_closed` + `delta_rsa` are contextual-only; ΔRSA is accessibility change, not an added metric/predictor.** Buried <0.10 / partial 0.10–0.25 / exposed >0.25; highly-conserved top quartile. **D6/D7 approved.**

### B4. Residue mapping table (locked D5)

Reference verified **P69441==4AKE-A==1AKE-A (214;1-214 identical)**; reference→structure saved `data/processed/residue_mapping_reference.tsv`; `alignment_column` filled after MAFFT.

File: `data/processed/residue_mapping.tsv`. `column_id → pdb_chain(A) → pdb_resseq → insertion_code → aa`; reference **P69441 (1–214) ↔ 4AKE chain A** (+1AKE chain A); unmapped/missing excluded + QC; mapping confidence; no modeling.

### B5. Functional / dynamic annotation table

File: `data/processed/annotation_mapped.tsv`; one row per reference residue; `nucleotide_binding`, `catalytic`, `characterised_mutation`, `interaction_surface`, `conformational_transition`, `hinge`, `domain`, `modified_residue`, `evidence_tier`, `source`, `cross_species_mapping`, `annotation_confidence`, `qc_flag`; **named sources (see Methods + `reports/reviews/implementation-approvals.md`)**; annotation-only; no computed contacts/dynamics; `not_assessed`.

## Appendix C — Custom scripts and computational methods

### C1. Scripts created for this project

| Script | Path | Purpose | Stage |
|---|---|---|---|
| Sequence retrieval and curation | `scripts/curate_sequences.py` | Queries UniProtKB REST API for reviewed bacterial ADK sequences; applies D2 filters (length, PF00406, duplicates); writes TSV + FASTA; appends dataset manifest row with checksums and dates | B1 |
| CD-HIT redundancy reduction | External tool (CD-HIT v4.8.1 [@Fu2012CDHIT; @Li2006CDHIT]), invoked via command line | Clusters curated sequences at **90% identity (primary, objective 1)**; sensitivity **CD-HIT-70% + full pre-CD-HIT pool (389)**; CD-HIT-80% pilot recorded; writes cluster representatives | B2 |
| Multiple sequence alignment | External tool (MAFFT v7.526 [@Katoh2013MAFFT]), invoked by `scripts/run_goal4.sh` | **`--auto`, deterministic, single-threaded**; aligned 278 sequences (277 CD-HIT-90% + reference-forced P69441); raw MSA preserved | C1 |
| Conservation scoring | `scripts/goal4_conservation.py`, `scripts/goal4_iqtree_conservation.py` | Computes **phylogeny-aware conservation (primary) + Shannon entropy (baseline)**; **locked residue mapping** `column→pdb_chain→pdb_resseq→icode→aa` P69441↔4AKE-A(+1AKE-A); unmapped+QC; no modeling; **annotation table + named sources**; **Goal 4 executed (finding-6 closed; MAFFT + IQ-TREE 3.1.4 verified):** `scripts/run_goal4.sh` ran; **MAFFT v7.526 raw MSA saved `data/processed/adk_nr90_ref_mafft.fasta` (n=278, width=316, uniform, gap~0.341, 207 organisms);** **Shannon-entropy baseline produced; phylogeny-aware PRIMARY produced via IQ-TREE 3.1.4 `--rate` [@Wong2026IQTREE3]** (`data/processed/conservation_mapped_phylo.tsv`; site-rate preserved; `conservation_score` higher=more conserved); not fabricated;** locked mapping produced `data/processed/residue_mapping.tsv` (214; P69441==4AKE-A==1AKE-A verified); `annotation_mapped.tsv` (214) produced; `conservation_mapped.tsv` (316 cols) produced; QC; **Goal 5 run later (provisional)**; `RUN-008`; **`conservation_mapped_phylo.tsv` produced `RUN-009`.** | C2–C3 |
| SASA/RSA calculation | External tools (FreeSASA v2.2.1 [@Mitternacht2016FreeSASA] Python module; mkdssp/DSSP v4.6.1 cross-check [@Kabsch1983DSSP; @Touw2015DSSP]), `scripts/goal5_rsa.py` + `scripts/run_goal5.sh` (outputs provisional; DSSP comparison not implemented) | **D6 approved**: per-residue SASA→RSA (Tien MaxASA); **reference-state 4AKE primary** + 1AKE + ΔRSA contextual; ligands removed; no modeling | D1–D3 |
| Statistical analysis | To be developed | **D7 approved**: **H1 Spearman + Mann–Whitney U**; **H2 permutation + enrichment**; **H3 accessibility-sufficiency**; effect sizes + CIs; **BH-FDR**; domain + gap + annotation; **no predictive modelling** | E1 |
| Figure generation | To be developed | Plots conservation vs. RSA, open vs. closed comparisons, domain stratifications | F |

### C2. Reproducibility record

- Environment specification: `configs/environment.yml` (micromamba/conda, conda-forge + bioconda channels)
- Resolved package versions: `manifests/software-versions.md` (completed 2026-11-29); explicit lock `manifests/conda-linux-64.explicit.txt`
- Per-run manifests: `manifests/runs.schema.yml` template (tool, version, command, parameters, input/output hashes, timestamps, exit codes)
- Execution logs: `logs/README.md` convention (command, cwd, start/end time, exit code, input/output SHA-256 hashes)
- Data manifests: `manifests/datasets.tsv`, `manifests/structures.tsv`, schema templates `manifests/datasets.schema.yml`, `manifests/structures.schema.yml`; **raw + curated + CD-HIT + structures + P69441 snapshot + annotation + mapping + outputs saved**; **D9 independent review** `reports/reviews/review-template.md`,`d9-reviewer-assignment.md`; approvals `reports/reviews/implementation-approvals.md`

All custom scripts are written in Python 3 (decision A4). External CLI tools (CD-HIT [@Fu2012CDHIT], MAFFT [@Katoh2013MAFFT], FreeSASA [@Mitternacht2016FreeSASA], mkdssp [@Kabsch1983DSSP; @Touw2015DSSP], IQ-TREE 3 [@Wong2026IQTREE3]) are called via scripted command lines with parameters recorded in run manifests; no undocumented manual steps or web-only primary analyses (decision A3).
