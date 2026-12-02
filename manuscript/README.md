# Writing the thesis — what to read, and where each fact comes from

Routing only. **This file deliberately contains no findings, no statistics and no
file sizes**, so that it cannot go stale and contradict the sources it points at.
If you want a number, follow the pointer.

Written 2026-11-30. Companion to the repository-level `README.md`, which explains
the project to a *reader*; this file is for whoever is *drafting*.

## Thesis structure, and the state of each part

| # | Section | File | Target | State |
| --- | --- | --- | --- | --- |
| 1 | Title Page & Front Matter | `front-matter.md` | 2–3 pp, ~100–200 w | drafted; placeholders open |
| 2 | Abstract | `Abstract.md` | — | drafted |
| 3 | Introduction & Literature Review | `Introduction & Literature Review.md` | — | **done; do not rewrite** |
| 4 | Materials & Methods | `methods.md` | — | drafted |
| 5 | Results | `Results.md` | 6–9 pp, ~1,500–2,000 w | drafted |
| 6 | Discussion & Future Research Proposal | `Discussion & Future Research Proposal.md` | 8–12 pp (~60/40 split), ~2,000–3,000 w | drafted |
| 7 | References | generated from `literature/review/references.bib` | 3–6 pp | verification pass, not writing |
| 8 | Appendices | `Appendices.md` | variable | drafted |

Target suggested length and suggested required content for each chapter: `guides/guide - *.md`.
Those are guides, not pre-registration — the figure suggestions in
`guides/guide - results.md` in particular are wording, not a commitment.

## Order of writing, and why

Write in this order. It is not the order the sections appear in: each step
below needs something the step before it produces.

1. **Results** (`Results.md`, new). The spine. Nothing else can be finished
   without it — the Discussion interprets it, the front matter lists its figures
   and tables, and the Abstract summarises it. Writing it first also fixes the
   final figure and table numbering that sections 1 and 6 depend on.
   Four required sub-sections: *Global Correlation* (H1 overall, Figure 1);
   *Domain-Specific Breakdown* (CORE vs LID/NMP, Figure 2 — report the NMP result
   as inconclusive, not null); *Outlier Identification* (the conserved-and-exposed
   residues, Figure 3 and `results/tables/goal6_conserved_exposed.tsv`);
   *Conformational State Comparison* (open vs closed RSA, Figure 4 and the
   `rsa_closed` row of the sensitivity table — `results/09` §1 is essential here).
   Lead with effect sizes and their confidence intervals; treat p and q as
   approximate, for the reason given in `results/09` §3.
2. **Discussion & Future Research Proposal** (`Discussion & Future Research Proposal.md`, expand).
   *Interpretation of Findings* first — this is the part that does not exist yet,
   and it should answer the Introduction's knowledge gap in its own terms.
   The material already in the file becomes *Study Limitations*. Then the
   *Proposed Research Plan* (Specific Aims & Hypotheses; Proposed Methodology;
   Expected Outcomes & Feasibility), then *Conclusion*.
3. **Materials & Methods alignment pass** (`methods.md`). Not a rewrite. Reconcile
   terminology and tense with the finished Results, confirm the four required
   sub-sections are present and in order (Dataset Curation; MSA & Conservation
   Scoring; Solvent Accessibility; Statistical Analysis), and check every
   parameter the Results now names is stated here once.
4. **Appendices** (`Appendices.md`). Check against the required content:
   accession lists for the PDB structures and UniProt sequences; per-residue
   conservation and RSA tables; the analysis and figure scripts. Point at the
   repository files rather than pasting bulk data into the document.
5. **Title Page & Front Matter** (`front-matter.md`, new). After the body,
   because the Table of Contents, List of Figures and List of Tables can only be
   correct once headings and numbering are final. Use the placeholder convention
   below for anything not known.
6. **References.** A verification pass, not writing: confirm every `[@Key]`
   resolves against the `.bib`, and that all software, databases and primary
   literature actually used are cited.
7. **Abstract** (`Abstract.md`, new). **Last.** It is a summary of a finished
   document, and writing it earlier guarantees it will disagree with the body.
   Five labelled parts: Context; Objective; Approach; Key Findings;
   Significance/Future Direction. Every number in it must already appear in the
   Results.

Section 3, the Introduction & Literature Review, is already written and
citation-audited. **Do not rewrite it.** Touch it only to fix a specific error,
or to add a forward reference once the Results exist.

## Placeholders

Anything not yet known — supervisor's name, student number, submission date —
goes in as `[[PLACEHOLDER: what is missing]]`. One greppable token, so the whole
document can be checked before submission with:

```
grep -rn "\[\[PLACEHOLDER" manuscript/
```

The title page needs: project title; author name; student number; supervisor;
co-supervisor or second reader if applicable; department; institution; submission
date. **The author's name is a placeholder too** — the name in the repository
README was inferred from git metadata and has never been confirmed, so it must
not be copied into the title page unchecked.

Seed the List of Abbreviations from terms actually used in the text: Adk, ASA,
BH-FDR, CI, CORE, LID, MSA, NMP, PDB, RSA, SASA. Expand each at first use in the
body as well.

## Where each class of fact is authoritative

| To state… | Read | Never take it from |
| --- | --- | --- |
| a test statistic, CI, q-value | `results/tables/goal6_*.tsv`, `goal8_*.tsv` | prose summaries |
| what a test showed, in words | `results/07_hypothesis_tests.md`, `results/08_sensitivity_analyses.md` | — |
| a caveat that qualifies a result | `results/09_caveats_and_limitations.md` | — |
| anything about a figure | `figures/<name>.caption.md` | the figure image |
| a method, parameter or version | `manuscript/methods.md`, `manifests/software-versions.md` | memory |
| why a choice was made | `reports/reviews/analysis-decisions-2026-11-29.md` | — |
| a term's exact meaning | `docs/GLOSSARY.md` | — |

The captions in `figures/` are generated from the frozen result tables by
`scripts/goal9_figures.py`, so a number quoted from a caption and a number quoted
from `results/tables/` cannot disagree. Prefer either over retyping.

## Two documents to route around while drafting

`PROJECT_OVERVIEW_AND_RESEARCH_STATE.md` and `docs/execution_steps.md` are the
project's state and planning record. They are long **because they deliberately
retain superseded sections** — earlier dataset versions, corrected status boxes,
decisions later revised — each kept for provenance and marked as superseded.

That makes them authoritative about *history* and unsafe as a source for
*current numbers*: a figure quoted from a superseded box can be wrong now. They
are not to be deleted or trimmed, and they remain the right first read when the
question is "why is the repository in this state?" or "what was decided when?".
For drafting prose, go to `results/` instead.

## Rules that bind the writing

1. **Associations only.** No causal language. Conservation is not evidence of
   function; say "is associated with", not "causes" or "determines".
2. **Pre-registration is the project's main claim to credibility.** The tests,
   thresholds and families were fixed in writing before any of them ran
   (`reports/reviews/analysis-decisions-2026-11-29.md`). Any analysis added now
   is post-hoc and must be labelled as such, reported beside the pre-registered
   result rather than in place of it, and recorded as a decision.
3. **Gate F is open.** The D9 independent review has not been completed, and an
   AI review does not satisfy it. Nothing here may be reported externally until
   it is.
4. **Scope.** Conservation, RSA and existing annotation only — no packing,
   contacts or secondary structure as a metric, no docking, no predictive
   modelling, no molecular dynamics. The *Proposed Research Plan* in section 6 is
   the one place work beyond this scope may appear, and it must read
   unmistakably as proposed future work, never as something done here.
5. **Label every claim** as documented, verified or inferred, and flag
   contradictions rather than resolving them silently.

## Conventions

- Citations are Pandoc Markdown (`[@Key]`) against `literature/review/references.bib`.
  After any `.bib` edit, re-check that every cited key resolves and that no entry
  has a field line missing its trailing comma.
- Repository-derived facts carry a provenance pointer, literature claims a bare
  `[@Key]`. The pointer is a **Markdown comment on its own line**, preceded by a
  blank line so it is a raw-HTML block:

  ```
  <!-- Project source: results/tables/goal6_h1.tsv -->
  ```

  Pandoc's LaTeX and PDF writers drop raw HTML, so these do not appear in the
  submitted document while remaining visible in the source for checking. Confirm
  that at the first build. **Do not use the older visible `**[Project source:
  path]**` form in new text** — a file path inside the body of a printed thesis
  reads as an editing artefact. `Introduction & Literature Review.md` still carries
  visible tags from before this convention changed; convert them in one pass
  before submission. If the
  provenance should be visible to an examiner, put it in the Appendices as a
  single table mapping claims to source files, not inline against each sentence.
- Every computational run has a `logs/RUN-NNN.log` and an append-only row in
  `manifests/runs.tsv`. Correct a manifest by adding a row, never by editing one.
