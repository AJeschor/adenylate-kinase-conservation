# Execution steps — goals 1 through 8 (Stage B → Stage F4)

Numbering restarts at 1 here; each item is a separate goal, not labeled
"Stage B/C/D/…". Section 6 (Outstanding Decisions) is kept for future
reference as requested.

> **CURRENT STATUS (2026-11-30).** This box supersedes everything below it.
> The analysis dataset is the complete 695-entry retrieval (DS-009) and its
> derivatives under `data/processed/v2/`; all parameter choices are
> pre-registered in `reports/reviews/analysis-decisions-2026-11-29.md`,
> committed before any hypothesis test was run.
> - Dataset: 695 retrieved → 521 curated → CD-HIT-90% 354 → **analysis set 355**
>   (reference-forced P69441). Sensitivity: CD-HIT-70% (194), full pool (521).
> - Alignment: MAFFT **L-INS-i fixed for every alignment** (primary 355 × 308);
>   FFT-NS-i and MUSCLE 5.3 as alignment-tool sensitivity.
> - Tree and rates: IQ-TREE 3.1.4, ModelFinder BIC → **Q.YEAST+I+G4**,
>   `-seed 20261129`, tree and `.rate` preserved in the project. This closes the
>   earlier model/provenance mismatch.
> - Conservation score: pre-registered `-rate` transform, **finite at invariant
>   sites**. This closes the earlier `1/rate` defect.
> - Shannon baseline, residue mapping and annotation table produced (214 positions).
> - **Outstanding:** write the phylogeny-aware conservation table from
>   `primary.rate`; run Goal 5 (RSA) on this dataset; then Goal 6.
>   **Done 2026-11-30:** conservation tables (RUN-023), RSA (RUN-024), and the
>   Goal 6/7 analysis run once with the pre-registered code (RUN-025); results in
>   `results/07`–`08` (summary in item 12 of the box below).
> - Still open: D9 independent review (Gate F).
>
> The v1 dataset (500-entry first page; 389 curated; analysis set 278) is retained
> as a provenance record and enters the results only as the pre-registered
> `data_v1` sensitivity analysis (`results/08`; owner decision e). Its files,
> manifest rows (DS-001–DS-008) and run logs (RUN-001–RUN-013) are left
> untouched, as stated in `scripts/run_pipeline_v2.sh`.
>
> **SUPERSEDED — STATUS CORRECTION (2026-11-29, documentation reconciliation; see
> `PROJECT_OVERVIEW_AND_RESEARCH_STATE.md`, now in the project root, §13–14).** This box described the
> v1 state and is retained for provenance.
> 1. **Goal 5 outputs exist but are provisional and unvalidated.**
>    `data/processed/rsa_per_state.tsv`, `data/processed/conservation_rsa_combined.tsv`
>    and `data/processed/goal5_work/` were produced (17:59), apparently by
>    `scripts/run_goal5.sh` → `scripts/goal5_rsa.py`, but **no run log or
>    manifest entry exists**. Known defects: the `domain` column is empty;
>    `qc_flag` is hard-coded `PASS`; rows with undefined conservation are
>    `included=yes`; the DSSP cross-check files were not compared with FreeSASA
>    (comparison since implemented, see item 10; the gap and score bookkeeping is
>    fixed in code, see item 9; both take effect on re-run).
> 2. **The documented IQ-TREE model selection is incorrect.** ModelFinder
>    (`-m TEST`; `data/processed/goal4_iqtree.iqtree`, seed 354753) selected
>    **Q.YEAST+I+G4** by BIC, not BLOSUM62+F+I+G4. The site rates in
>    `data/processed/goal4_iqtree_rates.rate` come from an interactive run with
>    **`-m BLOSUM62+I+G4`** on an unpreserved tree `/tmp/opencode/iq/g4.treefile`
>    (`data/processed/goal4_iqtree_rates.log`, seed 133784). `scripts/run_goal4.sh`
>    hard-codes BLOSUM62+F+I+G4. These scores are therefore **provisional** and
>    must be regenerated from a recorded model, tree and seed.
> 3. **RUN-009 checksums are stale.** The current SHA-256s of
>    `goal4_iqtree_rates.rate`, `goal4_iqtree.treefile` and
>    `conservation_mapped_phylo.tsv` do not match `manifests/runs.tsv` /
>    `logs/RUN-009.log`; the files were regenerated after RUN-009 was recorded.
> 4. **Invariant residues have no primary score.** `conservation_score = 1/rate`
>    is undefined for the 14 reference residues with rate 0 (G7, G12, K13, G32,
>    G56, D84, G85, R88, Q92, R119, R123, D158, D159, R167), which are flagged
>    `NO_RATE`. A scoring fix is required before Goal 6.
> 5. **The MSA and Shannon baseline (RUN-008) were run with `.venv` +
>    `tools/mafft-7.526`**, before `.conda/ak-conservation` existed. Only the
>    IQ-TREE step used the conda environment.
> 6. **Rate4Site 3.2 was investigated (built, smoke-tested) and abandoned**;
>    record in `reports/reviews/rate4site-decision-record.md` (rationale and
>    approval pending).
> 7. Environment record completed: `configs/environment.yml` pinned, with IQ-TREE
>    added; valid `@EXPLICIT` lock regenerated (`manifests/software-versions.md`).
>    MUSCLE 5.3 added later the same day (181 packages).
> 8. **Sensitivity inputs produced** by `scripts/run_sensitivity_inputs.sh`
>    (RUN-010–012; DS-005–008; `data/processed/sensitivity/`):
>    - CD-HIT-70% (167 → 168 with P69441) and 80% (224 → 225) sets;
>    - MAFFT alignments of the 70% set and the full 389 pool;
>    - a MUSCLE 5.3 alignment of the primary 278 set.
>
>    The same CD-HIT command at 90% reproduces RUN-004 byte-identically (with
>    `-d 0`). Caveat: MAFFT `--auto` picks L-INS-i for the 168-sequence set but
>    FFT-NS-i for the 278- and 389-sequence sets. Conservation has **not** been
>    scored on any of them, pending item 2.
> 9. **Gap/occupancy rule pre-registered and implemented:** gap fraction > 0.5
>    excluded (primary), with 0.3 and 0.2 as sensitivity analyses
>    (`reports/reviews/gap-occupancy-rule.md`).
> 10. **FreeSASA vs DSSP cross-check implemented** (`scripts/run_sasa_crosscheck.sh`,
>     RUN-013; `data/processed/qc/`):
>     - 4AKE: ρ = 0.995, class agreement 98.1%;
>     - 1AKE: ρ = 0.997, class agreement 96.7%;
>     - all class disagreements are borderline.
>
>     The legacy DSSP files covered the full asymmetric unit, so they were not
>     comparable with FreeSASA. **Finding:** in 4AKE, chain B contacts chain A's
>     NMP cleft and R88, R156, D158 and R167 (21 residues; 14 would change
>     class), so the isolated-chain choice matters for H2 (open decision g).
> 11. **Results compendium:** `results/` (README + sections 01–06 + `tables/*.tsv`)
>     is generated by `scripts/compile_results.py` from the data files. It holds
>     every descriptive and QC result to date, with FINAL/PROVISIONAL/QC labels.
>     It contains no hypothesis tests. Re-run it after any pipeline change. It also
>     found that `curated_adk_v1.fasta` was sorted by accession after
>     `curate_from_raw.py` produced it (records identical, bytes not; RUN-003's
>     recorded checksum is that of the sorted file).
> 12. **Open decisions b, c, e, g, h resolved 2026-11-29** (`reports/reviews/analysis-decisions-2026-11-29.md`). For each,
>     the chosen option is primary and the others are sensitivity analyses:
>     - e: complete re-download of 695 entries, because v1 was page 1 of 500
>       (`scripts/curate_sequences.py` now paginates);
>     - b: ModelFinder BIC model with a fixed seed;
>     - c: score = −rate;
>     - g: isolated chain A (asymmetric unit as sensitivity);
>     - h: MAFFT L-INS-i for all alignments.
>
>     **v2 pipeline** (`scripts/run_pipeline_v2.sh`, auto-recorded RUN-015 onward;
>     `data/processed/v2/`): 695 → 521 curated → CD-HIT-90% 354 (+P69441 → **355**
>     primary set); 70% 193 → 194; 80% 280 → 281. v1 outputs and records are
>     left untouched as the superseded comparison.
>
>     **Goal 6/7 analysis** (`scripts/goal6_analysis.py`) was pre-registered in
>     commit `0a81615` and **run once on 2026-11-30 (RUN-025)**, with the code
>     verified unchanged. Results: `results/07_hypothesis_tests.md` and
>     `results/08_sensitivity_analyses.md`, pending D9 review.
>     - **H1:** ρ = −0.515 [−0.613, −0.404]; Cliff's δ (buried vs exposed) = 0.610
>       [0.478, 0.733]; q < 0.0001. Robust in all 20 sensitivity analyses.
>     - **H2:** functional residues are more conserved (δ = 0.744, q = 0.0002) and
>       enriched in the conserved-exposed set (OR 20.0, q = 0.0002). This enrichment
>       **depends on the open reference state**: with 1AKE RSA only 4 residues are
>       conserved-exposed, giving OR 2.29, p = 1.0.
>     - **Dynamics (NMP + LID membership):** not enriched (OR 2.0, q = 0.21), but
>       enriched when restricted to residues with evidence (OR 6.97, p = 0.011,
>       sensitivity analysis).
>
>     Items 1–4 above describe superseded v1 files; v2 has no `NO_RATE` residues
>     and fully recorded runs.
>
>     Sorted input is part of D3: on v1 data, unsorted input changes 39 of
>     277 CD-HIT representatives.

## 0. Alignment to research questions, objectives, and hypotheses

**Scope (hard limit).** The whole pipeline is confined to evolutionary
conservation, relative solvent accessibility (RSA), and their interpretation in
light of existing structural/functional annotation and *known* conformational
changes. It does **not** extend to additional structural metrics (e.g.,
newly computed packing density, contact counts, dynamics measures beyond
RSA-change-as-accessibility, secondary-structure assignment used as a metric),
**docking**, or **predictive modelling**. Known conformational changes enter
only as interpretive context / annotation, not as newly measured dynamics.
Observed correspondences are **associations**, not proof of functional
importance and not causation; conservation alone is not sufficient evidence
that a residue is functionally important.

**Central research question.** Does evolutionary conservation identify
functionally important residues in bacterial proteins, and how does solvent
accessibility influence this relationship? Narrowed to bacterial Adk: are
highly conserved residues disproportionately located in buried regions of the
structure, and how do conserved positions relate to known conformational
changes?

**Secondary questions → where they are answered.**
1. *What is the relationship between evolutionary conservation and RSA across
   Adk residues?* → conservation↔RSA Spearman correlation (overall and per
   domain), Goal 4 + Goal 6.
2. *Do buried residues exhibit greater conservation than solvent-exposed
   residues, and how large is any difference?* → Mann–Whitney U (buried vs
   exposed) with effect size + confidence interval, Goal 6 (H1).
3. *Are highly conserved surface-exposed residues enriched in structurally or
   functionally important regions (nucleotide-binding sites, interaction
   surfaces, conformational hinges)?* → conserved-exposed subset vs annotated
   positions, permutation / non-parametric test, Goal 4 (annotation table) +
   Goal 6 (H2).

**Objective → goal mapping.**
1. *Quantify evolutionary conservation across bacterial Adk residues from a
   taxonomically diverse, non-redundant alignment; redundancy reduced with
   CD-HIT at 90% sequence identity (CD-HIT-90%)* → Goal 1 + Goal 2 (curated
   pool → **CD-HIT-90% cluster representatives**; ~277 from 389 in pilot;
   exact count per run; one representative per cluster; reference organism
   P69441 used for explicit mapping; **reference-forced into analysis set →
   278**, not necessarily a CD-HIT-90% representative) + Goal 4 (conservation scoring); taxonomic-diversity +
   count verified in alignment QC. **Note:** CD-HIT-90% reduces sequence
   redundancy but does not by itself guarantee taxonomic spread or phylogenetic
   independence; report diversity; full curated pool (pre-CD-HIT sensitivity
   dataset) kept for sensitivity. **(Objective 1 revised to reflect
   CD-HIT-90%; no separate ~30–50 homologue subset.)**
2. *Assess conservation vs RSA calculated from the reference structure* →
   Goal 5 (reference-state RSA) + Goal 6 (conservation↔RSA); reference
   structure recorded; scope limited to conservation/accessibility.
3. *Determine whether buried residues exhibit greater conservation than
   solvent-exposed residues* → Goal 6 H1.
4. *Investigate whether highly conserved surface-exposed residues correspond
   to structurally/functionally important regions, using annotated binding
   sites, characterised mutations and known conformational transitions as
   interpretive context* → Goal 4 (annotation table incl. nucleotide-binding
   sites, catalytic/interaction-surface annotation, characterised mutations,
   conformational transitions/hinges, mobile domains; source + evidence tier;
   cross-species numbering mapping) + Goal 6 H2. Interpretation only; no
   causation.
5. *Evaluate whether solvent accessibility helps distinguish structural from
   functional constraints on conservation, while identifying limits of
   interpreting conservation as functional importance* → Goal 6 H3 +
   interpretation; **no predictive modelling**; sensitivity Goal 7;
   limitations documented. Only conservation, accessibility and annotation
   data are used.

**Hypotheses (exact tests in Goal 6; no causation; no predictive modelling).**
- **H1 — Buried residues are more conserved than solvent-exposed residues.**
  Low RSA accompanies high conservation; conservation correlates negatively
  with RSA [@Franzosa2009Structural; @Scherrer2012Modeling; @Moon2019Structural].
  **H0₁:** no conservation↔RSA relationship and no buried/exposed difference.
  **Test:** Spearman correlation **and** Mann–Whitney U (buried vs exposed);
  effect sizes + confidence intervals reported with significance.
- **H2 — A subset of highly conserved, solvent-exposed residues occurs in
  functionally or dynamically important regions.** Catalytic arginines,
  nucleotide-binding loops, interfaces and glycine hinges are exposed yet
  strongly conserved [@Ojeda-May2021Dynamic; @Rose1991Structural; @Brokaw2010];
  annotated functional residues more conserved than protein average; conserved
  exposed residues may correspond to such sites or regions involved in
  conformational transitions [@Capra2007; @Landau2005]. **H0₂:** conserved
  exposed residues independent of annotated functional positions; functional
  residues not more conserved. **Test:** compare annotated vs remaining
  positions with a permutation or non-parametric test. Any correspondence is
  interpreted as association, not proof conservation establishes function.
- **H3 — Solvent accessibility alone does not explain the relationship between
  conservation and functional importance.** Context adds interpretive
  information (interfaces impose separable constraint [@Franzosa2009Structural];
  population constraint complements conservation [@MacGowan2024A]; dynamics can
  be conserved independently of static burial [@Hilser2025Statistical]).
  **H0₃:** RSA fully accounts for conservation differences; contextual
  information adds no further interpretive value. **Test:** ask whether
  accessibility alone systematically fails to distinguish conserved residues
  (e.g., conserved exposed positions at binding/hinge sites); **not** by
  fitting predictive models.
- **Rationale + guardrails.** H1 = folding/packing; H2 = catalytic/binding/
  dynamic; H3 = multiple selective pressures one variable cannot resolve.
  Hypotheses test association + correspondence with existing annotation; no
  causation; conservation alone not sufficient evidence of function. Each
  prediction uses only conservation, accessibility and annotation data in the
  project design; nothing outside scope is added.

## Goal 1 — Curate the bacterial ADK sequence dataset

Source: UniProtKB reviewed (Swiss-Prot), Bacteria (tax_id:2).

1. Retrieve candidates with the approved query:
   `(taxonomy_id:2) AND (reviewed:true) AND (protein_name:"adenylate kinase" OR gene:adk)`
2. Apply D2 filters: length 150–250 aa; require PF00406 (Adenylate kinase
   domain); exclude exact duplicate sequences; exclude fragments/low-quality
   entries.
3. Write the curated FASTA to `data/processed/curated_adk_v1.fasta`.
4. Record the dataset row (accessions, query, date, SHA-256, filters) in the
   dataset manifest per `manifests/datasets.schema.yml`.

Serves objective 1: this curated pool feeds redundancy reduction (Goal 2) and
the **CD-HIT-90% non-redundant analysis alignment** (Goals 2 + 4).
Bacterial-only (taxonomy_id:2) per scope; reference organism E. coli K12 /
P69441 used for explicit structure mapping; **P69441 is in curated 389 but NOT
a CD-HIT-90% representative (cluster 138 member; rep A4W7F8; 95.79%);
reference-forced for conservation mapping** (see Goal 2/4 + `scripts/ensure_reference.py`).

**v2 (primary, 2026-11-29):** 695 retrieved (complete; DS-009) → 521 curated
(`data/processed/v2/curated/curated_adk_v2.fasta`; DS-010). **v1 (superseded):** 500 retrieved → 389 curated
(`data/processed/curated_adk_v1.fasta`). Raw download:
`data/raw/uniprot_bacterial_adk_reviewed_20261129-075011.tsv/.fasta` (DS-001;
the earlier `…073852` retrieval is not on disk; review finding 2). **Note:**
`scripts/curate_sequences.py` issues a single non-paginated request with
`size=500`, so retrieving exactly 500 records may mean the result set was
truncated; not yet checked.

## Goal 2 — Redundancy reduction with CD-HIT (D3)

1. Run CD-HIT v4.8.1 on the curated FASTA at candidate identity thresholds.
2. Pilot results (389 seqs): 90% → 277 clusters; 80% → 224 clusters; 70% → 167
   clusters.
3. **Primary threshold = 90% sequence identity (CD-HIT-90%; objective 1;
   value finalised).** Pilot (389 seqs): 90% → 277 clusters; 80% → 224; 70% →
   167. One cluster representative per cluster; exact count per run; **human
   sign-off under D3** (record `reports/reviews/d3-cdhit90-signoff.md`;
   **human sign-off obtained; approval given**; approver recorded as Alex).
3b. **Full curated pool = pre-CD-HIT sensitivity dataset.** The **"full
    curated pool"** is precisely the **389-sequence curated set after D2
    filters (`data/processed/curated_adk_v1.fasta`), before any CD-HIT
    redundancy reduction** (D2 already removes exact-sequence duplicates;
    **near-duplicates are NOT removed**). It is a distinct sensitivity dataset
    (step "sensitivity" below; Goal 7), **not** the CD-HIT-90% or CD-HIT-70%
    cluster output, and not a substitute for the primary CD-HIT-90% analysis;
    recorded separately in the manifest. (Implementation step 3.)
4. **Sensitivity (prespecified):** **CD-HIT-70%** output **and** the **full
   curated pre-CD-HIT pool (389; step 3b)** retained for Goal 7; **CD-HIT-80%**
   pilot recorded. Primary analysis uses **CD-HIT-90%** (~277 representatives
   in pilot). **Generated 2026-11-29** with `cd-hit -c 0.70|0.80 -n 5 -d 0`
   (`scripts/run_sensitivity_inputs.sh`; RUN-010; DS-005–008): 70% → 167 (+P69441
   → 168), 80% → 224 (+P69441 → 225). The same command at 0.90 reproduces
   the primary output byte-identically.
5. Write cluster representatives/members to the redundancy report and record
   the chosen threshold in the manifest.
6. **Taxonomic diversity (objective 1).** CD-HIT-90% reduces sequence
   redundancy but does **not** guarantee taxonomic spread or phylogenetic
   independence; verify/report taxonomic diversity (distinct taxa across
   Bacteria; not dominated by one clade/strain series); ensure reference
   organism E. coli K12 / P69441 is present for mapping (Goal 4); keep full
   pool (389; pre-CD-HIT; step 3b) for sensitivity (Goal 7). No separate
   ~30–50 subset.

Sign-off: D3 value finalised (primary CD-HIT-90% + sensitivity CD-HIT-70% +
full pre-CD-HIT pool); **human sign-off obtained (approval given)**; record
`reports/reviews/d3-cdhit90-signoff.md`; approver recorded as Alex.

## Goal 3 — Select open/closed PDB structures (D4)

1. Select one representative E. coli K12 ADK open/closed pair (same organism
   preferred; matches curated sequence P69441).
2. Proposed pair: 4AKE (open, apo) + **1AKE (closed, AP5A-bound; AP5A /
   Ap5A / P1,P5-bis(adenosine-5′)-pentaphosphate bisubstrate-mimic; original
   ligand state recorded; ligands removed for SASA; PDB component label may be
   AP5; corrected from earlier AMP+AMPPNP / AMP,AMPPNP wording — note the
   AMP+AMPPNP closed structure is PDB 1ANK, not 1AKE; 1AKE has two copies in
   the asymmetric unit, chain A used)**. Both E. coli K12; state assignments
   confirmed across multiple literature sources.
3. Per D4: remove ligands for SASA calculation (report original ligand state);
   exclude missing residues/atoms; no modeling unless separately approved.
4. Record each structure in the structure manifest per
   `manifests/structures.schema.yml` (PDB ID, chain, method, resolution,
   state, ligand handling, missing residues, state-assignment rationale).

**D4 APPROVED + Goal 3 executed (2026-11-29).** 
- Pair **4AKE (open, apo) + 1AKE (closed, AP5A)**, E. coli K12, **chain A**;
  **reference structure = 4AKE open apo chain A**; P69441 matched.
- **Resolution: 4AKE 2.20 Å; 1AKE 2.00 Å** (read from structure files; corrects
  earlier blank/1.9 notes).
- **Chains 1–214 complete; no missing residues/atoms** (no REMARK 465/470);
  **no modeling**; ligands removed for SASA; original ligand recorded
  (4AKE apo; 1AKE **AP5**/AP5A); **1AKE two copies in AU, chain A used**;
  **altloc:** 4AKE none; **1AKE ARG167 side-chain altloc A/B occ 0.50 → altloc
  A selected; documented**.
- **1AKE = AP5A** (PDB component **AP5**); **AMP+AMPPNP closed = PDB 1ANK, not
  1AKE**; 4AKE/1AKE both E. coli K12; state assignment literature-confirmed.
- **Structures downloaded + SHA-256 + provenance:** `data/reference/structures/
  4AKE.{pdb,cif}`, `1AKE.{pdb,cif}` (+ raw copy `data/raw/structures/`);
  source `https://files.rcsb.org/download/...`; retrieved 2026-11-29; manifest
  **`manifests/structures.tsv` STR-001/STR-002** (schema
  `manifests/structures.schema.yml`). Reference snapshot **P69441
  (`data/reference/P69441_uniprot.json`)** saved.
- See `reports/reviews/implementation-approvals.md`.

## Goal 4 — Multiple sequence alignment and conservation scoring (Stage C)

**CURRENT STATE (corrected 2026-11-29) — Goal 4 EXECUTED; phylogeny-aware scores PROVISIONAL (see status correction at top); Goal 5 outputs exist but are provisional/unrecorded.** MSA + Shannon ran with `.venv` + `tools/mafft-7.526` (RUN-008); IQ-TREE ran in `.conda/ak-conservation` (RUN-009; checksums since stale): **MAFFT v7.526 raw MSA `adk_nr90_ref_mafft.fasta` (n=278,width=316,gap~0.341,207 genera / 278 organisms); Shannon `conservation_mapped.tsv` (316); phylogeny-aware PRIMARY `conservation_mapped_phylo.tsv` (214; IQ-TREE 3.1.4 `--rate` `goal4_iqtree.treefile`,`goal4_iqtree_rates.rate`,BLOSUM62+F+I+G4; not model-independent); `residue_mapping.tsv` (214); `annotation_mapped.tsv` (214; named sources; 27 functional/68 dynamics/11 overlap); QC; `RUN-008`/`RUN-009`.** No RSA (Goal 5 not run); no fabricated outputs.

1. Align the **CD-HIT-90% non-redundant bacterial Adk set** (Goal 2; objective
   1; ~277 cluster representatives in pilot; one per cluster; taxonomically
   diverse; exact count per run; **v2: 355**) with **MAFFT v7.526, L-INS-i (`--localpair --maxiterate 1000`; decision h, replacing `--auto`), deterministic,
   single-threaded; raw MSA preserved; version + params recorded; sensitivity
   MAFFT vs MUSCLE** (**produced 2026-11-29:** MUSCLE 5.3 of the primary set,
   278 × 343, RUN-012; `--auto` selects FFT-NS-i for the primary 278 set) (**D5 conservation metric resolved + params locked**). Retain the **full
   curated pre-CD-HIT pool (389; Goal 2 step 3b)** + **CD-HIT-70%** output for
   sensitivity (Goal 7); **both aligned 2026-11-29** with the locked MAFFT
   parameters (RUN-011; `--auto` selected L-INS-i for 168 sequences and FFT-NS-i
   for 389, see open decision h). Reference sequence for structure mapping: bacterial
   Adk P69441 (E. coli K12).
2. Assess alignment quality: length, gap fraction, column occupancy, pairwise
   identity, problematic regions; **verify CD-HIT-90% count + taxonomic
   diversity** (objective 1); note CD-HIT representatives are not necessarily
   phylogenetically independent; flag spuriously aligned regions.
3. Compute residue-level conservation with **D5-resolved primary metric:
   phylogeny-aware conservation** (site-specific evolutionary-rate /
   empirical-Bayes estimate accounting for phylogeny; **IQ-TREE 3 (v3.1.4, `--rate` empirical-Bayes site rates; phylogenetic tree from this MSA; replaces Rate4Site; installed + verified) [@Wong2026IQTREE3]**;
   mitigates CD-HIT-90% residual phylogenetic non-independence **Caveat — model-dependence.** IQ-TREE's site-rate estimation is **conditional on its selected rate-heterogeneity model**; **model-selection and tree-inference decisions are documented + justified** (below); scores are **not model-independent measurements**. **Model selection + tree inference (documented + justified).** *[Corrected 2026-11-29: the original text said `-m TEST` selected BLOSUM62+F+I+G4. That is incorrect.]* `iqtree3 -m TEST` automatic model selection on this MSA selected **Q.YEAST+I+G4** by BIC (Γ, 4 categories, +I; `goal4_iqtree.model.gz`/`.iqtree`); **phylogenetic tree inferred from this MSA** (`goal4_iqtree.treefile`); the site rates on disk were however computed with **`-m BLOSUM62+I+G4 -n 0 --rate` on an unpreserved `/tmp` tree** (`goal4_iqtree_rates.log`), and `run_goal4.sh` hard-codes `-m BLOSUM62+F+I+G4`, so the **model choice is unresolved and the scores are provisional**; intended design: site rates on a **fixed** tree with `-n 0 --rate` (empirical-Bayes `.rate`; `--mlrate` ML available); **sensitivity** = Shannon baseline + model variants; scores not model-independent.), **Shannon-
   entropy baseline** retained (sensitivity Goal 7; Shannon-only sensitivity);
   score directionality once ("higher = more conserved"). (D5 conservation
   metric **resolved** per instruction; alignment tool MAFFT per repo;
   residue-mapping rule **locked**.) Only conservation + accessibility +
   annotation are used; no additional structural metrics, docking or predictive
   modelling.
4. **Residue-mapping rule (locked, D5).** Map alignment columns to
   reference-structure residue numbers via an explicit reference-sequence-to-
   structure mapping table `column_id → pdb_chain → pdb_resseq → insertion_code
   → aa`; **reference P69441 (1–214) ↔ 4AKE chain A** (+1AKE chain A second
   state); structure numbering verified 1–214; **unmapped/missing excluded +
   QC; mapping confidence; gap/occupancy pre-registered; no modeling**; output
   `data/processed/residue_mapping.tsv`; unmapped reported.
5. Pre-register gap/occupancy exclusion rule; report excluded positions. **Done 2026-11-29:** exclude when column gap fraction > 0.5 (primary); 0.3 and 0.2 as sensitivity analyses; excluded residues retained and flagged (`reports/reviews/gap-occupancy-rule.md`).
6. Preserve raw scores; provide normalized (z-score/min-max) scores for
   plotting only with clear labels; **define score directionality once
   ("higher = more conserved")**.
7. **Functional / dynamic annotation table** (interpretive context; objective
   4; H2/H3; **no additional structural metrics computed**). Build
   `data/processed/annotation_mapped.tsv`, one row per reference residue
   (joined to conservation + RSA + QC; unmapped reference residues listed with
   QC flag). Every value carries `source` + `evidence_tier`
   (experimental / literature / annotation / inferred / none) and, where the
   source study is not E. coli K12, a **cross-species numbering-mapping note**
   with mapping confidence. **Annotation sources named + approved** (see
   **Annotation sources** below + Outstanding Decisions); nothing is inferred
   from newly computed contacts/dynamics. Columns:
   - `nucleotide_binding` — nucleotide-binding site; sources **UniProtKB
     P69441 "Binding site"** features (ATP 10–15,119,123,132–133,200; AMP
     31,36,57–59,85–88,92,156,167; ChEBI:30616 ATP / CHEBI:456215 AMP; keywords
     **ATP-binding/Nucleotide-binding**; **PROSITE PS00113 ADENYLATE_KINASE**;
     **Pfam PF00406**), conserved Adk motifs (**P-loop GxxGxGK(T/S)** K9–G15;
     **DGFPR** D84–R88 [@Rose1991Structural]; **Lys13** [@Krishnamurthy2004Associative];
     conserved catalytic Asp/Arg cluster), residues annotated as contacting
     nucleotide ligand in **1AKE (AP5A/PDB component AP5; 4AKE apo)**
     [@Mueller1992Ap5A; @Berry1994Closed; @Schrank2009Rational] **as annotation only; no contact metric
     computed**; ligands removed for SASA;
   - `catalytic` — catalytic residue(s); **UniProtKB P69441 FUNCTION +
     CATALYTIC ACTIVITY (EC 2.7.4.3); NOTE: no UniProt "Active site"/ACT_SITE
     feature on P69441 (verified)** + literature conserved **arginine cluster
     R36,R88,R123,R156,R167 + D158/D159** [@Ojeda-May2021Dynamic;
     @Dulko-Smith2023Mechanistic], catalytic **D84**, **Lys13**, P-loop
     [@Rose1991Structural]; cross-species mapping;
   - `characterised_mutation` — residue with **characterised experimental
     mutation**; effect summary; source **UniProtKB P69441 "Mutagenesis"**
     features (**P9G no loss; G10V no loss; K13Q drastic reduction**; PubMed
     2223776/2844237/8451239; **note: no UniProt "Variant" set on P69441**) +
     literature characterised mutations (e.g., **R36A,R88A,R123A,R156K,R167A**;
     **D84/G85/F86**; **K13**; glycine-hinge **G32P/G46P/G128P** (Mtb
     cross-species); entropy-enhancing V→G; see bibliography); **cross-species
     numbering mapping + confidence**; `not_assessed` fallback;
   - `interaction_surface` — annotated **protein–protein interaction
     interface**; source **UniProtKB P69441 INTERACTION** (**P0A8T7 rpoC;
     P77806 ybdL**; IntAct EBI-543592/EBI-543604/EBI-543661) + cross-refs
     **BioGRID / IntAct / DIP / STRING / FunCoup** + literature; **interface-
     residue lists only where the source provides them; `not_assessed`
     otherwise**; **no interface metric computed**; no docking;
   - `conformational_transition` / `hinge` — **known conformational-transition
     region** / **conformational hinge**; mobile-domain movement
     (**CORE / LID / NMP**; **UniProt Region NMP 30–59, LID 122–159 + CORE;
     Pfam PF05191 ADK_lid + InterPro IPR007862; UniProt DOMAIN comment PubMed
     8805521**; **LID + NMP-binding movement in 4AKE↔1AKE open↔closed (AP5A;
     +1ANK) as known context**); **glycine hinges** [@Brokaw2010;
     @Lee2026NMR-driven]; conserved dynamics [@Hilser2025Statistical;
     @Capra2007; @Landau2005]; source (UniProt + literature + structure pair);
     **no new dynamics metric computed**;
   - `domain` — CORE / LID / NMP with pre-defined boundaries (UniProt Region
     30–59 NMP / 122–159 LID; Pfam); `modified_residue` (e.g., **K192
     N6-acetyllysine**, UniProt Modified residue PubMed 18723842;
     annotation-only) optional;
   - `annotation_confidence` + `qc_flag`.

   **Annotation sources (named; evidence-tiered; no computed inference).**
   Primary database **UniProtKB reviewed P69441** (E. coli K12; verified
   2026-11-29; snapshot `data/reference/P69441_uniprot.json`; feature types
   **Binding site / Mutagenesis / Modified residue / Region / Chain /
   keywords / FUNCTION / CATALYTIC ACTIVITY / INTERACTION**; cross-refs **Pfam
   PF00406/PF05191, PROSITE PS00113, InterPro, PDB (1AKE/4AKE/1ANK…),
   BioGRID/IntAct/DIP/STRING/FunCoup**); **PDB/RCSB** structures 4AKE/1AKE
   (ligand-contact **as annotation**; ligands removed for SASA); **family
   motif** sources (PROSITE/Pfam + Adk literature); **conserved-motif +
   characterised-mutation + conformational-transition/hinge literature**
   (project bibliography keys e.g. @Rose1991Structural, @Ojeda-May2021Dynamic,
   @Dulko-Smith2023Mechanistic, @Krishnamurthy2004Associative, @Brokaw2010,
   @Capra2007, @Landau2005, @Hilser2025Statistical, @Lee2026NMR-driven,
   @Muir2025Evolutionary-scale); **evidence tiers** experimental / literature /
   annotation / inferred / none; **cross-species numbering mapping + confidence**;
   `not_assessed` fallback; **no computed-contact / no dynamics inference**;
   **no additional structural metrics**. **Approved**; record in
   `reports/reviews/implementation-approvals.md`.
8. **Known conformational changes.** Record conserved positions against known
   conformational-transition regions/hinges and mobile LID/NMP domains (above)
   for interpretation (central question; H2/H3). Where relevant, report
   **RSA-change context** (Goal 5 ΔRSA) **descriptively**; ΔRSA is accessibility
   change, not a predictor and not an additional structural metric; associations
   with conformational change are contextual, not measurements of dynamics.

D5 conservation metric **resolved + FINISHED** (phylogeny-aware primary =
**IQ-TREE 3.1.4 `--rate`** [@Wong2026IQTREE3] + Shannon baseline; **MAFFT
v7.526 `--auto`**; **residue-mapping rule locked**; **model-selection + tree-
inference record found incorrect on 2026-11-29 (see status correction); site rates not model-independent**; annotation sources
named + approved; cross-species mapping policy; see Outstanding Decisions +
records).

## Goal 5 — Solvent accessibility / RSA (Stage D)

Scope: RSA is the only structural variable; no additional structural metrics
are computed. Serves objective 2; inputs to H1 (conservation↔RSA on reference
structure) and contextual interpretation for H2/H3.

1. Download 4AKE and 1AKE mmCIF/PDB; record ID, date, SHA-256, source URL.
2. Prepare structures per D4: chain/assembly selection (**isolated chain A,
   decision g, 2026-11-29**; full asymmetric unit as sensitivity, because the 4AKE
   crystal contact with chain B buries NMP-cleft and catalytic residues, RUN-013), remove ligands for
   SASA (report original state), handle alternate locations, exclude missing
   residues/atoms (no modeling).
3. Compute per-residue SASA with the approved tool (**D6 APPROVED; FreeSASA
   2.2.1 [@Mitternacht2016FreeSASA] verified + mkdssp/DSSP 4.6.1 [@Kabsch1983DSSP; @Touw2015DSSP] cross-check**), fixed probe radius/algorithm.
   (**Goal 5 outputs exist but are provisional/unvalidated and have no run record — see status correction at top.**)
   **Cross-check implemented 2026-11-29** (`scripts/run_sasa_crosscheck.sh`;
   RUN-013; `data/processed/qc/`). DSSP runs on the same prepared chain-A
   files. Results: 4AKE ρ = 0.995, class agreement 98.1%; 1AKE ρ = 0.997, 96.7%;
   disagreements borderline. Agreement is reported descriptively; no acceptance
   criterion was pre-registered.
   (DSSP used only as SASA cross-check; secondary structure is **not** used as
   an added metric, per scope.)
4. Normalize to RSA: `RSA = SASA_residue / MaxASA_residue` using an explicit
   MaxASA scale (Tien et al. candidate).
5. **Primary RSA = reference-structure RSA.** Reference structure = **4AKE
   (open, apo), chain A** (matches project design; single reference;
   objective 2; human approval under D4). H1 and conservation↔RSA use this
   reference-state RSA. Conservation is mapped to reference numbering (Goal 4).
6. **Buried / exposed classification (prespecified; H1/H2; sensitivity Goal
   7).** Using reference-state RSA in [0,1] (percentages = RSA × 100), matching
   project-design operational thresholds:
   - **buried:** RSA < 0.10 (<10%);
   - **partially exposed:** 0.10 ≤ RSA ≤ 0.25 (10–25%);
   - **exposed (solvent-exposed):** RSA > 0.25 (>25%).
   Mann–Whitney U (H1) compares **buried vs exposed**; partially exposed
   excluded from the two-group test but reported as a three-class summary.
   **Highly conserved** (H2) = conservation score in the **top quartile** of
   mapped residues (directionality "higher = more conserved"; sensitivity
   invariant-only / top-tertile in Goal 7); **conserved exposed** = highly
   conserved **and** exposed.
7. **Supplementary accessibility context (not predictive; not extra metric).**
   Also compute RSA on **1AKE (closed)** and `ΔRSA = RSA_open − RSA_closed`
   (direction defined once); used only to **contextualize known conformational
   changes** (Goal 4; H2/H3 conformational-transition interpretation); **not**
   used as a predictor and **not** required for H1; conservation correlation
   for H1 is on reference-state RSA.
8. QC: RSA in plausible [0,1] range except documented cases; confirm residue
   mapping to the conservation + annotation tables is complete or missingness
   explained; excluded/unmapped positions reported.

**D4/D6/D10 approved** (SASA tool FreeSASA + DSSP verified; Tien MaxASA;
state-comparison; **no modeling**; reference 4AKE-A; buried<0.10/partial
0.10–0.25/exposed>0.25; top-quartile; ΔRSA contextual); **Goal 5 outputs
exist (provisional; no run record; known defects — see status correction)**.

## Goal 6 — Statistical analysis (Stage E)

**Scope.** Association + correspondence with existing annotation only; no
causation; no additional structural metrics; **no docking**; **no predictive
modelling**. Only conservation, accessibility (reference-state RSA; ΔRSA
contextual) and annotation data are used. Everything below is prespecified
before inspecting results; sensitivity in Goal 7.

**Prespecified thresholds (locked; sensitivity Goal 7).** Conservation
directionality "higher = more conserved" (once). Reference-state RSA [0,1]:
buried <0.10; partial 0.10–0.25; exposed >0.25. Highly conserved = top quartile
(sensitivity invariant-only / top-tertile). Gap/occupancy exclusion rule
(Goal 4 step 5: gap fraction > 0.5 excluded; sensitivity 0.3 / 0.2); excluded positions reported; missingness documented. n per
test reported.

**Steps.**

1. **Pre-register (D7).** The given hypotheses are the pre-registered tests;
   record **H1 → Spearman + Mann–Whitney U**, **H2 → permutation /
   non-parametric**, **H3 → accessibility-sufficiency assessment (no predictive
   models)**; **multiplicity = Benjamini–Hochberg FDR**; **confounder policy =
   adjust/stratify only for domain, gap occupancy, and annotation strata where
   justified; no secondary-structure or packing/contact metrics; no predictive
   modelling**; human approval gate.
2. **Residue-level analysis table.** residue ID, reference numbering, domain
   (CORE/LID/NMP), conservation (raw + normalized; "higher = more conserved"),
   **RSA reference** (+ RSA second state + ΔRSA contextual), buried/partial/
   exposed class, highly-conserved flag, conserved-exposed flag, annotation
   flags (nucleotide-binding, catalytic, interaction-surface,
   characterised-mutation, conformational-transition/hinge) + evidence tier,
   gap/occupancy, QC flags; exclusion rules; missingness. (Consistent with
   project Appendix tables.)
3. **Objective 1 check.** Confirm **CD-HIT-90% non-redundant** bacterial Adk
   set in the alignment (~277 pilot; exact count; one representative per
   cluster; taxonomic diversity reported; representatives not assumed
   phylogenetically independent); conservation score summary; score direction;
   mapped-residue coverage.
4. **Secondary Q1 / objective 2 — conservation↔RSA (reference structure).**
   Spearman ρ conservation vs reference-state RSA across all mapped residues;
   **95% CI**; n; p; **overall and per domain (CORE/LID/NMP)**; also report
   conservation↔RSA correlation within annotation strata for interpretation.
   (H1 also expects negative conservation↔RSA.)
5. **Secondary Q2 / H1 — buried vs exposed conservation.**
   - **H0₁** no conservation↔RSA relationship **and** buried = exposed.
   - Spearman (step 4) **plus** **Mann–Whitney U** comparing conservation
     **buried vs exposed** (reference-state RSA thresholds; partial excluded
     from two-group; three-class summary). **Effect size** (rank-biserial
     correlation / Cliff's δ) + **95% CI** + n + p. **How large is any
     difference?** report magnitude. Per-domain + overall. No claim beyond
     association.
6. **Secondary Q3 / H2 — conserved-exposed ↔ functional/dynamic regions.**
   - **H0₂** conserved exposed independent of annotated functional positions;
     functional residues not more conserved.
   - Define conserved-exposed (highly conserved & exposed); list members +
     annotation; check correspondence to **nucleotide-binding sites**,
     **interaction surfaces**, **conformational hinges**, catalytic residues,
     **characterised mutations**, **known conformational transitions**.
   - **Annotated vs remaining:** conservation of annotated functional residues
     vs all remaining (and conserved-exposed annotated vs conserved-exposed
     unannotated); **permutation test** (residue-label permutation preserving
     n; non-parametric e.g. Mann–Whitney U as alternative); effect size + CI +
     n; per annotation family; **BH-FDR**. Covers both H0₂ clauses: functional
     residues no greater conservation **and** independence of conserved-exposed
     membership from annotated functional positions.
   - **Enrichment (membership; secondary Q3):** are **conserved-exposed**
     residues **enriched** in annotated regions (nucleotide-binding sites,
     interaction surfaces, conformational hinges, catalytic residues,
     characterised mutations, known conformational transitions) vs remaining
     exposed / remaining residues? **permutation test on membership** +
     enrichment effect size (odds ratio / enrichment factor) + CI + n; per
     annotation family; **BH-FDR**; compared against exposed-not-conserved and
     buried backgrounds.
   - **Known conformational changes:** conserved positions vs
     conformational-transition regions / hinges / mobile LID+NMP vs CORE
     (annotation; ΔRSA contextual only); association not proof.
   - **Interpretation:** association, **not proof conservation establishes
     function**; conserved-exposed hits reviewed individually vs annotation;
     note annotation completeness limits.
7. **H3 — does accessibility alone explain conservation/functional
   importance?** **H0₃** RSA fully accounts; contextual info adds nothing.
   Evaluate **whether accessibility alone systematically fails to distinguish
   conserved residues**:
   - conservation variation **within** buried vs within exposed (reference
     RSA), not explained by RSA value;
   - **conserved exposed** residues at annotated **binding / hinge /
     conformational-transition** sites;
   - same conservation↔RSA pattern but **different functional context**
     (domain, annotation); context adds **interpretive** value;
   - compare H1 correlation with vs without annotation-stratification
     (**descriptive stratification**, **not** fitting predictive models).
   **Not** evaluated by model fitting / predictive modelling. Structural and
   functional context interpreted per project design; no causation.
8. **Objective 5 + limitations.** Whether accessibility distinguishes
   structural vs functional constraint; what conservation does/doesn't
   establish; association ≠ causation; conserved ≠ necessarily functional;
   single reference structure; annotation completeness; CD-HIT-90% non-redundant
   sample; residual phylogenetic non-independence; taxonomic-spread limits;
   alignment/gap limits; RSA MaxASA choice; known conformational changes are
   context not measured dynamics; scope exclusions.
9. **Multiple testing.** BH-FDR across prespecified test family; separate
   families per hypothesis; report effect sizes + CIs, not only p-values;
   record every test (Goal 8).
10. **Assumptions + robustness.** monotonicity, outliers/influence,
    heteroscedasticity, ties, small-n strata, missingness; document; sensitivity
    Goal 7.

D7 approved 2026-11-29 (prescribed tests + multiplicity + confounder policy +
thresholds; see Completed decisions and `reports/reviews/implementation-approvals.md`).
**Implemented** in `scripts/goal6_analysis.py` (committed before its first run in `0a81615`; implementation choices in
`reports/reviews/analysis-decisions-2026-11-29.md`) and **run once on v2 data (RUN-025)**. Results: `results/07_hypothesis_tests.md`.

## Goal 7 — Quality control and sensitivity analyses (Stage F1–F2)

QC checks:
- Data integrity: checksums, accession counts, no duplicate IDs.
- Sequence QC: length/ambiguity/taxonomy/redundancy distributions.
- Alignment QC: gap/occupancy, reference-mapping coverage, flagged columns.
- Structure QC: missing residues/atoms, alternate locations, ligands, chain
  consistency, RSA range checks; **FreeSASA vs DSSP agreement (done 2026-11-29,
  RUN-013)**; chain/assembly sensitivity of RSA (AU-contact residues listed).
- Mapping QC: one-to-one mapping where expected; unmapped reported.
- Annotation QC: annotation coverage per category; evidence-tier breakdown;
  cross-species mapping confidence; unannotated reported; no inferred-from-
  contacts/dynamics values.
- Statistical QC: assumption diagnostics, outlier influence, strata n,
  multiple-testing record; threshold sensitivity record.

Pre-registered sensitivity analyses:
- Redundancy threshold (**CD-HIT-90% primary** vs **CD-HIT-70%** vs **full
  curated pre-CD-HIT pool (389; Goal 2 step 3b)**; CD-HIT-80% pilot recorded).
  *v2: scored and tested (RUN-022–025; `results/08_sensitivity_analyses.md`).*
- Conservation metric sensitivity (**D5-resolved phylogeny-aware primary** vs
  **Shannon-entropy baseline**; Shannon-only sensitivity).
- Alignment tool (MAFFT L-INS-i vs FFT-NS-i vs MUSCLE 5.3). *v2: scored and tested (`results/08`).*
- Reference structure / RSA state (4AKE open vs 1AKE closed RSA; ΔRSA
  contextual; alternate pair if approved); MaxASA scale.
- **Buried/exposed threshold** sensitivity (e.g., <0.10/>0.25 vs other
  prespecified cutoffs; three-class vs two-class).
- **Highly-conserved threshold** sensitivity (top quartile vs invariant-only /
  top-tertile).
- Domain stratification (all vs CORE/LID/NMP; active-site/binding inclusion/
  exclusion if defensibly annotated).
- Annotation inclusion/exclusion; hinge/transition definition; evidence-tier
  restriction; exclusion of inferred annotations.
- Gap-occupancy threshold: > 0.3 and > 0.2 vs primary > 0.5 (`reports/reviews/gap-occupancy-rule.md`).
- Chain/assembly for RSA (isolated chain A vs deposited AU), if open decision (g) adds it.

## Goal 8 — Provenance, reproducibility, independent review, sign-off (Stage F3–F4)

Provenance & reproducibility:
- Record tool versions, parameters, random seeds, input/output hashes,
  execution dates for every run (manifest per `manifests/runs.schema.yml`).
- Store machine-readable manifests for datasets, structures, alignments,
  conservation, SASA, stats runs.
- Use `configs/environment.yml` as the environment spec; record resolved
  versions in `manifests/software-versions.md` after creation.
- Prefer deterministic/scripted CLI workflows; no undocumented web-only
  steps (A3 local-only-primary).
- Maintain execution logs per `logs/README.md` (command, cwd, start/end,
  exit code, input/output hashes).

Independent review:
- At least one independent reviewer not involved in parameter selection or
  execution (D9; assign before Stage F).
- Record review in `reports/reviews/` using `reports/reviews/review-template.md`
  (date, reviewer role, scope, findings, severity, required actions, sign-off).
- No external reporting/manuscript claim without review sign-off (gate F).

Acceptance: key findings robust under pre-defined sensitivities; reviewer can
trace any result from figure/table back to raw accession and code version; no
undocumented manual steps.

---

# 6. Outstanding Decisions Requiring Human Approval

These remain open and gate downstream work:

*(D3 value finalised + moved to Completed decisions; **human sign-off
obtained — approval given**; record `reports/reviews/d3-cdhit90-signoff.md`;
approver recorded as Alex.)*

*(D4/D5/D6/D7 + annotation sources + D9 **approved/assigned/resolved**
2026-11-29; moved to Completed; record `reports/reviews/implementation-
approvals.md`. Remaining open work is execution (Goals 4→8) + finding-6 environment
closure + **final D9 sign-off before Gate F** (first independent review recorded, conditional `reports/reviews/d9-review-2026-11-29.md`).)*

- **D4/D5/D6/D7/D9/D10/annotation:** see **Completed decisions**. 
  **D9:** first independent review recorded (`reports/reviews/d9-review-2026-11-29.md`; conditional); finding-6 + Goals 4–8 + re-confirm before Gate F; human name recorded by owner.
- **D10 missing-residue modeling:** no modeling (confirmed; exclude
  unmapped/missing with QC; verified none in 4AKE/1AKE chain A).
- **Identified 2026-11-29 during reconciliation** (b, c, d, e, g, h resolved; see `reports/reviews/analysis-decisions-2026-11-29.md`):
  (a) D5 tool confirmation — IQ-TREE 3 vs Rate4Site (`reports/reviews/rate4site-decision-record.md`);
  (b) ~~IQ-TREE substitution model, tree and seed~~ — **resolved**: ModelFinder BIC choice on the final alignment, fixed seed 20261129; LG+I+G4 and BLOSUM62+F+I+G4 as sensitivity;
  (c) ~~scoring of invariant sites~~ — **resolved**: score = −rate;
  (d) ~~numeric gap/occupancy exclusion threshold~~ — **resolved 2026-11-29**: > 0.5 primary; 0.3 and 0.2 sensitivity (`reports/reviews/gap-occupancy-rule.md`);
  (e) ~~UniProt retrieval completeness~~ — **resolved**: v1 was truncated (695 hits; 500 fetched); complete re-download is v2 primary;
  (f) whether an AI reviewer satisfies D9 independence;
  (g) ~~RSA on isolated chain A vs the deposited assembly~~ — **resolved**: isolated chain A primary; asymmetric unit as sensitivity;
  (h) ~~MAFFT strategy~~ — **resolved**: L-INS-i for all alignments; FFT-NS-i and MUSCLE as sensitivity.
  **Still open:** (a) owner confirmation of IQ-TREE over Rate4Site (`rate4site-decision-record.md`); (f) D9 reviewer independence; review of the agent's implementation choices listed in the decision record.

Completed decisions (2026-11-29): A1 plan approval, A2 conda/micromamba
reproducibility standard, A3 local-only-primary web policy, A4 Python primary
language, A5 full machine-readable manifests, A6 preserve existing bibliography
(no destructive edits), A7 assign reviewer before Stage F, D2 bacteria-only +
reviewed-only primary + PF00406 family rule + no TrEMBL sensitivity,
**D3 CD-HIT-90%** (primary = 90% sequence identity, objective 1; one
representative per cluster; sensitivity **CD-HIT-70% + full curated pre-CD-HIT
pool (389)**; CD-HIT-80% pilot recorded; human sign-off recorded in
`reports/reviews/d3-cdhit90-signoff.md`, **approval given**; approver
recorded as Alex; CD-HIT-90% reduces redundancy but not taxonomic spread / phylogenetic
independence),
**D5 conservation metric + FINISHED** (phylogeny-aware primary + Shannon-
entropy baseline; **MAFFT v7.526 `--auto`** deterministic; **residue-mapping
rule locked** `column→pdb_chain→pdb_resseq→icode→aa`, P69441↔4AKE-A(+1AKE-A),
unmapped excluded+QC, no modeling),
**D4** (4AKE open apo + 1AKE closed AP5A, E. coli K12 chain A; reference 4AKE
chain A; 4AKE 2.20Å/1AKE 2.00Å; ligands removed SASA + recorded; no modeling;
no missing; altloc R167→A; **Goal 3 executed; structures + SHA-256 saved
`data/reference/structures/`; `manifests/structures.tsv` STR-001/002**; P69441
snapshot saved),
**D6** (FreeSASA + mkdssp cross-check; Tien MaxASA; reference-state RSA;
ΔRSA contextual; buried<0.10/partial0.10–0.25/exposed>0.25; top-quartile
conserved; sensitivity),
**D7** (H1 Spearman+Mann–Whitney U +effect+CI; H2 permutation+enrichment;
H3 accessibility-sufficiency no-predictive-models; BH-FDR; domain+gap+
annotation only; no extra metrics/docking/predictive modelling; pre-registered),
**annotation sources named + approved** (UniProtKB P69441 Binding site /
Mutagenesis / Modified residue / Region / FUNCTION+CATALYTIC EC2.7.4.3 [no
ACT_SITE on P69441] / INTERACTION P0A8T7,P77806 + BioGRID/IntAct/DIP/STRING/
FunCoup; PROSITE PS00113; Pfam PF00406/PF05191; InterPro; PDB 4AKE/1AKE/1ANK
AP5A annotation-only; PROSITE/Pfam + Adk motifs + characterised-mutation +
conformational-hinge/transition literature; evidence tiers; cross-species
mapping; no computed inference; snapshot saved),
**D9** (independent reviewer assigned [identity TBD]; `reports/reviews/
review-template.md` + `d9-reviewer-assignment.md`; not fabricated),
**D10** (no modeling),
**approvals record** (`reports/reviews/implementation-approvals.md`).
