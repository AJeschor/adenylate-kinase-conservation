# Conservation and solvent accessibility in bacterial adenylate kinase

An honours research project asking a single question: **when a residue in a protein is evolutionarily conserved, how much of that is explained by it being buried?**

Conservation is routinely used as evidence that a residue matters. But a residue can be conserved for very different reasons — because burying it is structurally necessary, or because it binds a substrate, or because it tunes a conformational change — and the conservation score alone cannot tell those apart. This project takes one well-characterised bacterial enzyme, measures conservation and burial at every residue, and asks how far burial goes toward explaining the pattern.

The system is **adenylate kinase (Adk)** from *Escherichia coli* K-12 (UniProt P69441, 214 residues), a small enzyme that keeps the cell's adenine-nucleotide pools balanced by catalysing ATP + AMP ⇌ 2 ADP. It is a good test case because it is small, structurally solved in both open and closed states, and has decades of mutagenesis behind it.

---

## Status

**Analysis complete.** The pre-registered tests have been run once, with the analysis code committed before it was first executed. Results are in `results/07_hypothesis_tests.md` and `results/08_sensitivity_analyses.md`, and are marked *FINAL* for v2. They are still pending the D9 independent review (Gate F), and should not be cited externally before it.

Two rules govern how everything here is written, and they are worth knowing before you read any number:

1. **Associations only — never causation.** Nothing in this project can show that burial *causes* conservation.
2. **Conserved ≠ functional.** A high conservation score is not evidence that a residue is functionally important.

---

## What was found

Reported here only so you know what the repository contains. The full results, with confidence intervals, effect sizes and 19 sensitivity analyses, are in `results/`.

| Question | Result |
|---|---|
| Does conservation track burial? (H1) | Spearman ρ = **−0.515** [−0.613, −0.404], q < 0.0001 |
| Are buried residues more conserved than exposed ones? (H1) | Cliff's δ = **0.610** [0.478, 0.733], q < 0.0001 |
| Are functionally annotated residues more conserved? (H2) | Cliff's δ = **0.744** [0.586, 0.875], q = 0.0002 |
| Conserved residues that are nonetheless exposed | **19** of 209 analysed residues |

A negative ρ means more conserved residues tend to be less exposed. The relationship is real and moderately strong — and 19 residues sit squarely against it, which is the part the project finds interesting.

---

## How to read this repository

If you are here for the science, read in this order:

1. **`manuscript/Introduction & Literature Review.md`** — the problem, the literature, and the hypotheses. Start here.
2. **`manuscript/methods.md`** — what was actually done, step by step.
3. **`results/README.md`** — index to the results, then `results/07_hypothesis_tests.md` for the tests themselves.
4. **`results/09_caveats_and_limitations.md`** — read this *with* the results, not after. It is hand-written and lists the things that qualify every number above.
5. **`manuscript/Discussion.md`** — interpretation.

If you are here to check the work:

- **`reports/reviews/analysis-decisions-2026-11-29.md`** — every analysis choice, fixed and committed *before* any test was run.
- **`manifests/`** — machine-readable record of every dataset, structure and run, with SHA-256 checksums.
- **`logs/RUN-*.log`** — one JSON record per computational step: command, versions, parameters, seed, inputs, outputs, timestamps.
- **`docs/execution_steps.md`** — the master plan and current status box.

New to the terminology? See **`docs/GLOSSARY.md`**.

---

## Repository map

| Path | What it holds |
|---|---|
| `manuscript/` | The written thesis chapters — introduction, methods, discussion, appendices |
| `results/` | Generated results compendium, sections 01–09, plus machine-readable tables |
| `data/raw/` | Exactly what was downloaded from UniProt and the PDB, unmodified |
| `data/reference/` | The reference sequence and structures (P69441, 4AKE, 1AKE) with checksums |
| `data/processed/v2/` | **The analysis dataset.** Curated sequences, alignments, tree, conservation, RSA |
| `data/processed/` (top level) | Superseded first-pass outputs, kept for provenance — see `data/README.md` |
| `scripts/` | Every computational step, as deterministic command-line scripts |
| `reports/reviews/` | Decision records, sign-offs and the pre-registration |
| `manifests/` | Dataset, structure, run and software manifests (append-only, checksummed) |
| `logs/` | Per-run provenance records |
| `configs/` | Conda environment specification |
| `literature/review/` | BibTeX bibliography |
| `docs/` | Execution plan, curation protocol, glossary |

---

## Reproducing the analysis

Everything runs from a pinned conda environment. The authoritative lock file is `manifests/conda-linux-64.explicit.txt` (linux-64 only).

```bash
# 1. Build the environment. Use the explicit lock for a bit-for-bit rebuild:
micromamba create -p .conda/ak-conservation --file manifests/conda-linux-64.explicit.txt
#    (configs/environment.yml is the human-readable spec; re-solving it may pull
#     different transitive dependencies.)

# 2. Run the pipeline: curation → CD-HIT → alignment → tree → conservation → RSA
bash scripts/run_pipeline_v2.sh data/raw/uniprot_bacterial_adk_reviewed_20261130-040612.tsv

# 3. Run the pre-registered hypothesis tests and sensitivity analyses
micromamba run -p .conda/ak-conservation python scripts/goal6_analysis.py
```

Step 3 takes roughly 10–15 minutes — it runs on the order of 1.4 million bootstrap and permutation resamples under a fixed seed (20261129), so the numbers reproduce exactly.

External tools used: CD-HIT 4.8.1, MAFFT 7.526, MUSCLE 5.3, IQ-TREE 3.1.4, FreeSASA 2.2.1, mkdssp 4.6.1. Versions are recorded in `manifests/software-versions.md`.

---

## How the analysis works, in brief

**Sequences.** 695 reviewed bacterial adenylate kinase entries were retrieved from UniProtKB, filtered to 521 (length 150–250 aa, Pfam PF00406, no exact duplicates), then reduced to 354 non-redundant representatives at 90% identity with CD-HIT. The *E. coli* reference was added back, giving an analysis set of **355 sequences**.

**Conservation.** The 355 sequences were aligned with MAFFT L-INS-i (355 × 308 columns). IQ-TREE 3 inferred a tree and estimated a per-site evolutionary rate by empirical Bayes, under the model ModelFinder selected by BIC (Q.YEAST+I+G4). Conservation is defined as `−rate`, so higher means more conserved and invariant sites are finite. A Shannon-entropy score is kept as a baseline comparison.

**Burial.** Relative solvent accessibility (RSA) was computed with FreeSASA on chain A of PDB **4AKE** (open, apo, 2.20 Å), normalised by the Tien et al. maximum-ASA scale. Residues are classed buried (< 0.10), partial (0.10–0.25) or exposed (> 0.25). The closed structure (1AKE, 2.00 Å) provides a second state for context.

**Filtering.** Residues whose alignment column is more than 50% gaps are excluded from the primary tests — 5 residues, leaving **209 of 214**.

**Testing.** Spearman correlation and Mann–Whitney U for H1; permutation tests for H2; descriptive comparison for H3. Effect sizes with bootstrap confidence intervals throughout, Benjamini–Hochberg correction within hypothesis families, and 19 sensitivity analyses varying the conservation metric, substitution model, alignment, redundancy threshold, RSA state and thresholds.

---

## Why the thresholds were fixed in advance

Every analysis choice — which residues count as buried, what "highly conserved" means, which tests are run — was written down and committed to git **before** any test was executed. That record is `reports/reviews/analysis-decisions-2026-11-29.md`, and the commit history shows it preceded the first run.

This matters because thresholds chosen after seeing results can manufacture significance. Fixing them in advance costs nothing when the analysis is honest and protects against the most common way quantitative biology goes wrong.

One change was made after the run, and it is recorded in the same file: a redundant sensitivity analysis was dropped. Every other number was reproduced exactly when the analysis was re-run.

---

## Scope limits

Deliberately **not** included: additional structural metrics such as packing density or contact number, molecular dynamics, docking, and predictive modelling. The project uses conservation, solvent accessibility and existing annotation, and nothing else.

This is a real limitation, not just a boundary. Some published work reports that local packing density predicts evolutionary rate better than solvent accessibility does; because packing is not measured here, this study cannot adjudicate that question, and part of the association reported above may reflect packing that was not measured.

---

## Citation and licence

Licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/). See `LICENSE` for the full text.

You are free to share and adapt this material, including commercially, provided you give appropriate credit, link to the licence, and indicate if changes were made.

**Attribution:** Alex Jeschor, *Conservation and solvent accessibility in bacterial adenylate kinase* (2026), https://github.com/AJeschor/adenylate-kinase-conservation — licensed CC BY 4.0.

If you use the analysis, please also cite the underlying tools listed in `manifests/software-versions.md`.

Upstream data carry their own terms: structures 4AKE and 1AKE are from the RCSB Protein Data Bank, and sequences are from UniProtKB (Swiss-Prot). The licence above covers this project's own content, not the redistributed source data.
