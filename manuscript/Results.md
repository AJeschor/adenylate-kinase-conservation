# Results

All estimates below are associations. Conservation is not evidence of function,
and no causal claim is made or implied.

## Analysis set

The complete UniProtKB retrieval returned 695 reviewed bacterial adenylate kinase
entries, of which 521 survived curation; clustering at 90% identity then yielded
354 representatives; because the *Escherichia coli* K-12 reference P69441 was not
itself a representative, it was added, giving an analysis set of 355 sequences.
These were aligned with MAFFT L-INS-i to 308 columns, and site rates were
estimated by IQ-TREE 3.1.4 under the ModelFinder BIC-selected model Q.YEAST+I+G4.
Conservation is the negative of the empirical-Bayes posterior mean site rate, so
that higher values denote stronger conservation and zero denotes an invariant
site. Relative solvent accessibility (RSA) was computed with FreeSASA on the
isolated chain A of PDB 4AKE, the open, apo structure, and scaled by the Tien et
al. (2013) theoretical maximum.

<!-- Project source: results/01_sequence_dataset.md; results/02_alignments_and_gap_rule.md; results/03_conservation.md; results/04_solvent_accessibility.md -->

Of the 214 reference residues, five (A186–N190) fall in alignment columns more
than half gap and were excluded by the pre-registered gap rule, leaving **209
residues** in every test reported here. These divide into 61 buried (RSA < 0.10),
35 partially exposed and 113 exposed (RSA > 0.25). Fifty-seven residues meet the
pre-registered definition of highly conserved — conservation in the top quartile,
score ≥ −0.1650 — a set larger than the nominal 52 because 43 residues are tied at
the threshold value. Ties are pervasive: 72.7% of included residues share a score
with at least one other. Conservation and accessibility along the sequence, with the domain architecture,
are shown in Supplementary Figure S1. Tests were corrected for multiple
comparisons by the Benjamini–Hochberg procedure within two pre-registered
families, H1 (8 tests) and H2 (20 tests).

<!-- Project source: results/07_hypothesis_tests.md -->

Two consequences of the data structure govern how the numbers below should be
read. First, residues are not independent observations: neighbours in sequence
and in space share both structural environment and phylogenetic history, so the
effective sample size is smaller than 209 and the nominal p-values are
anti-conservative. Effect sizes and their confidence intervals are therefore the
primary quantities throughout, and p and q values are reported as approximate.
Second, the heavy ties limit resolution among the most conserved residues, so
membership near the top-quartile threshold should not be over-interpreted.

<!-- Project source: results/09_caveats_and_limitations.md §2–§3 -->

## Global correlation between accessibility and conservation

Across all 209 residues, conservation falls as solvent accessibility rises
(Figure 1).
![**Figure 1. Evolutionary conservation decreases as relative solvent accessibility increases across the 209 analysed residues of *Escherichia coli* adenylate kinase.** Each point is one reference residue of *E. coli* K-12 adenylate kinase (UniProt P69441), plotted by relative solvent accessibility (RSA) computed with FreeSASA 2.2.1 (Lee–Richards, 1.4 Å probe) on the isolated chain A of PDB 4AKE (open, apo; ligands and waters removed) and expressed as a fraction of the Tien et al. (2013) theoretical maximum accessibility, against conservation, defined as the negative of the empirical-Bayes posterior mean site rate estimated by IQ-TREE 3.1.4 under Q.YEAST+I+G4 from 355 bacterial adenylate kinase orthologues aligned with MAFFT L-INS-i (308 alignment columns), so that higher values denote stronger conservation and 0 denotes an invariant site. Point colour denotes structural domain (CORE, n = 141; NMP, n = 30; LID, n = 38). Vertical dashed lines mark the pre-registered RSA class boundaries (buried < 0.10, exposed > 0.25); the horizontal dotted line marks the 14 invariant sites. Open rings mark the 19 residues meeting the pre-registered conserved-and-exposed criterion (conservation in the top quartile, score ≥ −0.1650, together with RSA > 0.25), of which 12 carry an independent functional annotation; the three most accessible of these are labelled. Marginal histograms show the univariate distributions. Spearman's rank correlation is ρ = −0.515 (95% bootstrap CI −0.613 to −0.404; Benjamini–Hochberg q < 0.0001 within a family of 8 tests; n = 209), from 10,000 bootstrap resamples. Five reference residues (A186, E187, A188, G189, N190) were removed by the pre-registered gap rule (alignment column gap fraction > 0.5) and are not included. All estimates are associations; conservation alone is not evidence of function and no causal interpretation is implied.](figures/F1_rsa_vs_conservation.png)
 Spearman's rank correlation is **ρ = −0.515, 95% bootstrap CI
[−0.613, −0.404], q < 0.0001**. The negative sign means that the more conserved a
residue is, the less exposed it tends to be.

The same relationship holds when accessibility is reduced to the pre-registered
classes. Comparing the 61 buried residues with the 113 exposed ones gives
**Cliff's δ = 0.610 [0.478, 0.733], q < 0.0001**, a positive δ indicating greater
conservation among buried residues. Median conservation decreases monotonically
across the three classes — buried −0.1666, partially exposed −0.5338, exposed
−1.0746 — so the effect is not produced by the two extreme classes alone. The
overall correlation does not depend on any single residue: leaving each one out in
turn moves ρ only within [−0.535, −0.508].

Both pre-registered H1 tests therefore reject the null hypothesis of no
association at q < 0.05.

<!-- Project source: results/tables/goal6_h1.tsv -->

## Domain-specific breakdown

The association is present in all three structural domains, and its direction
never changes (Figure 2). It is strongest in the mobile LID domain and in the
CORE, and least precisely estimated in NMP.
![**Figure 2. Buried residues are more conserved than exposed residues within the CORE and LID domains, with the NMP domain under-powered.** Conservation (defined as in Figure 1) for every residue of each structural domain, stratified by the pre-registered RSA class (buried < 0.10, partially exposed 0.10–0.25, exposed > 0.25; RSA as in Figure 1). Points are jittered horizontally for visibility and the horizontal bar marks the class median; counts are given beneath each class. Brackets report Cliff's δ for the buried versus exposed comparison with its 95% bootstrap CI and Benjamini–Hochberg-adjusted q value (Mann–Whitney U test, family of 8 tests): CORE δ = 0.664 (0.503 to 0.809), NMP δ = 0.583 (0.222 to 0.889), LID δ = 0.615 (0.316 to 0.859). Positive δ indicates greater conservation among buried residues. The NMP comparison rests on four buried residues and does not reach the conventional q < 0.05 threshold (q = 0.0713); it is reported as inconclusive rather than null. Partially exposed residues are plotted as open symbols and are not part of the buried versus exposed test. Five reference residues (A186, E187, A188, G189, N190) were removed by the pre-registered gap rule (alignment column gap fraction > 0.5) and are not included. All estimates are associations; conservation alone is not evidence of function and no causal interpretation is implied.](figures/F2_domain_burial.png)

**Table 1. The conservation–accessibility association within each structural domain.** Spearman's ρ and Cliff's δ (buried versus exposed) with 95% bootstrap confidence intervals and Benjamini–Hochberg-adjusted q values.

| Domain | n | Spearman ρ [95% CI] | q | Cliff's δ [95% CI] | q |
| --- | --- | --- | --- | --- | --- |
| CORE | 141 | −0.569 [−0.675, −0.442] | < 0.0001 | 0.664 [0.503, 0.809] | < 0.0001 |
| LID | 38 | −0.627 [−0.782, −0.392] | < 0.0001 | 0.615 [0.316, 0.859] | 0.0088 |
| NMP | 30 | −0.335 [−0.681, 0.050] | 0.0713 | 0.583 [0.222, 0.889] | 0.0713 |

The NMP result requires care. Its correlation does not reach the conventional
threshold and its interval includes zero, but the point estimates in both tests
point the same way as the other two domains, and the burial comparison rests on
only four buried residues against eighteen exposed. What distinguishes NMP from
CORE and LID in these data is the precision of the estimate, not the direction of
the effect. The result is therefore **inconclusive rather than null**: these data do not
show that the relationship is absent in the NMP domain.

Highly conserved residues are distributed unevenly between the domains: 35 of 141
in CORE, 13 of 30 in NMP and 9 of 38 in LID.

<!-- Project source: results/tables/goal6_h1.tsv; results/07_hypothesis_tests.md -->

## Residues that depart from the trend

Nineteen residues are simultaneously highly conserved and exposed — the
combination the global correlation makes least expected (Figure 3; Table 2).
Twelve of the nineteen carry an independent functional annotation, nine fall in
the dynamics set, seventeen are in at least one of those categories, and only two
(Q28 and D61) are in neither.

![**Figure 3. Conservation and solvent accessibility mapped onto the structure of *Escherichia coli* adenylate kinase.** Cartoon representation of chain A of PDB 4AKE (open, apo conformation), in one orientation across all three panels. (a) Domain architecture, coloured as in Figures 1 and 2 (CORE, NMP, LID), provided as an orientation key. (b) Conservation and (c) relative solvent accessibility, both as defined in Figure 1, each binned into the categories used in the statistical analysis: conservation by quartile of the analysed residues, with the top bin the pre-registered highly conserved set (n = 57); RSA by the pre-registered classes (buried < 0.10, partial, exposed > 0.25). Discrete bins rather than a continuous ramp because the conservation values are strongly left-skewed, and residue lists rather than B-factor thresholds because the PDB B-factor field carries only two decimals. Black sticks mark the side chains of the 19 residues meeting the conserved-and-exposed criterion. The five residues removed by the pre-registered gap rule (A186, E187, A188, G189, N190) are grey in every panel. Underlying values are supplied as coordinate files with conservation and RSA written into the B-factor column (`F3_4AKE_chainA_conservation.pdb`, `F3_4AKE_chainA_rsa.pdb`); the structure is used only to display values computed elsewhere, and no structural metric beyond solvent accessibility was derived from the coordinates. All estimates are associations; conservation alone is not evidence of function and no causal interpretation is implied.](figures/F3_structures.png)

**Table 2. The nineteen residues that are simultaneously highly conserved and exposed in the open, apo reference state (4AKE).** Conservation is the negated site rate; RSA is given for both conformations. Annotation columns are the pre-registered functional and dynamics sets.

| Residue | Domain | Conservation | RSA (open) | RSA (closed) | Functional | Dynamics |
| --- | --- | --- | --- | --- | --- | --- |
| P9 | CORE | −0.1650 | 0.334 | 0.128 | yes | no |
| G10 | CORE | −0.1650 | 0.376 | 0.153 | yes | no |
| G12 | CORE | 0.0000 | 0.334 | 0.214 | yes | no |
| G14 | CORE | −0.1650 | 0.449 | 0.234 | yes | no |
| T15 | CORE | −0.1650 | 0.462 | 0.197 | yes | no |
| Q28 | CORE | −0.1650 | 0.326 | 0.152 | no | no |
| D33 | NMP | −0.1650 | 0.413 | 0.221 | no | yes |
| R36 | NMP | −0.1650 | 0.573 | 0.186 | yes | yes |
| M53 | NMP | −0.1650 | 0.393 | 0.145 | no | yes |
| G56 | NMP | 0.0000 | 0.679 | 0.036 | no | yes |
| L58 | NMP | −0.1650 | 0.818 | 0.242 | yes | yes |
| D61 | CORE | −0.1650 | 0.255 | 0.199 | no | no |
| R88 | CORE | 0.0000 | 0.339 | 0.295 | yes | no |
| R119 | CORE | 0.0000 | 0.304 | 0.175 | yes | no |
| S129 | LID | −0.1650 | 0.360 | 0.290 | no | yes |
| T149 | LID | −0.1650 | 0.415 | 0.367 | no | yes |
| R156 | LID | 0.0000 | 0.405 | 0.109 | yes | yes |
| D158 | LID | 0.0000 | 0.337 | 0.077 | yes | yes |
| R167 | CORE | 0.0000 | 0.313 | 0.108 | yes | no |

This set is strongly enriched for annotated function. Against all remaining
residues the odds ratio is **20.00 [6.85, 58.36]**, an eight-fold enrichment,
q = 0.0002. The sharpest contrast is with residues that are exposed but not
conserved, where the odds ratio reaches 52.00 [11.83, 228.53], a nearly twenty-fold
enrichment at the same q. Enrichment against buried residues is also strong
(OR 15.71 [4.47, 55.21], q = 0.0002). Broken down by annotation type, ten of the
nineteen are nucleotide-binding residues (OR 15.13 [5.23, 43.76], q = 0.0004) and
four are catalytic (OR 25.07 [4.24, 148.20], q = 0.0013).

The corresponding conservation comparison gives the same picture. Residues
carrying functional annotation are substantially more conserved than the
remainder (δ = 0.744 [0.586, 0.875], q = 0.0002), as are the nucleotide-binding
(δ = 0.698, q = 0.0002), catalytic (δ = 0.867, q = 0.0002) and
characterised-mutation (δ = 0.762, q = 0.0336) subsets. Supplementary Figure S2
shows every testable annotation family on one scale.

The dynamics set behaves differently: δ = 0.147 [−0.011, 0.304], q = 0.0904 for
conservation, and it is not enriched among conserved-exposed residues
(OR 2.00 [0.77, 5.18], q = 0.2062). This should not be read as a finding about
protein dynamics. Membership of that set is identical to membership of the LID
and NMP domains, so it is a contrast of domain location that overlaps the
per-domain analyses above rather than an independent test.

Individually, the most accessible members of the set are L58 (RSA 0.818), G56
(0.679) and R36 (0.573), all in NMP. Four arginines — R88, R119, R156 and R167 —
are assigned a site rate of zero, the maximum conservation score, yet remain
exposed in the open structure. These residues are the clearest candidates for
conservation that accessibility does not explain, and all four carry
nucleotide-binding or catalytic annotation.

One qualification applies to the enrichment specifically: some of the functional
motifs involved, such as the P-loop and the DGFPR loop, were historically
identified partly *because* their residues are conserved, so the enrichment test
is not fully independent of the conservation estimates it tests.

<!-- Project source: results/tables/goal6_h2_enrichment.tsv; results/tables/goal6_h2_comparison.tsv; results/tables/goal6_conserved_exposed.tsv -->

## Conformational-state comparison

Adenylate kinase closes over its substrates, so accessibility is not a fixed
property of a residue. Repeating the primary correlation with RSA taken from the
closed structure 1AKE gives a **stronger** association (ρ = −0.694 [−0.752,
−0.623]), and computing chain A's accessibility within the full asymmetric unit,
where the crystallographic partner covers part of the cleft, gives ρ = −0.594
[−0.671, −0.502]. The H1 result is therefore not an artefact of the open conformation; if
anything the open state understates it (Figure 4, closed-state and
asymmetric-unit rows).

The H2 enrichment behaves in the opposite way, and this is the most important
qualification in these results. Under closed-state accessibility only four residues
meet the conserved-and-exposed criterion (M1, R88, S129 and T149), and the
functional enrichment disappears entirely (OR 2.29, permutation p = 1.0). The
reason is visible in the per-residue data: of the twelve functionally annotated
conserved-exposed residues identified in the open state, eleven become partially
exposed or buried when the domains close, and only R88 remains exposed
(RSA 0.295).

The conserved-exposed residues are therefore substrate-cleft residues that are
accessible *because the enzyme is open and unliganded*. The H2 finding should be
stated in those terms and must not be generalised to surface residues
independently of conformation. The reference state was pre-registered, but it is
not neutral for this hypothesis.

Accessibility in the full asymmetric unit, where the crystallographic partner
chain partly covers the open cleft, gives an intermediate result. Only twelve
residues then meet the conserved-and-exposed criterion, and the functional
enrichment is reduced but remains clear (odds ratio 12.39 [3.60, 42.70],
unadjusted permutation p < 0.0001). The open-state enrichment therefore survives
partial occlusion of the cleft, but its magnitude depends on how much of the
cleft is exposed.

<!-- Project source: results/08_sensitivity_analyses.md; results/09_caveats_and_limitations.md §1 -->

## Robustness

Nineteen pre-registered sensitivity analyses re-estimate the primary correlation
under alternative choices of conservation metric, substitution model, alignment,
redundancy filter, structural state, MaxASA scale, class boundaries,
high-conservation definition and gap threshold (Figure 4). Estimates range from
−0.434, using the Shannon-entropy baseline instead of phylogeny-aware rates, to
−0.694 for the closed state. **No interval includes zero.** Sixteen of the
nineteen use the full 209 residues; the three that alter the residue set report
n = 195, 185 and 182.

![**Figure 4. The conservation–accessibility association is reproduced under every pre-registered alternative analysis.** Spearman's ρ between conservation and RSA (as defined in Figure 1) re-estimated under each of the 19 sensitivity analyses specified in the analysis plan, spanning the conservation metric, the substitution model, the multiple sequence alignment, the redundancy filter, the structural state and MaxASA reference used for RSA, the RSA class boundaries, the definition of high conservation, the gap-exclusion threshold, and exclusion of the functionally annotated residues. Points are the point estimates and horizontal lines the 95% bootstrap CIs (10,000 resamples); the shaded band is the 95% CI of the primary analysis (ρ = −0.515, −0.613 to −0.404). Estimates range from −0.434 to −0.694 and no interval includes zero. Analyses that alter the residue set report their own n (182, 185, 195, 209); all others use the primary n = 209. These are unadjusted robustness checks and are deliberately not part of either multiplicity-corrected test family. All estimates are associations; conservation alone is not evidence of function and no causal interpretation is implied.](figures/F4_sensitivity.png)

One of these deserves separate mention. Removing the 27 functionally annotated
residues entirely and re-running H1 on the remaining 182 gives ρ = −0.618 [−0.704,
−0.513] — a correlation at least as strong as the primary estimate. The
accessibility–conservation relationship is thus not an artefact of the active
site.

A second sensitivity analysis bears on the dynamics annotation. Restricted to
the 11 dynamics-associated residues with a recorded supporting evidence tier, the set is
more conserved than the remainder (δ = 0.616 [0.345, 0.833], unadjusted
permutation p = 0.0005) and is enriched among conserved-exposed residues
(OR 6.97 [1.83, 26.53], unadjusted permutation p = 0.0112). The unrestricted
dynamics set showed neither effect, because 57 of its 68 members are domain
assignments without residue-level evidence. This result is exploratory: it is one
of nineteen unadjusted robustness checks, not a test in either corrected family,
and it should be replicated with an independently curated dynamics annotation
before it is interpreted.

Finally, the pre-registered descriptive quantities for H3 indicate that
accessibility alone does not account for conservation. Conservation is far more
variable among exposed residues than buried ones (SD 0.8140 against 0.2501), and
within the functionally annotated residues the correlation with accessibility
essentially vanishes (ρ = −0.087 [−0.462, 0.314], n = 27) while remaining strong
among unannotated residues (ρ = −0.692 [−0.768, −0.592], n = 125). These are
descriptive by design and are not formal tests of H3.

<!-- Project source: results/tables/goal8_sensitivity_summary.tsv; results/07_hypothesis_tests.md -->
