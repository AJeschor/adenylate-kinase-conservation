# Software and Environment Versions

**Finding 6 CLOSED (verified 2026-11-29).** Project-local reproducible env.
Do **not** copy spec→resolved; values below were version-checked.

## Environment (current, verified)
- **Environment manager:** **micromamba 2.10.0** (`.tools/bin/micromamba`, project-local); conda-forge + bioconda; **no system conda/mamba needed**; no sudo.
- **Conda environment:** **`.conda/ak-conservation`**; **Python 3.11.16**; name `adenylate-kinase-conservation`.
- **Spec:** `configs/environment.yml` — direct dependencies pinned to resolved versions, including **`bioconda::iqtree=3.1.4`** (updated 2026-11-29; previously unpinned and missing IQ-TREE).
- **Pinned/locked:** `manifests/conda-linux-64.explicit.txt` (valid `@EXPLICIT` lock, 180 packages with per-package md5; regenerated 2026-11-29 via `micromamba env export -p .conda/ak-conservation --explicit`), `manifests/conda-linux-64-packages.txt`, `manifests/software-versions.txt`, this record. Checksums in `manifests/SHA256SUMS`.
- **Lock history (correction, 2026-11-29):** the lock files captured at 15:18 **omitted IQ-TREE** (installed ~16:30) and the explicit file **lacked the `@EXPLICIT` marker**; a dry-run `micromamba create --file` from it failed. The regenerated lock dry-runs successfully (180 packages). Re-solving the pinned `environment.yml` (strict channel priority, dry-run) reproduced the same 180 package versions and builds on 2026-11-29; that equivalence may drift as channels change, so the explicit lock is authoritative. Rebuild: `micromamba create -p .conda/ak-conservation --file manifests/conda-linux-64.explicit.txt`. Platform-specific (linux-64 only).
- **Separate `.venv` (Python 3.15.2; numpy/scipy/pandas/biopython; `requirements.lock`): left untouched; NOT the project env.**
- **System Python 3.15.2 (`/usr/bin/python3`) + pip 26.1.2: present; not used for project env.**

## Scientific / bioinformatics tools (verified installed + version-checked + smoke)
- **MAFFT 7.526** (`mafft`; smoke tested). Cite `[@Katoh2013MAFFT]`. (Also `tools/mafft-7.526` fallback + `MAFFT_BINARIES`; conda env preferred.)
- **CD-HIT 4.8.1** (`cd-hit`; **corrected smoke test PASSED**: clustering + `.clstr`, n=5→1). Cite `[@Fu2012CDHIT; @Li2006CDHIT]`.
- **FreeSASA 2.2.1 + freesasa-python 2.2.1** (`freesasa`; Python module OK; **not a CLI**; no `__version__` attr). Cite `[@Mitternacht2016FreeSASA]`. (Goal 5.)
- **DSSP / mkdssp 4.6.1** (`mkdssp`). Cite `[@Kabsch1983DSSP; @Touw2015DSSP]`. (SASA cross-check; not used as an added metric.)
- **IQ-TREE 3.1.4** (`iqtree3` + `iqtree`; **D5 PRIMARY phylogeny-aware conservation**; `--rate` empirical-Bayes site rates → `.rate`; `--mlrate`; **replaces Rate4Site**; installed + version verified). Cite **`[@Wong2026IQTREE3]`** + `[@Nguyen2015IQTREE]`. **Caveat:** site rates conditional on selected rate-heterogeneity model; model-selection + tree inference documented + justified; **not model-independent.**
  **Correction (2026-11-29):** ModelFinder selected **Q.YEAST+I+G4**, not BLOSUM62+F+I+G4; the rates on disk were computed with `-m BLOSUM62+I+G4` on an unpreserved `/tmp` tree. Outputs are provisional (see `docs/execution_steps.md` status correction).
- **Rate4Site:** 3.2 source investigated (patched build + CLI smoke tests), then deleted; **not used**. See `reports/reviews/rate4site-decision-record.md` (historical `[@Pupko2002Rate4Site]`).
- **Tools actually used for the existing MSA/Shannon outputs (RUN-008):** standalone `tools/mafft-7.526` + `.venv` (Python 3.15.2; numpy 2.5.5, scipy 1.18.1). These ran before the conda env existed.
- **ConSurf:** literature comparator; not used as primary `[@Ashkenazy2010; @Ashkenazy2016]`.
- **MUSCLE 5.3** (`muscle`; bioconda `h9948957_3`; installed 2026-11-29 with `--freeze-installed`, no other package changed; MAFFT-vs-MUSCLE sensitivity, RUN-012). Cite `[@Edgar2022MUSCLE5]`, not the v3 paper `[@Edgar2004MUSCLE]`. Environment now has 181 packages; lock, spec and SHA256SUMS regenerated, and both lock and pinned spec pass a dry-run create.
## Python packages (in `.conda/ak-conservation`, verified)
- **Python 3.11.16**; NumPy `[@Harris2020NumPy]`; SciPy `[@Virtanen2020SciPy]`; pandas `[@McKinney2010pandas]`; Matplotlib `[@Hunter2007Matplotlib]`; seaborn `[@Waskom2021Seaborn]`; scikit-learn `[@Pedregosa2011ScikitLearn]`; statsmodels `[@Seabold2010Statsmodels]`; Biopython `[@Cock2009Biopython]`; PyYAML; pytest.
- Exact resolved versions: `manifests/conda-linux-64-packages.txt` + `conda-linux-64.explicit.txt` + `software-versions.txt`.

## Software citations
See `manuscript/methods.md` "Software citations" + `literature/review/references.bib`. **Canonical; verify DOI/version in production.** PyYAML/pytest/micromamba/conda/Python-PSF mentioned; not scientific-citation-required.

## Machine
- **OS:** Fedora Linux 45; kernel 7.3.6-300.fc45.x86_64; x86_64. (unchanged)

## Record
- **Date recorded:** 2026-11-29. **Recorded by:** AI agent (read-only verification + version checks + smoke tests; no destructive edits).
- **No scientific *result* claimed;** Goal 4 executed (phylogeny-aware scores provisional). Goal 5 outputs exist but are provisional, with no run record. Goals 6–8 not run. (Corrected 2026-11-29.)
