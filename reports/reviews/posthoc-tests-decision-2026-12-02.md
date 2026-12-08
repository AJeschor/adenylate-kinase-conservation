# Decision record — post-hoc analyses authorised 2026-12-02

**Decision ID:** D-POSTHOC-001
**Date:** 2026-12-02
**Decided by:** project owner (Alex Jeschor), in session, after being shown that
the pre-registered results were already known.
**Recorded by:** AI agent.

## Question put to the owner

Whether to run additional analyses after the pre-registered results were known,
and if so which. Four candidates were offered, each confined to conservation,
RSA and existing annotation. The owner selected **all four**.

## Decision

Run, as explicitly post-hoc analyses:

| # | Analysis | Rationale |
|---|---|---|
| A | Free-rate heterogeneity (Q.YEAST+R4, +R6) as the conservation metric | `-m TEST` never evaluated a free-rate model; the score-tie limitation follows directly from four gamma categories |
| B | Moving-block bootstrap over residue order | the non-independence caveat was stated but never quantified |
| C | McNemar exact test, open vs closed conserved-exposed membership | the state comparison was described, not tested |
| D | Alternative MaxASA scales (Miller, Sander, Ahmad) | normalisation dependence was untested |

## Conditions attached to the decision

1. **The pre-registered analysis is unchanged.** No pre-registered threshold,
   test, model or primary estimate is revised. `07_hypothesis_tests.md` and
   `08_sensitivity_analyses.md` are not regenerated or edited.
2. **Results are reported separately and labelled.** They appear in
   `results/10_posthoc_analyses.md` and in a clearly marked post-hoc section of
   the manuscript, never merged into the pre-registered tables.
3. **Scope rules are unchanged.** No packing, contact or secondary-structure
   metric; no docking; no predictive modelling; no molecular dynamics. A
   *spatial* block bootstrap was explicitly ruled out on these grounds and only a
   *sequence* block bootstrap was run.
4. **Estimators are inherited, not reimplemented.** `scripts/posthoc_analysis.py`
   imports the Spearman, Cliff's delta, permutation and enrichment functions from
   `scripts/goal6_analysis.py`.
5. **Associations only.** Nothing below licenses a causal claim.

## Consequence the owner should note

Analysis A found that Q.YEAST+R6 fits the data substantially better than the
pre-registered Q.YEAST+I+G4 (ΔBIC -261.4 on the same fixed tree),
and that the free-rate model class was absent from the ModelFinder candidate set.
This is a defect in the model-selection *procedure*, not in its execution. It is
**not** grounds for silently switching the primary model: the pre-registered
model stays primary, and the better-fitting model is reported as a post-hoc
check. A future pre-registration should invoke ModelFinder with a candidate set
that includes free-rate models.

The substantive conclusions are unchanged under the better-fitting model
(ρ -0.512 against -0.515; functional enrichment OR
28.32 against 20.00), so no result in the thesis is
withdrawn or weakened by this finding.

## Gate-F note

The D9 independent review of the executed analysis is still outstanding. These
post-hoc analyses are additional material for that review, not a substitute for
it, and the reviewer should be told that they were added after the pre-registered
results were known.

## Records

- Script: `scripts/posthoc_analysis.py`
- Run records: `logs/RUN-029.log` (IQ-TREE free-rate), `logs/RUN-030.log` (analyses)
- Results: `results/10_posthoc_analyses.md`, `results/tables/posthoc_*.tsv`
- Figure: `figures/P1_posthoc_summary.png`
