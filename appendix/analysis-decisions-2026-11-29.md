# Decision record — open decisions resolved before analysis (2026-11-29)

**Approver:** Alex (project owner), via options presented in the agent conversation on 2026-11-29. Recorded by the AI agent; not independently verifiable beyond that record.
**Timing:** all decisions below were made **before any hypothesis test (H1–H3) was run**. No conservation–RSA association had been computed.
**General rule (owner instruction):** for each decision, the chosen option is the **primary** analysis and the other listed options are run as **labelled sensitivity analyses**.

| ID | Decision | Primary (chosen) | Sensitivity analyses (other options) | Evidence shown when deciding |
|---|---|---|---|---|
| e | Dataset / retrieval completeness | **Re-download all 695 entries** with pagination; re-run Goals 1–8 on this complete set ("v2") | v1 dataset (first 500 entries) | UniProt `x-total-results: 695` for the project query (release 2026_04, 04-Nov-2026); v1 fetched one page of 500 |
| b | IQ-TREE substitution model | **ModelFinder BIC choice on the final v2 alignment** (`-m TEST`); tree inferred under it with a fixed seed and kept in the project; site rates (`--rate`) from the same run | LG+I+G4; BLOSUM62+F+I+G4, both on the primary tree (`-te`) | v1 ModelFinder ranking (Q.YEAST+I+G4 best; LG+I+G4 2nd; BLOSUM62+F+I+G4 16th) |
| c | Scoring of invariant sites | **conservation_score = −rate** (finite; invariant sites tied at the maximum, 0) | none needed: percentile rank and 1/(rate+ε) give identical results for the rank-based tests (strictly monotone transforms) | 14 invariant v1 reference residues undefined under 1/rate |
| g | Structure for RSA | **Isolated chain A** (ligands/waters removed), as before | deposited asymmetric unit (chains A+B; ligands/waters removed), for both 4AKE and 1AKE | RUN-013: 4AKE chain B contact changes ACC at 21 chain-A residues |
| h | MAFFT strategy | **L-INS-i for every alignment** (`--localpair --maxiterate 1000 --thread 1 --reorder`); replaces `--auto` in D5 | FFT-NS-i (`--retree 2 --maxiterate 1000`) for the primary set; MUSCLE 5.3 (already planned) | RUN-011: `--auto` picked L-INS-i for 168 sequences, FFT-NS-i for 278/389 |

## Deviation (2026-11-30): `data_v1` sensitivity analysis dropped

**Approver:** Alex (project owner), 2026-11-30, in the agent conversation. Recorded by the AI agent.
**Timing:** **after** the single pre-registered run (RUN-025). This is therefore a post-hoc change to the analysis plan, recorded here and committed before the re-run.

- **What changes:** the `data_v1` sensitivity analysis (decision e's alternative: the truncated first 500-entry retrieval) is removed from `scripts/goal6_analysis.py` and `scripts/run_pipeline_v2.sh`. The analysis reports **19** sensitivity analyses instead of 20. No other test, setting or threshold changes.
- **Why:** the v1 set is a truncated subset of the same UniProt query, not an alternative method. It answers only "does the result change with fewer sequences?", which `red_nr70` (194 sequences) and `red_pool` (521 sequences) already answer more directly. It contributes nothing to the paper.
- **What it showed before removal (RUN-025, for the record):** ρ = −0.514 [−0.611, −0.405]; Cliff's δ = 0.610; 18 conserved-exposed residues; functional enrichment OR 23.47 (p < 0.0001). These agree with the primary result, so dropping it removes no contrary evidence.
- **Effect on other numbers:** none expected. Each test in `goal6_analysis.py` draws from its own seeded generator (`default_rng([SEED, crc32(key)])`), so the re-run (RUN-026) must reproduce every remaining value exactly; this is checked and recorded in RUN-026.
- **Files kept:** the v1 data, its manifest rows (DS-001–DS-008), run records (RUN-001–RUN-013) and the already-computed `data_v1` alignment, tree and rates (RUN-017, RUN-022, RUN-023) stay in the repository as provenance. They are not used by any reported result.

Earlier decisions still in force: D2 curation filters; D3 CD-HIT-90% primary (70% sensitivity; 80% pilot); D4/D6 structures, MaxASA, RSA classes; D7 tests; the gap rule (> 0.5; `gap-occupancy-rule.md`).

## Related method fact established the same day (not a decision)

`curated_adk_v1.fasta` was sorted by accession after curation, in an unrecorded step. `scripts/curate_from_raw.py` now sorts its output, and reproduces the stored v1 file byte-identically. CD-HIT results depend on this order: with unsorted input at 90%, 276 clusters form instead of 277, and 39 representatives differ. **Sorted-by-accession input is therefore part of the D3 method** and is used for v2. Representative choice is partly arbitrary among near-identical sequences; this is a stated limitation.

## Implementation choices made by the agent (for owner review)

The pre-registration (`docs/execution_steps.md` Goals 6–7; D7) does not specify these details. They were fixed in `scripts/goal6_analysis.py` and committed **before** the script was first run.

1. **"Highly conserved" (top quartile):** score ≥ the 75th percentile of the included residues' scores (inclusive, so ties at the threshold are included).
2. **Confidence intervals:** percentile bootstrap over residues, 10,000 resamples, seed 20261129.
3. **Permutation tests:** 10,000 label permutations, seed 20261129. Two-sided p with the +1 correction.
4. **Tests are two-sided** (direction reported separately), because the pre-registration does not state one-sided tests.
5. **Alternative RSA cut-offs for the threshold sensitivity analysis:** (i) binary at 0.20, (ii) binary at 0.25, in addition to the primary three-class 0.10/0.25.
6. **Annotation evidence restriction (sensitivity analysis):** only residues whose functional flags come from UniProt annotation (`evidence_tier = annotation`).
7. **BH-FDR families:** H1 family = overall + per-domain Spearman and Mann–Whitney tests; H2 family = all H2 tests. Sensitivity analyses are reported unadjusted, as robustness checks.
8. **Significance level:** none is stated in the pre-registration. The conventional BH-adjusted q < 0.05 is used to label "H0 rejected"; effect sizes and CIs are reported for every test regardless.
9. **Effect sizes:**
   - Cliff's δ (equal to the rank-biserial correlation for Mann–Whitney) for group comparisons; positive means the first group (buried / annotated) is more conserved. CIs come from a stratified bootstrap.
   - Odds ratios for enrichment use Haldane +0.5 when any cell is 0, with a Woolf 95% CI. Enrichment factor = P(annotated | conserved-exposed) / P(annotated | background).
10. **Permutation statistics:**
    - H2 comparison: Cliff's δ between annotated and remaining residues (two-sided on |δ|).
    - H2 enrichment: the number of annotated residues in the conserved-exposed set, with labels permuted within the relevant background ∪ conserved-exposed set. Two-sided p uses |observed − permutation mean|.
11. **Testability rule:** annotation families with no positive residues (`interaction_surface`), or with unverified calls only (`hinge`), are reported as not testable. Any comparison group with n < 3 is reported descriptively, without a p-value.
12. **Binary RSA cut-off sensitivity:** buried means RSA < c and exposed means RSA ≥ c.
13. **Robustness diagnostics:** fraction of tied conservation scores; leave-one-out range of the overall Spearman ρ; n per stratum; excluded residues with reasons.
14. **"Active-site exclusion" sensitivity:** H1 repeated with the 27 functionally annotated residues removed.
15. **Dynamics-evidence sensitivity:** the dynamics set restricted to conformational-transition residues with evidence tier ≠ `none`.
