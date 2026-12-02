# 09 — Caveats that must accompany the results in 07–08

> Written by hand on 2026-11-30, after the pre-registered run (RUN-025) and its re-run without one dropped sensitivity analysis (RUN-026; all other values identical). Every number below is taken from existing outputs, with the source given beside it; no new statistical test was run for this file. These caveats qualify `07_hypothesis_tests.md` and `08_sensitivity_analyses.md` and **should be reported alongside them** in the Results and Discussion. If the analysis is re-run, re-check the numbers against the cited sources; most recent re-run: RUN-028, verified to change only the generated tie statistic (results/07 Ties line) and matching ties_fraction fields, no number in this file.

## 1. The H2 enrichment depends on the open reference structure

**Finding as reported (07):** functionally annotated residues are strongly over-represented among conserved-exposed residues when RSA is taken from 4AKE, the open, apo structure: 12 of 19 conserved-exposed residues are functional, OR 20.0 [6.85, 58.36], q = 0.0002.

**Caveat:** with RSA taken from 1AKE (closed, Ap5A removed), only **4** residues are conserved-exposed (M1, R88, S129, T149). The functional enrichment **disappears**: OR 2.29, permutation p = 1.0 (`08`, row `rsa_closed`).

**Why:** of the 12 functional residues that are conserved-exposed in the open state, **11 are partially exposed or buried in the closed state**:
- partially exposed: P9, G10, G12, G14, T15, R36, L58, R119, R156, R167;
- buried: D158;
- still exposed: only R88 (RSA 0.295).

These are nucleotide-binding and catalytic residues that are exposed because the substrate cleft is open, and they become covered when the LID and NMP domains close. (Source: `tables/goal6_conserved_exposed.tsv`, `tables/goal6_residue_table.tsv`, columns `rsa_open` / `rsa_closed`.)

**How to report it:** the H2 result shows that conserved residues which are *exposed in the open, ligand-free state* are enriched for annotated functional sites, and that these are mainly residues lining the substrate cleft. It should not be generalised to "surface" residues independent of conformation. The reference-state choice (4AKE as reference, decision D4/D6) was pre-specified, but it is not neutral for H2.

**For contrast (H1 is not affected this way):** buried-versus-exposed conservation is *stronger* with closed-state RSA (ρ = −0.694 vs −0.515; `08`, `rsa_closed`). With the asymmetric unit, where the crystal partner chain covers the cleft, the enrichment is reduced but still present: 12 conserved-exposed residues, OR 12.4, p < 0.0001 (`08`, `rsa_au`).

## 2. Conservation scores are coarse, with many ties

**Caveat:** the primary score is −(posterior mean site rate) under Q.YEAST+I+G4. With only four gamma categories plus an invariant class, the rates fall on few distinct values.
- **Distinct values:** the 209 included residues take only **64** distinct scores, and **72.7%** (152 of 209) share their score with at least one other residue.
- **Concentration:** four values account for 129 residues (43, 32, 30 and 24 residues each).
- **Effect on "highly conserved":** the top-quartile threshold (−0.1650) coincides with a value shared by 43 residues. Because ties at the threshold are included (pre-set implementation choice 1), the set contains **57 residues rather than the nominal 52**.

(Sources: `07`, analysis set; `tables/goal6_residue_table.tsv`; `data/processed/v2/goal6/goal6_results.json`, `ties_fraction`.)

**Consequences:**
- Rank-based tests handle ties correctly, but heavy ties reduce resolution among the most conserved residues.
- Which residues count as "highly conserved", and so as conserved-exposed, depends on the tie at the threshold.
- The H2 enrichment survives both alternative definitions: invariant sites only (7 conserved-exposed; OR 51.7) and the top tertile (21; OR 15.4), both p < 0.0001 (`08`, rows `hc_invariant`, `hc_tertile`). Even so, individual residues near the threshold should not be over-interpreted.
- A finer rate model (more gamma categories or a FreeRate model) was not part of the pre-registration. It is a possible post-hoc check and must be labelled as such if done.

## 3. Residues are not independent, so p-values are optimistic

**Caveat:** every test treats the 209 residues as independent observations. They are not:
- neighbours in the sequence and in the 3-D structure share their structural environment, so their accessibility is correlated;
- they share alignment quality and phylogenetic history, so their conservation scores are correlated too.

The effective sample size is therefore smaller than 209. The reported p-values (and q-values) are anti-conservative, and confidence intervals from residue-level bootstrapping are probably too narrow. The size of this effect was not estimated; no spatial or sequence-block resampling was pre-registered.

**What is robust:**
- The H1 effect is large: ρ = −0.515 [−0.613, −0.404]; Cliff's δ = 0.61 [0.48, 0.73].
- It is stable to removing any single residue (leave-one-out ρ range −0.535 to −0.508).
- It is consistent in all 19 sensitivity analyses (`08`).

**How to report it:** state effect sizes with their CIs as the main result, and treat p-values as approximate. Smaller effects deserve the most caution: for example the per-domain NMP tests (n = 30; q = 0.071), the characterised-mutation family (n = 3), and the dynamics-evidence sensitivity result (OR 6.97, p = 0.011, unadjusted).

## 4. Further limitations already recorded elsewhere

- **The "dynamics" set is domain membership,** not residue-level evidence: all NMP (30–59) and LID (122–159) residues, 57 of 68 with evidence tier `none` (`05`).
- **Interaction surfaces could not be tested,** because there were no annotations; hinge calls are unverified.
- **Partial circularity in H2a:** some functional motifs (P-loop, DGFPR) were historically identified *because* they are conserved.
- **CD-HIT representatives depend on input order:** sorted input is fixed as part of the method (`01`). Representatives are not phylogenetically independent.
- **One structure per state; one family:** conclusions apply to bacterial Adk anchored on *E. coli* K-12 numbering.
- **Associations only:** no causal claim, and conservation is not proof of function (pre-registration scope).
- **Not yet externally reviewed:** all results await the D9 independent review (Gate F) before any external reporting.
