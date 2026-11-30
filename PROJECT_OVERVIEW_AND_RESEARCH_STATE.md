# Project Overview and Research State — Bacterial Adenylate Kinase: Evolutionary Conservation vs. Solvent Accessibility

**Inspection date:** 2026-11-29 (evening; file timestamps up to 17:59 local)
**Prepared by:** AI agent (Claude), read-only inspection. No project file other than this one was created or modified, no package was installed, and nothing was executed that changes data, configuration or environment.
**Scope of inspection:** every project Markdown file, the three specified environment files, all scripts, manifests, logs, schemas, and header-level inspection of processed outputs (see §19).

> **Update (2026-11-29, later the same day): §17 steps 1–3 completed.**
> 1. **Git.** Git repository initialised; commit `ae78982` is a snapshot of the
>    state described in this report. Its `.gitignore` excludes `.conda/`,
>    `.tools/` and `tools/` and tracks `logs/RUN-*.log`.
> 2. **Documentation reconciled.** Status corrections were made in
>    `docs/execution_steps.md`, `scripts/README.md`,
>    `manifests/software-versions.md`, `manuscript/methods.md`,
>    `manuscript/Appendices.md`, `manuscript/Introduction & Literature Review.md`,
>    `data/reference/README.md` and `reports/taxonomic_diversity.md`. Rate4Site
>    record added: `reports/reviews/rate4site-decision-record.md` (approval and
>    rationale pending).
> 3. **Environment record completed.** `configs/environment.yml` is pinned and
>    includes IQ-TREE 3.1.4. A valid `@EXPLICIT` lock was regenerated (180
>    packages, md5 per package), and both the lock and the pinned spec pass a
>    dry-run create.
>
> This resolves §11.4 items 1–3, T4 and T6, and contradictions C1–C12. It does
> **not** fix data or code defects: T1–T3 and T5–T11 remain open, and the
> provisional outputs have not been regenerated. Unless noted, the rest of this
> report describes the state *before* these steps.
>
> **Update 2 (2026-11-29, evening).**
> - **T11 resolved:** sensitivity inputs produced (RUN-010–012; MUSCLE 5.3 installed).
> - **T7 resolved:** gap rule pre-registered and implemented
>   (`reports/reviews/gap-occupancy-rule.md`).
> - **T10 resolved:** FreeSASA vs DSSP cross-check implemented (RUN-013). It
>   showed that the legacy DSSP files covered the full asymmetric unit. It also
>   found that 4AKE chain B buries chain A's NMP cleft and catalytic residues,
>   making the chain/assembly choice consequential.
> - RUN-004's CD-HIT command was verified (with `-d 0`), and the primary MAFFT
>   alignment was shown to be reproducible in the conda environment.
> - **Still open:** T1, T2, T3, T5, T8 (the gap and score parts of T8 are
>   fixed in code but not yet re-run) and T9.
>
> **Update 3 (2026-11-30).** T1, T2, T3, T5 and T8 are resolved in v2, following
> the owner's decisions (`reports/reviews/analysis-decisions-2026-11-29.md`):
> - complete 695-entry retrieval (v1 was truncated at 500);
> - ModelFinder BIC model (Q.YEAST+I+G4) with a fixed seed and the tree kept in the project;
> - score = −rate, which is finite at invariant sites;
> - L-INS-i for all alignments;
> - isolated chain A for RSA (asymmetric unit as sensitivity);
> - every step auto-recorded (RUN-014–025).
>
> The pre-registered Goal 6/7 analysis was committed before its first run
> (`0a81615`) and run once; results are in `results/07`–`08`. T9 remains:
> `run_goal4.sh` is superseded by `run_pipeline_v2.sh` but is still in the
> repository. The D9 final review (Gate F) is outstanding. (This file was moved
> from `docs/` to the project root on 2026-11-29.)

### Evidence labels used in this document

| Label | Meaning |
|---|---|
| **[Doc]** | Stated in project documentation (path given). Not necessarily verified. |
| **[Verified]** | Checked by this inspection against files on disk (checksums, file contents, code). |
| **[Inferred]** | A conclusion drawn by this inspection from indirect evidence. Could be wrong. |
| **[Rec]** | A recommendation from this inspection, not a project decision. |
| **[Contradiction]** | Two project sources disagree, or documentation disagrees with files on disk. |

---

## 1. Executive Summary

The project is an observational, computational study of **bacterial adenylate kinase (Adk; EC 2.7.4.3)**. It asks whether residue-level **evolutionary conservation** is associated with **relative solvent accessibility (RSA)**, and whether conserved but solvent-exposed residues tend to sit at known functional or conformationally mobile positions. The reference protein is *E. coli* K-12 Adk (UniProt P69441). The reference structures are PDB **4AKE** (open, apo) and **1AKE** (closed, bound to the bisubstrate inhibitor Ap5A). The scope deliberately excludes new structural metrics, docking and predictive modelling (`docs/execution_steps.md` §0).

**What exists [Verified]:**
- A curated sequence dataset: 500 UniProt Swiss-Prot entries filtered to 389, reduced by CD-HIT at 90% identity to 277 representatives, with P69441 added back to give an analysis set of 278.
- A MAFFT alignment of the 278 sequences (316 columns).
- Shannon-entropy conservation scores, and phylogeny-aware site rates from IQ-TREE 3.1.4.
- A residue map from P69441 to the structures (trivial, because P69441 and chain A of both 4AKE and 1AKE are identical over residues 1–214).
- A rule-based annotation table.
- FreeSASA-based RSA tables for both structures.
- A project-local micromamba environment.
- Extensive manifests, run logs and decision records.

**What does not exist [Verified]:**
- No statistical analysis (Goal 6).
- No sensitivity analyses: the CD-HIT-70% dataset, the MUSCLE alignment and alternative conservation models were never generated.
- No figures and no tests.
- No version control: the directory is not a git repository.
- No final independent review.

**Most important findings of this inspection:**

1. **Critical data defect — the most conserved residues are dropped from the primary conservation score.** `scripts/goal4_iqtree_conservation.py` defines conservation as `1/rate`. The 14 reference residues that are invariant in the alignment have an IQ-TREE rate of exactly 0, so their score becomes NaN and they are flagged `NO_RATE`. They include the canonical catalytic and nucleotide-binding residues K13, D84, G85, R88, R119, R123, D158, D159 and R167. In `data/processed/conservation_rsa_combined.tsv` these rows are still marked `included=yes`. Any downstream test of H1/H2 using `conservation_score` would be strongly biased. [Verified]
2. **Documented model selection is wrong, and provenance of the site rates is broken.**
   - The docs say `-m TEST` selected **BLOSUM62+F+I+G4**. The IQ-TREE report `data/processed/goal4_iqtree.iqtree` shows the BIC-best model was **Q.YEAST+I+G4**; BLOSUM62+F+I+G4 ranks far lower.
   - The site-rate run log shows yet another model (**BLOSUM62+I+G4**, no +F), a tree taken from `/tmp/opencode/iq/g4.treefile`, and output written to `/tmp/…/g4c.*`.
   - The header of the project's `.rate` file refers to a third file, `/tmp/opencode/iq/g4.rate`.
   - The SHA-256 checksums of the rate file, tree file and phylo-conservation table no longer match `manifests/runs.tsv` (RUN-009).
   [Verified, Contradiction]
3. **The documentation is out of date with the files on disk.** Goal 5 (RSA) outputs exist (`rsa_per_state.tsv`, `conservation_rsa_combined.tsv`, `goal5_work/`), but every document says the work "stopped before Goal 5", and there is no run log or manifest entry for it. `manuscript/Introduction & Literature Review.md` says the phylogeny-aware scores have *not* been produced, while `manuscript/methods.md` says they have. The "Software environment" section of `methods.md` still says no environment exists. [Contradiction]
4. **The environment cannot be rebuilt from its own records.**
   - `configs/environment.yml` is unpinned and does not list IQ-TREE.
   - Both conda manifests were captured at 15:18, before IQ-TREE 3.1.4 was installed (~16:30), so they omit the project's primary conservation tool.
   - MUSCLE, a planned sensitivity tool, is not installed.
   - The "explicit" lock file lacks the `@EXPLICIT` marker and per-package hashes.
   [Verified]
5. **Sequence retrieval was probably truncated.** `scripts/curate_sequences.py` sends one UniProt REST request with `size=500` and does not paginate. Getting exactly 500 records suggests the result set was capped. [Inferred; unverified offline]
6. **Rate4Site 3.2 was investigated and abandoned, not integrated.**
   - Shell history and Trash metadata (both outside the project) show the 2009 source was unpacked into `tools/`, patched for modern C++ compilers in a disposable `/tmp` build, compiled, and smoke-tested (`-h`, invalid option, missing input).
   - All of it was deleted at 16:21, and IQ-TREE was installed about five minutes later.
   - No Rate4Site result, build record or decision record survives in the project. The archive itself was moved to Trash at 18:08.
   [Verified from shell history/Trash; Inferred where noted]

**Maturity:** about midway through stage C, with a run of stage D whose outputs have not been validated. The design and pre-registration are unusually thorough for a project at this stage. The executed pipeline has integrity defects (items 1–3) that must be fixed before any statistic is computed. The project is **not** at a point where results could be reported.

---

## 2. Research Field and Scientific Background

**Field.** Molecular evolution and structural bioinformatics, at the residue level. In particular, this is the study of how **structural constraint** (folding, packing, stability) and **functional constraint** (catalysis, ligand binding, interactions, dynamics) shape the rate at which individual positions in a protein accept amino-acid substitutions.

**Established background (literature-level, not project findings):**

- **Purifying selection and site-rate heterogeneity.** Sites in a protein evolve at very different rates. Slow evolution ("conservation") is commonly read as a sign of constraint (`@Koonin2010Constraints`, `@Zhang2015Determinants`; for a review see Echave et al. 2016, §18.2).
- **Burial is one of the strongest structural correlates of rate.** Across many protein families, buried residues evolve more slowly than exposed ones. The relationship is approximately continuous in RSA (`@Franzosa2009Structural`, `@Scherrer2012Modeling`, `@Gong2009Structural`). Local packing density has been argued to be an equal or stronger correlate (`@Yeh2013Site-Specific`, `@Yeh2014Local`).
- **Function can produce conservation at exposed sites.** Catalytic and ligand-binding residues are often exposed yet strongly conserved (`@Capra2007`). Interfaces impose additional constraint (`@Franzosa2009Structural`).
- **Conservation metrics vary.** Simple column statistics such as Shannon entropy or Jensen–Shannon divergence (`@Capra2007`, `@Pei2001`) ignore the phylogeny. Model-based, phylogeny-aware site-rate estimators include Rate4Site (`@Pupko2002Rate4Site`) and its empirical-Bayes successor used in ConSurf (`@Ashkenazy2010`, `@Ashkenazy2016`; Mayrose et al. 2004). Phylogeny-aware estimators down-weight redundancy caused by shared ancestry.
- **RSA is a normalised, imperfect descriptor.** RSA = residue SASA / maximum SASA for that residue type. The value depends on the MaxASA scale (`@Tien2013Maximum`), the SASA algorithm and parameters, the structural state, and the choice of chain or assembly. RSA is only moderately conserved across homologues (`@Rost1994Conservation`).

**Why the measurement pair matters.** If conservation were explained mostly by burial, then a conserved *exposed* residue would be the informative exception: a candidate for functional or dynamic constraint. Separating these two sources of conservation is a recurring problem when conservation is used to prioritise residues. The project correctly frames this as **association, not causation** (`docs/execution_steps.md` §0).

---

## 3. Biological Context: Adenylate Kinase

Established biology, as summarised in `manuscript/Introduction & Literature Review.md` with the citations given there:

- **Reaction and role.** Adk catalyses the reversible reaction ATP + AMP ⇌ 2 ADP, and maintains adenine-nucleotide homeostasis (`@Krishnamurthy2004Associative`). It is broadly distributed (`@Buchko2010Structural`, `@Muir2025Evolutionary-scale`). The project cites *adk* essentiality in *E. coli* via `@Adkar2016Optimization`/`@Adkar2019Substrate`, noted as including a preprint.
- **Domain architecture.** Adk has three domains:
  - **CORE** — the scaffold, containing the P-loop (GxxGxGK(T/S), residues ~K9–G15 in *E. coli*) that binds ATP phosphates.
  - **NMP-binding domain** (AMPbd; UniProt region 30–59).
  - **LID** (ATP-lid; UniProt region 122–159).

  The project uses these UniProt boundaries (`data/reference/P69441_uniprot.json`, `scripts/goal4_annotate.py`).
- **Conformational cycle.** The LID and NMP domains close over the substrates. Domain closure couples substrate binding to chemistry, and reopening can be rate-limiting (`@Ojeda-May2021Dynamic`, `@Schrank2013Conformational`). 4AKE (open, apo) and 1AKE (closed, Ap5A-bound) are the classic *E. coli* end-state pair (`@Mueller1992Ap5A`, `@Berry1994Closed`; Müller et al. 1996 for 4AKE — see §18.2).
- **Catalytic residues.** These include:
  - the arginine cluster R36, R88, R123, R156 and R167;
  - D158 and D159, which coordinate the arginines;
  - D84 in the DGFPR loop;
  - Lys13.

  Mutagenesis data are summarised in the Introduction (`@Ojeda-May2021Dynamic`, `@Dulko-Smith2023Mechanistic`, `@Rose1991Structural`).
- **Architectural diversity.** LID architectures vary across homologues. "Short" variants such as *M. tuberculosis* Adk have a truncated LID and rely more on glycine-mediated hinge flexibility (`@Buchko2010Structural`, `@Lee2026NMR-driven`, `@Muir2025Evolutionary-scale`). This matters directly for alignment quality (§15.3).

**Why Adk is a suitable model** (project rationale, `manuscript/Introduction…` "Research Gap"): it is small, well characterised both structurally and dynamically, has a large bacterial orthologue set, and has well-defined open and closed structures of the same sequence. The project states that **residue-wide conservation–RSA analyses specifically for bacterial Adk appear sparse** in the literature it reviewed. That is the project's gap claim. This inspection did not independently verify it.

---

## 4. Research Motivation and Questions

From `docs/execution_steps.md` §0 and `manuscript/Introduction…` "Research Questions" [Doc]:

**Central question.** Does evolutionary conservation identify functionally important residues in bacterial proteins, and how does solvent accessibility influence that relationship? Narrowed to Adk: are highly conserved residues disproportionately buried, and how do conserved positions relate to known conformational changes?

**Secondary questions:**
1. What is the relationship between conservation and RSA across Adk residues? Planned test: Spearman correlation, overall and per domain.
2. Are buried residues more conserved than exposed residues, and by how much? Planned test: Mann–Whitney U with effect size and CI.
3. Are highly conserved exposed residues enriched at annotated functional or dynamic positions? Planned test: permutation / non-parametric tests.

**Hypotheses (project-specific; untested):**
- **H1.** Buried residues are more conserved than exposed residues (negative conservation–RSA correlation).
- **H2.** A subset of highly conserved exposed residues lies at functional or dynamic positions.
- **H3.** RSA alone does not explain conservation of functional residues. This is evaluated descriptively, not with predictive models.

> **None of H1–H3 has been tested.** The literature makes H1 expected as a general trend, but it has not been demonstrated *in this dataset*. No statistic has been computed. [Verified: no Goal 6 code or outputs exist]

---

## 5. Research Objectives and Scope

| # | Objective (abridged, `docs/execution_steps.md` §0) | Project goal(s) | Status |
|---|---|---|---|
| 1 | Quantify conservation from a taxonomically diverse, non-redundant (CD-HIT-90%) bacterial Adk alignment | Goals 1, 2, 4 | Executed; defects §13–14 |
| 2 | Assess conservation vs RSA on the reference structure | Goals 5, 6 | RSA computed (undocumented); stats not started |
| 3 | Test buried > exposed conservation | Goal 6 (H1) | Not started |
| 4 | Relate conserved exposed residues to annotated functional/dynamic regions | Goals 4, 6 (H2) | Annotation table built; test not started |
| 5 | Judge whether RSA separates structural from functional constraint; state limitations | Goal 6 (H3), Goal 7 | Not started |

**Scope (hard limits, [Doc]):**
- Only conservation, RSA and existing annotation.
- No new structural metrics: no packing density, no contact counts, and secondary structure not used as a metric.
- No docking, no predictive modelling, no molecular dynamics.
- Known conformational change is used only as interpretive context. ΔRSA (open − closed) is described, not used as a predictor.
- Bacteria only; Swiss-Prot reviewed entries only; no TrEMBL sensitivity analysis (decision D2).

---

## 6. Methodological Framework

The project uses **Goals 1–8** (`docs/execution_steps.md`), which map onto older **Stage A–F** labels used in logs and manifests. Decisions use IDs A1–A7 and D2–D10.

| Goal | Stage | Component | Implementation | Status |
|---|---|---|---|---|
| 1 | B1 | UniProt retrieval and D2 curation | `scripts/curate_sequences.py`, `scripts/regenerate_raw_fasta.py`, `scripts/curate_from_raw.py` | **Implemented** (retrieval likely truncated, §15.1) |
| 2 | B2 | CD-HIT-90% redundancy reduction and reference forcing | CD-HIT 4.8.1 (command reconstructed, RUN-004); `scripts/ensure_reference.py` | **Primary implemented**; CD-HIT-70% sensitivity **not generated** |
| 3 | — | Structure selection and download | curl from RCSB (RUN-006) | **Implemented** |
| 4 | C | MSA, conservation, mapping, annotation | `scripts/run_goal4.sh`, `goal4_qc.py`, `goal4_conservation.py`, `goal4_iqtree_conservation.py`, `goal4_annotate.py` | **Executed with defects** (§13–14) |
| 5 | D | SASA → RSA, ΔRSA, DSSP cross-check | `scripts/run_goal5.sh`, `scripts/goal5_rsa.py` | **Executed but undocumented and unvalidated**; the DSSP comparison itself is not implemented |
| 6 | E | Statistics (H1–H3) | none | **Planned** (fully pre-specified) |
| 7 | F1–F2 | QC and sensitivity | none (partial QC inside Goal 4 scripts) | **Planned** |
| 8 | F3–F4 | Provenance, independent review, sign-off | manifests, logs, `reports/reviews/` | **Partially implemented** |

**Data flow (as implemented):**

```
UniProt REST (1 request, size=500)
  └─ data/raw/uniprot_bacterial_adk_reviewed_20261129-075011.tsv  (500; authoritative)
       └─ curate_from_raw.py → data/processed/curated_adk_v1.fasta (389)
            └─ cd-hit -c 0.9 → curated_adk_v1_nr90.fasta (277) + .clstr
                 └─ ensure_reference.py (+P69441) → curated_adk_v1_nr90_ref.fasta (278)
                      └─ mafft --auto --thread 1 --reorder → adk_nr90_ref_mafft.fasta (278 × 316)
                           ├─ goal4_conservation.py → conservation_mapped.tsv (316 cols; Shannon)
                           │                        → residue_mapping.tsv (214)
                           ├─ iqtree3 (-m TEST; then --rate) → goal4_iqtree.* , goal4_iqtree_rates.rate
                           │    └─ goal4_iqtree_conservation.py → conservation_mapped_phylo.tsv (214)
                           └─ goal4_annotate.py (+P69441 JSON) → annotation_mapped.tsv (214)
RCSB 4AKE/1AKE (.pdb/.cif) ─ goal5_rsa.py (FreeSASA) → rsa_per_state.tsv (428)
                                                    → conservation_rsa_combined.tsv (214)
                           └─ mkdssp → goal5_work/{4AKE,1AKE}.dssp (not compared to anything)
```

---

## 7. Sequence Data and Evolutionary Analysis

### 7.1 Sequence acquisition

- **Purpose.** Assemble a high-confidence set of bacterial Adk orthologues.
- **Principle.** Restricting to Swiss-Prot (manually reviewed) entries trades breadth for annotation reliability.
- **Implementation [Verified].**
  - Query: `(taxonomy_id:2) AND (reviewed:true) AND (protein_name:"adenylate kinase" OR gene:adk)`.
  - The script sends one GET request to `https://rest.uniprot.org/uniprotkb/search` with `size=500` and parses the TSV (`scripts/curate_sequences.py:47–78`).
  - **There is no pagination**: the script does not follow UniProt's `Link: rel="next"` header.
- **Output.** `data/raw/uniprot_bacterial_adk_reviewed_20261129-075011.tsv` (500 rows; SHA-256 `2a76efe7…`, matching DS-001) and the regenerated FASTA (`93dbe840…`, matching DS-001 and RUN-002).
- **Known issues.**
  - (a) **Probable truncation.** 500 is UniProt's maximum page size, and getting exactly 500 records is the expected symptom of a capped query. [Inferred]
  - (b) An earlier FASTA writer duplicated each sequence (review finding 1). The bad copy survives as `data/reference/uniprot_bacterial_adk_reviewed_raw.fasta` (`abcd02b6…`, 252 kB vs 146 kB). `manuscript/Appendices.md` §A1 still cites that hash for the `data/raw/` file. [Contradiction]
  - (c) `docs/execution_steps.md` Goal 1 still names a non-existent `…073852` raw file. The manifest row for it was removed under review finding 2. [Contradiction]
  - (d) The original retrieval command was reconstructed after the fact (RUN-001 notes).

### 7.2 Curation (decision D2)

- **Rules.** Length 150–250 aa; Pfam PF00406 present; no non-standard or ambiguous residues; exact-duplicate sequences removed, keeping the first occurrence (`scripts/curate_from_raw.py`).
- **Result [Verified, RUN-003].** 500 entries → 389. Removed: 4 for length (3 fragments of 36–70 aa and 1 sequence of 253 aa), 0 lacking PF00406, 0 with ambiguous residues, and 107 exact duplicates.
- **Issues.**
  - "Keep first occurrence" makes the retained accession depend on UniProt's result ordering.
  - Collapsing duplicates removes identical sequences only; near-identical strain variants remain until CD-HIT.
  - The Appendices state "389 sequences from 389 distinct organisms". This was not verified here.

### 7.3 Redundancy reduction (decision D3)

- **Purpose.** Reduce over-representation of closely related sequences.
- **Principle.** CD-HIT greedy incremental clustering at a fixed identity threshold (`@Li2006CDHIT`, `@Fu2012CDHIT`).
- **Implementation.** `cd-hit -c 0.9 -n 5`. The command was **reconstructed, not preserved** (RUN-004 says CD-HIT was "not installed in this sandbox" at the time of recording; it is now installed in the conda environment). The pilot gave 90% → 277 clusters, 80% → 224 and 70% → 167.
- **Reference forcing [Verified].** P69441 is not a representative. It belongs to cluster 138 (representative A4W7F8, *Enterobacter*; P69441 at 95.79%), together with other *E. coli*, *Shigella* and *Salmonella* entries. `ensure_reference.py` appends P69441, giving 278 sequences. As a result the Enterobacterales clade is represented twice at more than 90% identity (A4W7F8 and P69441). This is a small, documented bias.
- **Taxonomic diversity [Doc, `reports/taxonomic_diversity.md`].** 278 distinct organism IDs; 207 distinct genera; the most common genus (*Clostridium*) makes up about 2.9%. This was assessed at organism and genus level only, with no lineage-level analysis.
- **Sensitivity datasets.** The CD-HIT-70% output is **not present** in `data/processed/`. The 80% pilot output is also absent. The "full pool" (389) exists. [Verified]

### 7.4 Multiple sequence alignment

- **Implementation.** `mafft --auto --thread 1 --reorder` (`scripts/run_goal4.sh:31`).
  - Per RUN-008 this was run at 14:53 using `tools/mafft-7.526` and `.venv`, **before** the conda environment existed (it was created at 15:06).
  - `docs/execution_steps.md` line 208 says Goal 4 "ran on `.conda/ak-conservation`". [Contradiction]
  - The alignment file's timestamp (14:52) shows it was not regenerated afterwards.
- **Output [Verified].** `adk_nr90_ref_mafft.fasta`: 278 sequences × 316 columns; overall gap fraction 0.341. Of the 316 columns, **102 have more than 50% gaps**. Of the 214 columns that contain a P69441 residue, 5 have more than 50% gaps.
- **Not recorded.**
  - The strategy `--auto` actually chose. With more than 200 sequences, MAFFT's documented heuristic would not choose L-INS-i. [Inferred]
  - Any per-region alignment-quality assessment, column scoring or trimming.
- **MUSCLE sensitivity.** Planned but not installed and not run.

### 7.5 Conservation estimation

**(a) Shannon-entropy baseline** (`scripts/goal4_conservation.py`) [Verified]
- Per-column entropy over the 20 standard amino acids, with gaps excluded from the frequencies.
- The baseline score is (log₂20 − H)/log₂20.
- There is no sequence weighting and no small-sample or gap correction. A column with 90% gaps and 10% identical residues therefore scores as perfectly conserved. Gap occupancy is recorded but **no gap-exclusion rule was set or applied**, although Goal 4 step 5 required one to be pre-registered.

**(b) Phylogeny-aware primary score via IQ-TREE 3.1.4 `--rate`** (decision D5, as executed)
- **Principle.** Fit a substitution model with rate heterogeneity (+I+Γ) on an ML tree, then compute each site's empirical-Bayes posterior mean rate. Lower rate means more conserved. The approach is close in spirit to Rate4Site / ConSurf (Mayrose et al. 2004), but uses only 4 Γ categories plus an invariant class, compared with Rate4Site's default of 16 categories.
- **What the files show [Verified]:**

| Artefact | Content |
|---|---|
| `goal4_iqtree.iqtree` (16:51) | ModelFinder, seed 354753: **best BIC = Q.YEAST+I+G4**; p_inv 0.0519; α 1.066; LG+I+G4 2nd; **BLOSUM62+F+I+G4 BIC 137103.7 vs best 135455.9** |
| `goal4_iqtree_rates.log` (16:46–16:47) | `-m BLOSUM62+I+G4 -t /tmp/opencode/iq/g4.treefile -n 0 --rate … -pre /tmp/opencode/iq/g4c`; seed 133784; **52/278 sequences fail the composition χ² test** |
| `goal4_iqtree_rates.rate` | Header references `/tmp/opencode/iq/g4.rate` (a different prefix from the log); 316 sites; rates 0–2.47; **15 sites with rate 0.00000** |
| `scripts/run_goal4.sh:50` | hard-codes `-m BLOSUM62+F+I+G4` |
| docs (`docs/execution_steps.md`, `manuscript/methods.md`, `manuscript/Appendices.md` B1) | "`-m TEST` … selected BLOSUM62+F+I+G4" |

- **Consequences.**
  - (1) The documented model-selection justification is false.
  - (2) The rates were not computed on the project's saved tree or with the model ModelFinder chose. The tree actually used is an unrecorded `/tmp` file.
  - (3) Recorded SHA-256s for `.rate`, `.treefile` and `conservation_mapped_phylo.tsv` (RUN-009) **do not match** the current files: current values `f4eea5ff…`, `dc11b8eb…` and `4e71c48f…` against recorded `136a5fa9…`, `04300dbc…` and `551556e1…`.
  - (4) **`conservation_score = 1/rate` turns every rate-0 site into NaN.** 14 of the 214 reference residues are affected: G7, G12, K13, G32, G56, D84, G85, R88, Q92, R119, R123, D158, D159 and R167. Every one has Shannon entropy 0, so every one is invariant. They are the most conserved positions, and a large share of the annotated catalytic set.
  - (5) Min–max normalisation of `1/rate` is dominated by extreme low-rate values: Met1 gets `conservation_norm = 1.0` from a rate of 0.158, which makes `conservation_norm` close to meaningless.
- Directionality is defined once ("higher = more conserved"), as specified.

### 7.6 Rate4Site 3.2 investigation (history; not integrated)

**Sources:** `~/.zsh_history` and `~/.local/share/Trash/info/*.trashinfo`, both outside the project. They were read narrowly, read-only. Some of the history inspection was later blocked by a permission control, so this timeline may be incomplete.

| Time (2026-11-29) | Event |
|---|---|
| 15:27 | `rate4site.3.2.source.zip` saved to `~/Downloads` (303 files, `sourceMar09/`, dated 2006–2009) |
| 15:29–15:36 | Source unpacked to `tools/rate4site.3.2.source/` and inspected: Makefile / Makefile_slow, `DOUBLEREP` conditional compilation, `doubleRep`, `MDOUBLE` typedefs, option parsing |
| 15:53 | Source copied to a disposable `/tmp/rate4site-standard.*` directory; standard `make` attempted |
| 15:55–16:00 | Build copy patched for modern C++ (source tree left untouched): `*_errorOut != cerr` → `_errorOut != &cerr` (`errorMsg.cpp`); stream-against-`NULL` checks → `!stream` (`someUtil.cpp`, `rate4siteOptions.cpp`, `fromInstructionFile.cpp`) |
| 16:06–16:08 | Clean rebuild; an executable was produced |
| 16:11–16:16 | Smoke tests (`-h`, invalid option, missing input file); then the two unconditional `assert(0)` calls in `errorMsg.cpp` were removed so errors exit with a code rather than abort |
| 16:16–16:18 | Code read: option parsing, output writers, amino-acid mapping, FASTA parser, minimum-taxa checks |
| 16:21:36 | `rm -rf tools/rate4site.3.2.source /tmp/rate4site-standard.*`; `rm -f r4s.res r4sOrig.res TheTree.txt` (Rate4Site's default output names, in the project root) |
| 16:26–16:30+ | IQ-TREE installed into the conda env (an `iqtree=2.4.0` attempt and channel search; 3.1.4 ended up installed per `.conda/ak-conservation/conda-meta/iqtree-3.1.4-h8471819_0.json`) |
| 18:08 | Archive moved to Trash |

**Assessment:**
- The compatibility problems were the usual ones for pre-C++11 code. Comparing stream objects and testing streams against `NULL` relied on `operator void*`, which C++11 replaced with `explicit operator bool`. The fixes applied are the standard, semantics-preserving ones. The `assert(0)` removal changes error-path behaviour only.
- **No evidence was found that the patched Rate4Site was run on the project alignment, or that its output was compared with IQ-TREE or ConSurf.** The deletion of `r4s.res`/`TheTree.txt` from the project root shows it was run at least once from there, on an input that could not be determined. [Inferred]
- The binary's compiler and flags were not recorded. The conda environment contains no compiler packages, so the system toolchain was presumably used. [Inferred]
- The documents say only "Rate4Site replaced by IQ-TREE 3". **No decision record covers this change.** `reports/reviews/implementation-approvals.md` approves "phylogeny-aware primary" without naming a tool. [Verified]
- Compiling and smoke-testing Rate4Site establishes only that it builds and that its command-line interface responds. It says nothing about numerical correctness under a modern compiler; the code has a custom floating-point representation (`doubleRep`) whose behaviour may depend on compiler and flags.

---

## 8. Protein Structure and Solvent Accessibility Analysis

### 8.1 Structure selection and preparation (decisions D4 and D10)

- **Selection [Verified].** 4AKE (open, apo; 2.20 Å) and 1AKE (closed, Ap5A / PDB component AP5; 2.00 Å), both *E. coli* K-12, chain A, downloaded from RCSB. SHA-256s match `manifests/structures.tsv` (STR-001/002) and RUN-006.
- **Sequence identity [Verified].** The chain A CA sequence of both 4AKE and 1AKE (residues 1–214) is **identical** to the P69441 UniProt sequence. Residue mapping is therefore trivially one-to-one, as documented.
- **Preparation (`scripts/goal5_rsa.py:prep_chainA`) [Verified].**
  - Keeps `ATOM` records for chain A with altloc blank or `A`; drops every `HETATM`, so ligands and waters are removed.
  - Writes `goal5_work/*_chainA_nolig_altloc.pdb`, which contain 0 HETATM records.
  - No modelling is done; no residues or atoms are missing (doc claim, consistent with the 214 residues found).
- **Undocumented nuance [Verified].** The 4AKE PDB header states *author-determined biological unit: DIMERIC*, while 1AKE's says *MONOMERIC*. Adk is generally described as monomeric, and computing SASA on isolated chain A is the conventional choice. The decision is still not recorded, and it determines how surface residues at the crystallographic interface are treated.

### 8.2 SASA and RSA (decision D6)

- **Principle.** SASA is the surface traced by a probe sphere (1.4 Å for water) rolled over van der Waals spheres (Lee & Richards 1971; Shrake & Rupley 1973). RSA normalises SASA by the residue type's maximum.
- **Implementation [Verified].**
  - FreeSASA 2.2.1 Python module with default `Parameters()`, which means the Lee–Richards algorithm, 1.4 Å probe and FreeSASA's default ProtOr classifier. The defaults were not set explicitly in code; the probe value is read back.
  - Per-residue `total` area divided by the **Tien et al. 2013 theoretical MaxASA**, hard-coded. The values match the published theoretical scale as far as this inspection can tell.
  - FreeSASA's own `relativeTotal` is also written out.
  - Classes: buried < 0.10; 0.10 ≤ partial ≤ 0.25; exposed > 0.25.
  - ΔRSA = RSA_open − RSA_closed.
- **Outputs.** `rsa_per_state.tsv` (428 rows = 214 × 2). Class counts — **pipeline output only, not validated** — are: 4AKE 61 buried / 36 partial / 117 exposed; 1AKE 64 / 49 / 101.
- **Defects in `conservation_rsa_combined.tsv` [Verified].**
  - The `domain` column is empty in all 214 rows, because the conservation input has no domain column.
  - `qc_flag` is hard-coded to `PASS`.
  - The 14 NaN-conservation rows are `included=yes`.
  - Goal 5 has no run log, no `runs.tsv` entry and no dataset-manifest rows.
- **Methodological caveat.** Tien et al.'s MaxASA values were derived with their own SASA method and radii. Combining them with FreeSASA's Lee–Richards/ProtOr areas introduces a small systematic inconsistency. The usual remedy is to cite the convention or run an MaxASA-scale sensitivity analysis, which the project plans (Goal 7).

### 8.3 DSSP / mkdssp cross-check

- mkdssp 4.6.1 was run on the mmCIF files, and `goal5_work/{4AKE,1AKE}.dssp` exist and are valid DSSP output.
- **No code compares the DSSP ACC column with the FreeSASA values**, so the "cross-check" exists only on paper. [Verified]
- Secondary structure is correctly excluded as a metric (scope).
- `manifests/test-fixtures.txt` records a functional smoke test of mkdssp and FreeSASA on 1UBQ (76 residues each). It is not a research dataset.

---

## 9. Statistical Analysis and Interpretation

**Status: fully pre-specified (decision D7), not implemented, no outputs.** [Doc; Verified no code]

| Hypothesis | Pre-registered test | Effect size / output | Notes |
|---|---|---|---|
| Secondary Q1 / H1 | Spearman ρ(conservation, RSA_4AKE), overall and per domain | ρ, 95% CI, n, p | Expected negative |
| H1 | Mann–Whitney U, buried vs exposed (partial excluded; 3-class summary) | rank-biserial / Cliff's δ + CI | Per domain + overall |
| H2 | Annotated vs remaining conservation: permutation (label shuffle) or Mann–Whitney U; membership enrichment of conserved-exposed set: permutation + odds ratio | per annotation family | "Highly conserved" = top quartile |
| H3 | Descriptive "accessibility-sufficiency" assessment; stratification with vs without annotation | — | No model fitting |
| All | Benjamini–Hochberg FDR per hypothesis family | — | Confounders restricted to domain, gap occupancy and annotation strata |

**Annotation inputs (`annotation_mapped.tsv`) [Verified]:**
- 27 "functionally annotated" residues and 68 "dynamics-associated" residues, overlapping at 11.
- "Dynamics-associated" means **every NMP (30) + LID (38) residue**. It is domain membership, not residue-specific evidence. 57 of the 68 carry evidence tier `none`.
- `interaction_surface` is `not_assessed` for every residue.
- `hinge` is a heuristic: the 4 glycines in the LID, flagged `hint;verify`.
- Residues that are **not** binding sites are coded `not_assessed` rather than `no`, which conflates "known negative" with "unknown".
- Literature-derived catalytic positions are hard-coded and tiered `annotation`.

The Introduction describes these sets accurately and limits their use.

**Interpretive framing [Doc].** All results are to be described as associations. Conservation is not taken as proof of function, and conformational context is used for interpretation rather than measured.

---

## 10. Computational Architecture and Environment

**Layout:**
- `configs/` — environment spec
- `data/{raw,processed,reference}/`
- `docs/`
- `logs/` — `RUN-*.log`, JSON
- `manifests/` — datasets, structures and runs as JSON-lines files named `.tsv`; schemas; locks
- `manuscript/`
- `reports/` — taxonomic diversity, reviews
- `scripts/`
- `literature/review/references.bib`
- `tools/` — standalone MAFFT 7.526
- `.tools/bin/micromamba`
- `.conda/ak-conservation` — the project environment
- `.venv` — legacy Python 3.15.2 venv
- `figures/`, `tests/`, `research/` — empty

**Environment management strategy [Doc, Verified]:**
- A project-local **micromamba 2.10.0** binary creates a prefix environment at `.conda/ak-conservation`, using conda-forge + bioconda with strict channel priority. Per the shell history, it was created at 15:06 with `micromamba create --prefix … --file configs/environment.yml --channel-priority strict`.
- No system conda and no sudo are used.
- A legacy **`.venv`** (Python 3.15.2; numpy 2.5.5, scipy 1.18.1, pandas 3.1.1, biopython 1.88, pytest 9.2.0; `requirements.lock`) is kept "untouched" but **was used for RUN-001–RUN-008**, which includes the MSA and Shannon scoring.
- A standalone **MAFFT 7.526** build sits in `tools/mafft-7.526`, with a symlink in `tools/bin/`. It is the fallback in `run_goal4.sh` and was the MAFFT actually used for the alignment.

**Platform:** Fedora Linux 45, kernel 7.3.6, x86_64 (`manifests/software-versions.md`). The IQ-TREE log reports a 12-core AVX-512 host. All conda packages are `linux-64`, so the lock is not portable to macOS, Windows or aarch64.

**Python:** 3.11.16 (conda-forge) in the project environment. A system Python 3.15.2 is used by the early run logs.

**Version control:** **none**. There is no `.git` directory, although a `.gitignore` exists. [Verified]

---

## 11. Software Dependencies and Their Roles

### 11.1 Scientific and command-line tools

| Function | Tool | Version (resolved) | Channel | In `environment.yml`? | In conda manifests? | Use in project |
|---|---|---|---|---|---|---|
| Redundancy reduction | CD-HIT | 4.8.1 (`h5ca1c30_13`) | bioconda | yes (unpinned) | yes | D3; original run predates env |
| MSA | MAFFT | 7.526 (`h4bc722e_0`) | conda-forge | yes (unpinned) | yes | Env copy smoke-tested; **alignment produced with `tools/mafft-7.526`** |
| MSA sensitivity | MUSCLE | — | — | **no** | **no** | Planned only |
| Phylogeny + site rates | IQ-TREE | 3.1.4 (`h8471819_0`, conda-meta) | bioconda (inferred) | **no** | **no** | Primary conservation (D5) |
| Site rates (historical) | Rate4Site | 3.2 source | — | no | no | Built and deleted (§7.6) |
| SASA | FreeSASA (C lib) + freesasa-python | 2.2.1 | conda-forge | yes (`freesasa`) | yes | Goal 5 primary |
| SASA cross-check | DSSP / mkdssp | 4.6.1 (`np2py311…`) | conda-forge | yes (`dssp`) | yes | Ran; no comparison |
| Text processing (MAFFT dep.) | gawk | 5.4.2 | conda-forge | transitive | yes | — |

### 11.2 Python libraries (project environment)

| Function | Package | Version | Use in current code |
|---|---|---|---|
| Sequence I/O | biopython | 1.88 | **Not imported** by any script (custom FASTA parsers used) |
| Numerics | numpy / scipy | 2.4.6 / 1.17.1 | Not imported by current scripts; intended for Goal 6 (Spearman, Mann–Whitney U, permutation) |
| Tables | pandas | 3.1.1 | Not imported; intended for Goal 6 |
| Statistics | statsmodels | 0.15.0 | Intended for BH-FDR (`multipletests`) |
| ML library | scikit-learn | 1.9.1 | No stated use; **in tension with the "no predictive modelling" scope** unless used only for utilities |
| Plotting | matplotlib / seaborn | 3.11.2 / 0.13.2 | Figures not yet produced |
| Config / testing | PyYAML / pytest | 6.0.3 / 9.2.0 | No tests exist |
| BLAS | libopenblas | 0.3.34 (pthreads) | Threading may affect bit-level reproducibility of numerics |

### 11.3 Notable transitive dependencies

- The `matplotlib` metapackage pulls in **pyside6 6.12 / qt6-main**, **libllvm23** and **libclang** (a GUI stack). `matplotlib-base` would avoid it.
- **`libpython 3.14.10` (`cp314`) and `icu 79.1` (`py314…` build string)** are present in a Python 3.11 environment. This is unusual. It is probably pulled in by a dependency, has no known functional effect, and is worth a check. [Inferred]
- `libboost-python` (py311) is a DSSP dependency.

### 11.4 Discrepancies between the specification and the manifests [Verified]

| # | Discrepancy | Impact |
|---|---|---|
| 1 | `configs/environment.yml` pins only `python=3.11`; every other package is unpinned | Re-solving gives different versions |
| 2 | IQ-TREE 3.1.4 is installed (conda-meta) but absent from `environment.yml`, `conda-linux-64-packages.txt` and `conda-linux-64.explicit.txt` (captured 15:18, before the ~16:30 install) | **The primary conservation tool is not reproducible from the records**; the docs nonetheless call these files "pinned/locked" |
| 3 | `conda-linux-64.explicit.txt` starts with a "List of packages…" banner instead of `@EXPLICIT` and has no `#md5`/`sha256` suffixes | Probably not directly usable with `micromamba create --file`, and package integrity is unverifiable (not tested here) |
| 4 | `data/reference/environment.yml` (older) differs: `python>=3.10,<3.12`, adds the `defaults` channel, `yaml` and `pip-tools`, and still says "D5/D6 pending" | Two divergent specs; `data/reference/README.md` presents the old one as the environment |
| 5 | `software-versions.txt` records numpy 2.4.6 / scipy 1.17.1, while RUN-008 records numpy 2.5.5 / scipy 1.18.1 (`.venv`) | Different interpreters and library versions within one pipeline |
| 6 | `manifests/SHA256SUMS` covers only the environment files and fixtures, not the data or the IQ-TREE install | Partial integrity coverage (all 5 listed files verify OK) |
| 7 | `software-versions.md` lists MUSCLE and ConSurf, neither of which is installed | Documentation overstates the toolset |

---

## 12. Reproducibility and Data Provenance

**Strengths [Verified]:**
- Append-only JSON-lines manifests for datasets (DS-001–004, REF-001–005), structures (STR-001/002) and runs (RUN-001–009), each with a schema.
- Per-run JSON logs with SHA-256 checksums of inputs and outputs.
- Raw downloads kept, with retrieval dates and source URLs.
- A UniProt P69441 snapshot is frozen with its hash (`lastAnnotationUpdateDate` 2026-11-04).
- Decision records and a review trail in `reports/reviews/`.
- Honest flags on reconstructed commands (RUN-001, RUN-004).

**Checksum verification (this inspection):**

| File | Recorded | Current | Match |
|---|---|---|---|
| raw TSV / raw FASTA | DS-001 | same | ✅ |
| curated 389 / nr90 277 / nr90_ref 278 | DS-002/003/004 | same | ✅ |
| MSA, `conservation_mapped.tsv`, `residue_mapping.tsv`, `annotation_mapped.tsv` | RUN-008 | same | ✅ |
| 4AKE/1AKE pdb+cif, P69441 JSON | RUN-006/007, STR-* | same | ✅ |
| `goal4_iqtree.model.gz` | RUN-009 | same | ✅ |
| `goal4_iqtree_rates.rate` | `136a5fa9…` | `f4eea5ff…` | ❌ |
| `goal4_iqtree.treefile` | `04300dbc…` | `dc11b8eb…` | ❌ |
| `conservation_mapped_phylo.tsv` | `551556e1…` | `4e71c48f…` | ❌ |
| Goal 5 outputs (`rsa_per_state.tsv`, `conservation_rsa_combined.tsv`, `goal5_work/*`) | not recorded | — | ⚠️ no record |

**Weaknesses:**
- No version control, so there is no code-version anchor. The Goal 8 acceptance criterion, that any result can be traced "to raw accession **and code version**", cannot currently be met.
- `random_seed` is empty in RUN-008/009, although the IQ-TREE outputs record seeds 354753 and 133784. The IQ-TREE command does not set `-seed`.
- `duration_seconds: 0` and date-only timestamps in the logs.
- Intermediate IQ-TREE work was done in `/tmp/opencode/iq/` and only partly copied back. The tree used for the site rates is not in the project.
- `scripts/run_goal4.sh` masks failures with `|| true` (QC, both IQ-TREE phases) and hard-codes the phase-2 model instead of reading the phase-1 result.
- `scripts/curate_from_raw.py` and `curate_sequences.py` append to the manifest every time they run, so re-running them creates duplicate rows.
- `data/` and `logs/` are git-ignored (by design), so data archiving needs a separate mechanism (e.g., a Zenodo deposit) before publication.
- Earlier project documentation was moved to Trash at about 02:10 on 2026-11-29: the root `README.md`, `LICENSE`, `CITATION.cff`, `CONTRIBUTING.md`, `CHANGELOG.md`, `docs/{PROJECT_SCOPE,WORKFLOW,GATES,SCIENTIFIC_RULES,VALIDATION_SPECIFICATION,DATA_AND_REPRODUCIBILITY}.md`, `decisions/DECISION_{LOG,MATRIX}.md`, `agents/`, and the literature-review drafts. The project now has **no root README, no licence and no citation file**. Those trashed files were not read for this report.

---

## 13. Current Implementation and Project Status

| Component | Implemented | Executed | Validated | Documented accurately | Notes |
|---|---|---|---|---|---|
| UniProt retrieval | ✅ | ✅ | ⚠️ | ⚠️ | Non-paginated; probable truncation |
| D2 curation | ✅ | ✅ | ✅ (reproduces 389; RUN-003) | ✅ | |
| CD-HIT-90% | external | ✅ | ⚠️ (command reconstructed) | ✅ | |
| CD-HIT-70% / 80% sensitivity | — | ❌ | — | ⚠️ docs say "retained" | Not on disk |
| Reference forcing | ✅ | ✅ | ✅ | ✅ | |
| Taxonomic diversity | (ad hoc) | ✅ | partial | ✅ | No script in `scripts/` |
| Structure download / selection | ✅ | ✅ | ✅ | ✅ | 4AKE "dimeric" header undocumented |
| MAFFT MSA | ✅ | ✅ | ❌ (no quality assessment) | ⚠️ env misreported | |
| Shannon baseline | ✅ | ✅ | ⚠️ | ✅ | Unweighted; gaps ignored |
| IQ-TREE site rates | ✅ | ✅ | ❌ | ❌ | Model mismatch; provenance broken; NaN bug |
| Residue mapping | ✅ | ✅ | ✅ (identity verified here) | ✅ | |
| Annotation table | ✅ | ✅ | ⚠️ | ✅ (Introduction) | Coarse dynamics set; `not_assessed` semantics |
| FreeSASA RSA (both states), ΔRSA | ✅ | ✅ | ❌ | ❌ ("not executed") | No log; domain column empty |
| DSSP cross-check | partial (files only) | ✅ | ❌ | ⚠️ | No comparison |
| Goal 6 statistics | ❌ | ❌ | — | pre-registered | |
| Goal 7 QC / sensitivity | ❌ | ❌ | — | pre-registered | |
| Figures | ❌ | — | — | — | `figures/` empty |
| Tests | ❌ | — | — | — | `tests/` empty |
| Independent review (D9) | first review only | — | conditional | ✅ | Reviewer is an AI model |

**Overall maturity:** design and pre-registration are mature. Data acquisition and structures are complete. Conservation is complete but defective. RSA exists but has not been validated. Statistics, sensitivity analyses, figures, tests and version control are absent.

---

## 14. Known Issues and Outstanding Decisions

### 14.1 Technical issues, ranked by severity

| # | Issue | Severity | Evidence |
|---|---|---|---|
| T1 | Invariant residues get NaN conservation (`1/rate`, rate 0); 14 key residues `NO_RATE` but `included=yes` | **Blocker** | `scripts/goal4_iqtree_conservation.py:82`; `conservation_mapped_phylo.tsv`; `conservation_rsa_combined.tsv` |
| T2 | IQ-TREE model and tree used for the rates ≠ documented ≠ ModelFinder best; rate file comes from an unrecorded `/tmp` run; checksums mismatch | **Blocker** | §7.5 table |
| T3 | Goal 5 executed with no run record; docs claim it was not executed | Major | `data/processed/rsa_per_state.tsv` etc. |
| T4 | Environment spec and locks omit IQ-TREE; spec unpinned; explicit lock malformed | Major | §11.4 |
| T5 | UniProt query probably truncated at 500 | Major (sampling) | `scripts/curate_sequences.py:47–53` |
| T6 | No version control | Major | no `.git` |
| T7 | No gap/occupancy exclusion rule set or applied; 102/316 columns are >50% gaps | Major (pre-registration gap) | `conservation_mapped.tsv` |
| T8 | `domain` empty in the combined table; `qc_flag` hard-coded `PASS` | Moderate | `scripts/goal5_rsa.py:180–181` |
| T9 | `|| true` masks failures in `run_goal4.sh`; phase-2 model hard-coded | Moderate | `scripts/run_goal4.sh:35,48,50` |
| T10 | DSSP cross-check not implemented as a comparison | Moderate | `scripts/run_goal5.sh:23–28` |
| T11 | CD-HIT-70% sensitivity dataset and MUSCLE not produced or installed | Moderate | §7.3, §11 |
| T12 | Bibliography: duplicate entries (`Adkar2016/2017`, `McKinney2010pandas`/`mckinney2010`, `Seabold2010Statsmodels`/`seabold2010`, `Pedregosa2011ScikitLearn`/`scikit-learn`, `Touw2015DSSP`/`Touw2015PDB`); malformed fields (e.g., `Berry1994Closed`, `Mueller1992Ap5A` have volume and pages inside `year`); many missing years and DOIs; `methods.md` attributes IQ-TREE 3.1.4 to `@Nguyen2015IQTREE` (IQ-TREE 1) | Minor (pre-publication) | `literature/review/references.bib` |
| T13 | ModelFinder citation (Kalyaanamoorthy et al. 2017) required by IQ-TREE but not in the bibliography; DSSP 4 reference printed by mkdssp (Hekkelman et al. 2025) not in the bibliography | Minor | `goal4_iqtree.iqtree`; DSSP header |
| T14 | No root README, LICENSE or CITATION (trashed) | Minor | §12 |

### 14.2 Documentation contradictions

| # | Contradiction | Sources |
|---|---|---|
| C1 | "Stopped before Goal 5" vs Goal 5 outputs on disk | `docs/execution_steps.md` Goal 5 §3 & end; `scripts/README.md`; `manuscript/methods.md`; `manuscript/Appendices.md` B; `manifests/software-versions.md` vs `data/processed/` |
| C2 | Phylogeny-aware scores "not produced" (Intro) vs "produced" (methods / execution_steps) | `manuscript/Introduction…` ("Research Gap…", last paragraph) vs `manuscript/methods.md` |
| C3 | `methods.md` "Software environment": no environment, no tools — vs the same file's "Goal 4 executed (finding-6 closed)" and `software-versions.md` | `manuscript/methods.md` |
| C4 | "`-m TEST` selected BLOSUM62+F+I+G4" vs Q.YEAST+I+G4 in the IQ-TREE report; BLOSUM62+I+G4 in the rate log | docs vs `data/processed/goal4_iqtree.iqtree`, `goal4_iqtree_rates.log` |
| C5 | Goal 4 "ran on `.conda/ak-conservation`" vs RUN-008 `.venv + tools/mafft` | `docs/execution_steps.md:208` vs `logs/RUN-008.log` |
| C6 | Raw FASTA hash `abcd02b6…` (the defective version) vs `93dbe840…` | `manuscript/Appendices.md` A1 vs `manifests/datasets.tsv` |
| C7 | Raw file `…073852` cited | `docs/execution_steps.md` Goal 1 vs disk / `d9-review` finding 2 |
| C8 | "Approver name TBD" vs "Approver: Alex" | `docs/execution_steps.md` Goal 2 vs `reports/reviews/d3-cdhit90-signoff.md` |
| C9 | "207 orgs" vs 278 organisms / 207 genera | `docs/execution_steps.md:208`, RUN-008 (`distinct_org` actually counts genera — `goal4_qc.py:26`) vs `reports/taxonomic_diversity.md` |
| C10 | `data/reference/README.md`: 277 is the "primary analysis set" (now 278); structures "not included here" (now present in `data/reference/structures/`); references the older `environment.yml` | `data/reference/README.md` |
| C11 | `methods.md` "Data availability": CD-HIT-70% output "retained" — not on disk | `manuscript/methods.md` |
| C12 | `reports/taxonomic_diversity.md`/RUN-004: CD-HIT "not installed" — now installed | status drift |

### 14.3 Outstanding decisions

Documented as open:
- D9 final sign-off before Gate F; the human reviewer's name is to be recorded by the owner (`docs/execution_steps.md` §6; `reports/reviews/d9-review-2026-11-29.md`).
- `docs/execution_steps.md` Goal 6 still says "Decision pending: final approval of … (D7)", while §6 lists D7 as completed (another minor contradiction).

Not documented, but needed [Rec]:
1. Choice of tool and model for phylogeny-aware conservation, with a recorded decision and a fixed tree, model and seed.
2. How invariant sites are scored.
3. A numeric gap/occupancy exclusion threshold.
4. Whether to paginate and re-run the retrieval, or document the cap.
5. Isolated chain A vs crystallographic assembly for 4AKE.
6. Encoding of annotation negatives (`no` vs `not_assessed`).
7. Whether the 68-residue domain-membership set is an acceptable "dynamics" class for H2.
8. Whether an AI reviewer satisfies the D9 independence requirement.

---

## 15. Critical Scientific and Technical Assessment

### 15.1 Sequence sampling and redundancy reduction
- **Truncated or ordered sampling.** If the query returned more than 500 hits, the 500 kept are those UniProt ranked first, not a random or taxonomically balanced subset. This can skew clade composition. *Fix:* paginate (cursor/`Link` header) or use the `stream` endpoint; record the total hit count; re-run D2 and D3. [Rec]
- **Swiss-Prot ascertainment bias.** Reviewed entries over-represent model organisms and pathogens. That is acceptable but should be stated, which the project partly does through decision D2.
- **CD-HIT-90% leaves strong phylogenetic structure.** This is acknowledged. A phylogeny-aware score addresses it only if the tree is sound. Shannon entropy needs sequence weighting (e.g., Henikoff & Henikoff 1994) to be a fair baseline. [Rec]
- **Reference forcing** duplicates an Enterobacterales lineage at >95% identity. The effect is minor; it could be tested by scoring with A4W7F8 in place of P69441 (mapping is identical over the aligned core). [Rec]
- **Paralogue and family contamination.** PF00406 also covers related NMP kinases. Filtering on the "adenylate kinase" name or gene plus PF00406 is reasonable, but no check excludes mis-annotated entries or other NMP kinases. A quick check is outlier detection on pairwise identity to P69441 or tree long branches. [Rec]

### 15.2 Alignment quality
- 102/316 columns are more than 50% gaps, consistent with LID-length heterogeneity (long vs short LID). In those regions, conservation is estimated from a subset of sequences, in alignment-sensitive positions. *Fix:* report per-column occupancy beside every score; pre-register an occupancy threshold; check LID/NMP alignment, e.g., with MAFFT L-INS-i or a structure-guided alignment, or a column-reliability score such as GUIDANCE-style or trimAl/Gblocks-type diagnostics. [Rec]
- 52 sequences fail IQ-TREE's composition test. Compositional heterogeneity can distort branch lengths and therefore rates. This is worth stating and possibly testing with a model sensitivity analysis.

### 15.3 Interpreting conservation scores
- **Model dependence** is acknowledged, but the actual model–tree combination used is not the one documented (T2).
- **Invariant sites** need a defined, finite, monotone score. Use `−rate`, rank-based scores, or IQ-TREE `--mlrate`, or treat rate-0 as the maximum conservation score. Because Spearman and Mann–Whitney tests are rank-based, any strictly decreasing transform of the rate gives identical inference, so `1/rate` is unnecessary.
- **Coarse discretisation.** With +G4 (plus +I), posterior mean rates are bounded (maximum 2.47) and coarse, which produces many ties and makes "top quartile" ill-defined at the threshold. Consider +G8/+G16 or FreeRate (+R) as a sensitivity analysis, and a pre-registered tie-handling rule. [Rec]
- **Functional annotation is partly circular.** Motifs such as the P-loop and DGFPR were historically identified *because* they are conserved. H2 tests of "annotated residues are more conserved" are therefore partly tautological. Treat them as validation, not discovery, as the Introduction already partly does. [Rec]

### 15.4 Structural coverage and mapping
- Mapping is trivially correct (identical sequences) [Verified]. However, conservation at alignment columns that do not occur in *E. coli* (insertions in other species) is discarded. The results describe *E. coli*-anchored positions only.
- A single reference state (open apo 4AKE) means residues at the NMP/LID–CORE interfaces and the substrate cleft appear *exposed* in the open state but are buried in the closed state. This feeds directly into H2: many binding residues will fall in the "conserved-exposed" set partly *because* the open state was chosen. The ΔRSA context helps, but the reference choice should be prominent in the interpretation, and the planned closed-state sensitivity analysis should be treated as essential. [Rec]

### 15.5 SASA and normalisation
- The MaxASA scale and SASA algorithm are mismatched (§8.2). RSA values above 1 are possible but none are flagged here. Terminal residues inflate RSA.
- Threshold sensitivity (0.10/0.25 cut-offs) is pre-registered, which is good.
- Algorithm parameters (Lee–Richards slices, classifier) should be set explicitly in code, not left to defaults.

### 15.6 Statistical confounders and dependence
- **Non-independence of residues.** Neighbouring residues share structural environment and alignment uncertainty. With n ≈ 200, nominal p-values from Spearman, Mann–Whitney U or label-shuffling permutation are anti-conservative. *Mitigation within scope:* emphasise effect sizes and CIs (already planned); consider block or segment permutation along the sequence. [Rec]
- **Residue-type composition.** Hydrophobic residues are both buried and substitution-constrained, and Gly/Pro are conserved for backbone reasons. The confounder policy excludes stratification by amino-acid type. This is a scope decision, but it limits causal reading of H1, and should either be revisited or listed as a limitation. [Rec; needs a project decision]
- **Domain–conservation–RSA coupling.** The LID is mobile, gap-rich and exposed. Per-domain analysis is planned; the domain column must first be fixed (T8).
- **Multiplicity.** BH-FDR per family is reasonable; the family definitions should be fixed before running.

### 15.7 Reproducibility and software
- The run log shows the pipeline was stitched together across three interpreters (system 3.15, `.venv` 3.15, conda 3.11) and two MAFFT copies.
- Interactive `/tmp` IQ-TREE runs replaced the scripted path.
- Without version control and a complete lock, a reviewer cannot rebuild the environment or recover code versions.
- The legacy Rate4Site build shows the risk of compiler-dependent behaviour. If Rate4Site (or ConSurf, which uses it) is used as a sensitivity comparator, a container or the bioconda `rate4site` package (if available; not checked) would be safer than a locally patched 2009 source tree. [Rec]
- **Governance.** Approvals are recorded from chat messages ("Step 1: approval given"), and the "independent reviewer" is a separate AI model. This is honest and documented, but for publication-grade independence D9 should include a human reviewer outside the execution loop.

---

## 16. Future Development Roadmap

### 16.1 Documented plans (from `docs/execution_steps.md` Goals 6–8)
1. Goal 6: build the residue-level table and run H1 (Spearman, Mann–Whitney U), H2 (permutation and enrichment) and H3 (descriptive), with BH-FDR.
2. Goal 7: run QC (data, sequence, alignment, structure, mapping, annotation, statistics) and the pre-registered sensitivity analyses:
   - redundancy threshold (90 / 70 / full pool);
   - conservation metric;
   - alignment tool (MAFFT vs MUSCLE);
   - structure state and MaxASA scale;
   - RSA thresholds;
   - "highly conserved" threshold;
   - domain stratification;
   - annotation inclusion;
   - gap occupancy.
3. Goal 8: complete provenance, obtain the final D9 review sign-off, then pass Gate F before any external claim.
4. Figures (`manuscript/Appendices.md` C1): conservation vs RSA, open vs closed, domain stratifications.

### 16.2 Recommended roadmap [Rec], ordered by dependency

| Priority | Work item | Depends on | Rationale |
|---|---|---|---|
| P0 | Put the project under git; commit code, docs and manifests (data stays ignored) | — | Code-version traceability (Goal 8 acceptance) |
| P0 | Reconcile all documentation with on-disk state (C1–C12); record a Goal 5 run (RUN-010) or mark its outputs provisional | — | Every later step relies on accurate state |
| P0 | Fix the environment record: add `iqtree` (and `muscle`, if kept) to `environment.yml`, pin versions, regenerate a proper `@EXPLICIT` lock with hashes (`micromamba env export --explicit --md5` or similar), update SHA256SUMS | — | Reproducibility of the primary tool |
| P1 | Decide and record the phylogeny-aware method: IQ-TREE model (use the ModelFinder result or justify an override), rate categories, fixed seed (`-seed`), tree path inside the project; re-run fully scripted via `run_goal4.sh` without `|| true`; record RUN-xxx with checksums | P0 | Fixes T2 |
| P1 | Fix scoring of invariant sites (finite monotone transform; drop or replace min–max normalisation); regenerate `conservation_mapped_phylo.tsv` and the combined table; add a check that no reference residue is NaN | P1 model | Fixes T1 |
| P1 | Pre-register a gap/occupancy threshold; add Henikoff-weighted Shannon (or document unweighted) | P0 | Fixes T7 |
| P1 | Decide on retrieval completeness: paginate and compare hit counts; if the set changes, re-run Goals 1–2 | P0 | Fixes T5; affects everything downstream |
| P2 | Fix `goal5_rsa.py`: join domain from the annotation table; real QC flags; explicit FreeSASA parameters; record the chain/assembly decision; implement the FreeSASA-vs-DSSP ACC comparison (agreement statistic, not a new metric) | P1 | Fixes T8, T10 |
| P2 | Generate the sensitivity datasets: CD-HIT-70% (and 80%), MUSCLE alignment, alternative models | P0 | Needed before Goal 7 |
| P2 | Add minimal tests (`tests/`): FASTA parsing, mapping identity, no NaN in included rows, RSA range, class thresholds | P1 | Guard against regressions like T1 |
| P3 | Implement Goal 6 exactly as pre-registered; freeze the analysis plan with a timestamp/commit *before* the first run | P1–P2 | |
| P3 | Goal 7 sensitivity and QC; Goal 8 review with a human independent reviewer | P3 | Gate F |
| P4 | Manuscript: clean the bibliography (T12–T13), add a data-availability deposit, README, LICENSE, CITATION | P3 | Publication readiness |

### 16.3 Possible extensions (speculative; **not** project objectives; several are outside the current scope)
- Compare against ConSurf-DB profiles for 4AKE/1AKE as an external benchmark (`@Goldenberg2008`, `@Chorin2019`). This is consistent with ConSurf's documented role as a "literature comparator".
- Multi-structure RSA across bacterial Adk homologue structures (e.g., *B. pseudomallei*, `@Buchko2010Structural`) to address the single-structure limitation.
- Population-constraint data (`@MacGowan2024A`), or deep-mutational / large-scale enzymology data (`@Muir2025Evolutionary-scale`), as orthogonal functional evidence.
- Packing density, contacts, or residue-type stratification. These are **explicitly excluded** by the current scope and would require a scope change.

---

## 17. Recommended Immediate Next Steps

The project's own documents say to proceed to Goal 6. This inspection recommends **not** starting Goal 6 until steps 1–6 below are done, because the current conservation table would bias every planned test. [Rec]

1. **Freeze the current state.** Run `git init`, then commit scripts, docs and manifests. This makes all later fixes traceable.
2. **Update the status documents** — `docs/execution_steps.md`, `scripts/README.md`, `manifests/software-versions.md`, `manuscript/methods.md`, `manuscript/Appendices.md` and `data/reference/README.md`:
   - Goal 5 outputs exist but are unvalidated.
   - The documented IQ-TREE model claim is incorrect.
   - The RUN-009 checksums are stale.
   - Rate4Site was investigated and abandoned; add a short decision record with the rationale.
3. **Complete the environment record** so that IQ-TREE 3.1.4 appears in the spec and the lock. Generate a valid explicit lock.
4. **Re-run phylogeny-aware scoring reproducibly.** Use the decided model, a fixed seed, a project-local tree, and no `/tmp` paths. Fix the invariant-site scoring. Assert that all 214 reference residues have finite scores.
5. **Re-run Goal 5** through `run_goal5.sh`, with the domain-column fix and a run record. Then compare FreeSASA with DSSP ACC.
6. **Resolve the retrieval-truncation question** before any statistics.
7. Only then implement Goal 6 as pre-registered.

---

## 18. References and Further Reading

### 18.1 References already cited by the project (`literature/review/references.bib`, 73 entries)

Keys are listed grouped by role; full records are in the `.bib` file. These were **not independently verified** in this inspection, except where noted in §14.1 T12.

- **Conservation and structural constraint:** Franzosa2009Structural, Scherrer2012Modeling, Gong2009Structural, Yeh2013Site-Specific, Yeh2014Local, Gowder2014Prediction, Moutinho2019The, Chaurasia2022The, Koonin2010Constraints, Zhang2015Determinants, Bloom2014Experimentally, MacGowan2024A, Tsishyn2025Residue, Hilser2025Statistical, Capra2007, Pei2001, Peterson2009, Liu2006Folding.
- **Conservation tools:** Pupko2002Rate4Site, Ashkenazy2010, Ashkenazy2016, Landau2005, Goldenberg2008, Chorin2019, Wong2026IQTREE3, Nguyen2015IQTREE.
- **Accessibility:** Tien2013Maximum, Rost1994Conservation, Mitternacht2016FreeSASA, Kabsch1983DSSP, Touw2015DSSP / Touw2015PDB.
- **Adk biology:** Krishnamurthy2004Associative, Ojeda-May2021Dynamic, Dulko-Smith2023Mechanistic, Rose1991Structural, Mueller1992Ap5A, Berry1994Closed, Schrank2009Rational, Schrank2011Strategies, Schrank2013Conformational, Anderson2015Functional, Saavedra2018Dynamic, Brokaw2010, Kern1994Nucleotide, Lee2026NMR-driven, Mattsson2025Exploring, Verma2022Insights, Kontopoulos2025Changes, Bae2004Structures, Buchko2010Structural, Moon2014Integrated, Moon2019Structural, Spuergin1995Stability, Muir2025Evolutionary-scale, Adkar2016Optimization, Adkar2017Optimization, Adkar2019Substrate.
- **Software:** Fu2012CDHIT, Li2006CDHIT, Katoh2013MAFFT, Edgar2004MUSCLE, Cock2009Biopython, Harris2020NumPy, Virtanen2020SciPy, McKinney2010pandas, Hunter2007Matplotlib, Waskom2021Seaborn, Pedregosa2011ScikitLearn, Seabold2010Statsmodels (plus duplicates; see T12).

### 18.2 Additional recommended references (not currently in the project bibliography)

These are well-established works identified with confidence. Verify DOIs before citing.

- Mayrose I, Graur D, Ben-Tal N, Pupko T. (2004) Comparison of site-specific rate-inference methods for protein sequences: empirical Bayesian methods are superior. *Mol Biol Evol* 21:1781–1791. — the empirical-Bayes basis of Rate4Site/ConSurf and the closest analogue to IQ-TREE `--rate`.
- Kalyaanamoorthy S, Minh BQ, Wong TKF, von Haeseler A, Jermiin LS. (2017) ModelFinder: fast model selection for accurate phylogenetic estimates. *Nat Methods* 14:587–589. — required by IQ-TREE when model selection is used (stated in `goal4_iqtree.iqtree`).
- Minh BQ, Schmidt HA, Chernomor O, et al. (2020) IQ-TREE 2: new models and efficient methods for phylogenetic inference in the genomic era. *Mol Biol Evol* 37:1530–1534.
- Hekkelman ML, et al. (2025) *Protein Science* 34(8):e70208. — the DSSP 4 reference printed in the project's own mkdssp output header (`data/processed/goal5_work/4AKE.dssp`).
- Echave J, Spielman SJ, Wilke CO. (2016) Causes of evolutionary rate variation among protein sites. *Nat Rev Genet* 17:109–121.
- Lee B, Richards FM. (1971) The interpretation of protein structures: estimation of static accessibility. *J Mol Biol* 55:379–400.
- Shrake A, Rupley JA. (1973) Environment and exposure to solvent of protein atoms. Lysozyme and insulin. *J Mol Biol* 79:351–371.
- Henikoff S, Henikoff JG. (1994) Position-based sequence weights. *J Mol Biol* 243:574–578.
- Valdar WSJ. (2002) Scoring residue conservation. *Proteins* 48:227–241.
- Müller CW, Schlauderer GJ, Reinstein J, Schulz GE. (1996) Adenylate kinase motions during catalysis: an energetic counterweight balancing substrate binding. *Structure* 4:147–156. — the 4AKE structure paper ("Muller & Schulz 1996" in `manifests/structures.tsv`).
- Henzler-Wildman KA, et al. (2007) Intrinsic motions along an enzymatic reaction trajectory. *Nature* 450:838–844. — Adk conformational dynamics.
- Wolf-Watz M, et al. (2004) Linkage between dynamics and catalysis in a thermophilic-mesophilic enzyme pair. *Nat Struct Mol Biol* 11:945–949.
- Felsenstein J. (1985) Phylogenies and the comparative method. *Am Nat* 125:1–15. — phylogenetic non-independence.
- Benjamini Y, Hochberg Y. (1995) Controlling the false discovery rate. *J R Stat Soc B* 57:289–300.
- Capella-Gutiérrez S, Silla-Martínez JM, Gabaldón T. (2009) trimAl: a tool for automated alignment trimming. *Bioinformatics* 25:1972–1973. — if alignment trimming is adopted.

---

## 19. Project Documentation and Source Inventory

### 19.1 Markdown files (all 15 discovered, all read in full)

| Path | Role | Currency |
|---|---|---|
| `docs/execution_steps.md` | Master plan, Goals 1–8, hypotheses, decisions | Stale on Goal 5, IQ-TREE model, environment used |
| `docs/stage-b-curation-protocol.md` | Stage B protocol (D2–D4) | Current (query still "proposed") |
| `manuscript/Introduction & Literature Review.md` | Background, questions, hypotheses | Stale on IQ-TREE status |
| `manuscript/methods.md` | Methods draft | Internally contradictory (environment section) |
| `manuscript/Appendices.md` | Accessions, structures, table schemas, scripts | Stale (Goal 5; raw hash) |
| `manifests/software-versions.md` | Resolved tool versions | Overstates lock completeness |
| `scripts/README.md` | Script inventory | Omits Goal 5 scripts |
| `data/reference/README.md` | Reference-copy data | Stale |
| `logs/README.md` | Log convention | Current |
| `reports/taxonomic_diversity.md` | Objective-1 diversity check | Current (CD-HIT status stale) |
| `reports/reviews/d3-cdhit90-signoff.md` | D3 approval | Current |
| `reports/reviews/d9-review-2026-11-29.md` | First independent review (14 findings) | Pre-dates Goal 4/5 execution |
| `reports/reviews/d9-reviewer-assignment.md` | D9 assignment | Current |
| `reports/reviews/implementation-approvals.md` | D4–D10 approvals | No IQ-TREE/Rate4Site decision |
| `reports/reviews/review-template.md` | Review template | Template |

### 19.2 Environment files (all three read in full)
`configs/environment.yml` (24 lines); `manifests/conda-linux-64-packages.txt` (179 packages); `manifests/conda-linux-64.explicit.txt` (179 URLs). Also read: `data/reference/environment.yml`, `requirements.lock`, `manifests/software-versions.txt`, `manifests/SHA256SUMS` (verified), `manifests/test-fixtures.txt`, `.gitignore`, and `.conda/ak-conservation/conda-meta` (listing only).

### 19.3 Source code (all read in full)
`scripts/curate_sequences.py`, `regenerate_raw_fasta.py`, `curate_from_raw.py`, `ensure_reference.py`, `run_goal4.sh`, `goal4_qc.py`, `goal4_conservation.py`, `goal4_iqtree_conservation.py`, `goal4_annotate.py`, `run_goal5.sh`, `goal5_rsa.py`.

### 19.4 Manifests, logs, records (read in full)
`manifests/{datasets,structures,runs}.tsv`, `manifests/*.schema.yml`, `data/reference/datasets_manifest.tsv`, `logs/RUN-001…009.log`, `literature/review/references.bib` (entries listed, not every field audited).

### 19.5 Data and outputs (header/summary inspection only; SHA-256 computed)
Everything in `data/raw/`, `data/reference/`, `data/processed/` (including `goal5_work/`). Inspected: IQ-TREE report header and ModelFinder table, the rate log head and tail, rate distribution, conservation, RSA and annotation table headers and value counts, CD-HIT cluster 138, PDB header remarks, and DSSP header. Large data files were not read line by line.

### 19.6 Sources outside the project (read-only, narrowly)
- `~/.local/share/Trash/info/*.trashinfo`: original paths and deletion times of project files and of `rate4site.3.2.source.zip`. The archive's file listing was read with `unzip -l`; it was not extracted.
- `~/.zsh_history`: only entries mentioning Rate4Site or IQ-TREE/micromamba install commands. Part of this inspection was blocked by a permission control, so the Rate4Site timeline (§7.6) may be incomplete.
- None of the trashed project documents were read.

### 19.7 Not inspected
- `.venv/` and `.conda/` package contents (beyond `bin/` and `conda-meta` listings).
- `tools/mafft-7.526` binaries.
- UniProt and RCSB online, for example to verify truncation. No network requests were made.
- The trashed project documents.

---
*End of report. Generated 2026-11-29 by read-only inspection; no project data, code, configuration or environment was modified.*
