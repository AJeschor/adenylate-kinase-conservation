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
>    `data/reference/README.md` and `reports/taxonomic_diversity.md`.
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
6. **IQ-TREE 3 is the phylogeny-aware conservation tool.** It was confirmed as the D5 tool by the project owner on 2026-11-30. [Verified]

**Maturity:** about midway through stage C, with a run of stage D whose outputs have not been validated. The design and pre-registration are unusually thorough for a project at this stage. The executed pipeline has integrity defects (items 1–3) that must be fixed before any statistic is computed. The project is **not** at a point where results could be reported.

---

> **Trimmed 2026-11-30.** This document used to restate the thesis. Sections 2–6,
> 7.2–7.6, 8–10, 11.1–11.3 and 18 duplicated
> `manuscript/Introduction & Literature Review.md`, `manuscript/methods.md`,
> `manifests/software-versions.md` and `literature/review/references.bib`, and were
> removed; those files are now the single authoritative source for background,
> method detail, software versions and references. What remains is the material
> that exists nowhere else: current status, the v1 provenance record, known issues
> and outstanding decisions, the critical assessment, the roadmap and the source
> inventory.
>
> **Section numbers are deliberately unchanged**, so the numbering is now
> discontinuous. Other documents and this project's own brief cite "§13–17" and
> "§19"; renumbering would silently break those references.
>
> A per-section record of what was removed and why is in
> `docs/REDUNDANCY_AUDIT.md` under "Overview coverage check".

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

## 11. Software Dependencies and Their Roles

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
| T2 | IQ-TREE model and tree used for the rates ≠ documented ≠ ModelFinder best; rate file comes from an unrecorded `/tmp` run; checksums mismatch | **Blocker** | `manuscript/methods.md`, conservation estimation |
| T3 | Goal 5 executed with no run record; docs claim it was not executed | Major | `data/processed/rsa_per_state.tsv` etc. |
| T4 | Environment spec and locks omit IQ-TREE; spec unpinned; explicit lock malformed | Major | §11.4 |
| T5 | UniProt query probably truncated at 500 | Major (sampling) | `scripts/curate_sequences.py:47–53` |
| T6 | No version control | Major | no `.git` |
| T7 | No gap/occupancy exclusion rule set or applied; 102/316 columns are >50% gaps | Major (pre-registration gap) | `conservation_mapped.tsv` |
| T8 | `domain` empty in the combined table; `qc_flag` hard-coded `PASS` | Moderate | `scripts/goal5_rsa.py:180–181` |
| T9 | `|| true` masks failures in `run_goal4.sh`; phase-2 model hard-coded | Moderate | `scripts/run_goal4.sh:35,48,50` |
| T10 | DSSP cross-check not implemented as a comparison | Moderate | `scripts/run_goal5.sh:23–28` |
| T11 | CD-HIT-70% sensitivity dataset and MUSCLE not produced or installed | Moderate | `manuscript/methods.md`, redundancy reduction; §11.4 below |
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
- `docs/execution_steps.md` Goal 6 still says "Decision pending: final approval of … (D7)", while that file's §6 lists D7 as completed (another minor contradiction).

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
- The MaxASA scale and SASA algorithm are mismatched (`manuscript/methods.md`, SASA and RSA). RSA values above 1 are possible but none are flagged here. Terminal residues inflate RSA.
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
3. **Complete the environment record** so that IQ-TREE 3.1.4 appears in the spec and the lock. Generate a valid explicit lock.
4. **Re-run phylogeny-aware scoring reproducibly.** Use the decided model, a fixed seed, a project-local tree, and no `/tmp` paths. Fix the invariant-site scoring. Assert that all 214 reference residues have finite scores.
5. **Re-run Goal 5** through `run_goal5.sh`, with the domain-column fix and a run record. Then compare FreeSASA with DSSP ACC.
6. **Resolve the retrieval-truncation question** before any statistics.
7. Only then implement Goal 6 as pre-registered.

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
| `reports/taxonomic_diversity.md` | Objective-1 diversity check | **v1, superseded** (banner added 2026-11-30; current counts in `results/01_sequence_dataset.md`) |
| `reports/reviews/d3-cdhit90-signoff.md` | D3 approval | Current |
| `reports/reviews/d9-review-2026-11-29.md` | First independent review (14 findings) | Pre-dates Goal 4/5 execution |
| `reports/reviews/d9-reviewer-assignment.md` | D9 assignment | Current |
| `reports/reviews/implementation-approvals.md` | D4–D10 approvals | No conservation-tool decision (confirmed separately, 2026-11-30) |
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
- `~/.local/share/Trash/info/*.trashinfo`: original paths and deletion times of project files.
- `~/.zsh_history`: only entries mentioning IQ-TREE/micromamba install commands. Part of this inspection was blocked by a permission control.
- None of the trashed project documents were read.

### 19.7 Not inspected
- `.venv/` and `.conda/` package contents (beyond `bin/` and `conda-meta` listings).
- `tools/mafft-7.526` binaries.
- UniProt and RCSB online, for example to verify truncation. No network requests were made.
- The trashed project documents.

---
*End of report. Generated 2026-11-29 by read-only inspection; no project data, code, configuration or environment was modified.*
