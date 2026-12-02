# Discussion

> **SUPERSEDED (2026-12-02) — merged, do not cite.** This file was the second of
> two competing Discussion drafts in `manuscript/`. Its *Caveats and limitations*
> sections were folded verbatim into §3 Limitations of
> `manuscript/Discussion & Future Research Proposal.md`, which is now the sole
> Discussion chapter. Only the visible `[Project source: ...]` provenance tags
> were removed in the move; no sentence was reworded.
>
> It is kept because it is the drafting record, not because any of it is still
> live. Nothing here should be quoted or carried into the thesis.

> **Theoretical framework.** This project establishes associations between evolutionary conservation and relative solvent accessibility in bacterial adenylate kinase, anchored on *E. coli* K-12 (UniProt P69441). Results are expressed as effect sizes with confidence intervals; inference is subject to the pre-registered analysis plan and independent review (Gate F). Notation follows the Introduction: literature claims carry BibTeX-style keys, and project facts are marked **[Project source: ...]**. *Draft status (2026-11-30): only* Caveats and limitations *has been written; all results are pending the D9 independent review (Gate F) and must not be reported externally before it.*

## Caveats and limitations

### Dependence of the functional-site result on the reference conformation

The clearest caveat concerns the second hypothesis. When relative solvent accessibility was taken from the open, ligand-free structure (PDB 4AKE), the pre-specified reference state, functionally annotated residues were strongly over-represented among highly conserved, solvent-exposed residues. Twelve of the 19 conserved-exposed residues were functionally annotated (odds ratio 20.0, 95% CI 6.85–58.36; BH q = 0.0002). **[Project source: results/07_hypothesis_tests.md]**

When accessibility was instead taken from the closed, Ap5A-bound structure (PDB 1AKE, ligand removed), only four residues met the conserved-exposed definition, and the enrichment disappeared (odds ratio 2.29; permutation p = 1.0). **[Project source: results/08_sensitivity_analyses.md]**

The reason is structural. Of the 12 functional residues classed as conserved and exposed in the open state, 11 were partially exposed or buried in the closed state:
- the P-loop residues P9, G10, G12, G14 and T15;
- the arginines R36, R119, R156 and R167;
- L58;
- D158.

Only R88 remained exposed. **[Project source: results/09_caveats_and_limitations.md]** These are substrate-cleft residues that the LID and NMP domains cover on closure, which is consistent with the closure-coupled catalytic mechanism described for Adk [@Ojeda-May2021Dynamic; @Schrank2013Conformational].

The H2 finding is therefore best stated narrowly. Conserved residues that are exposed in the open, apo conformation are enriched for annotated nucleotide-binding and catalytic sites, which mainly line the substrate cleft. They are not conserved surface residues in a conformation-independent sense. This illustrates the general point that a single static RSA value approximates a quantity that varies with conformational state [@Tien2013Maximum; @Rost1994Conservation].

The first hypothesis was not weakened in the same way: the negative association between conservation and accessibility was stronger with closed-state RSA (Spearman ρ = −0.694, against −0.515 with the open state). With the full asymmetric unit, where the crystallographic partner chain covers the open cleft, the functional enrichment was reduced but still present (12 conserved-exposed residues; odds ratio 12.4). **[Project source: results/08_sensitivity_analyses.md]**

### Resolution of the conservation score

Phylogeny-aware conservation was the negated empirical-Bayes posterior mean site rate under the BIC-selected Q.YEAST+I+G4 model. With four discrete gamma categories plus an invariant class, these posterior means are coarse. The 209 analysed residues took only 64 distinct values, and 69% shared their value with at least one other residue. **[Project source: results/03_conservation.md; results/09_caveats_and_limitations.md]**

The rank-based tests handle ties correctly, but the ties reduce resolution among the most conserved positions and make the "highly conserved" set sensitive to its threshold. One tied value fell exactly at the top-quartile cut-off, so the set contained 57 rather than the nominal 52 residues. **[Project source: results/07_hypothesis_tests.md]**

The functional enrichment did not depend on this choice: it remained under the stricter invariant-only definition (odds ratio 51.7) and the broader top-tertile definition (odds ratio 15.4). **[Project source: results/08_sensitivity_analyses.md]** Classification of individual residues near the threshold should still not be over-interpreted. More generally, site rates estimated this way are conditional on the substitution and rate-heterogeneity model. Agreement between models was high (Spearman ρ ≥ 0.98 between the primary scores and the LG and BLOSUM62 variants), but the scores remain model-based estimates rather than model-independent measurements [@Ashkenazy2016]. **[Project source: results/03_conservation.md]** A finer rate model was not part of the pre-registration. If one is fitted, it should be reported as a post-hoc check.

### Non-independence of residues

All tests treated residues as independent observations, and they are not. Residues that are close in sequence or structure share structural environment, local alignment quality and phylogenetic history, so their conservation and accessibility values are correlated [@Franzosa2009Structural; @Yeh2014Local]. The effective sample size is therefore smaller than the 209 residues analysed. The reported p-values, false-discovery-rate adjustments and residue-level bootstrap intervals should be read as approximate, and are probably optimistic. No sequence- or structure-block resampling was pre-registered, and the size of the effect was not estimated.

The main conclusion for the first hypothesis does not rest on significance alone:
- the effect is large (ρ = −0.515, 95% CI −0.613 to −0.404; Cliff's δ = 0.61);
- it is stable to removing any single residue (leave-one-out ρ from −0.535 to −0.508);
- it was consistent across all 19 sensitivity analyses.

**[Project source: results/07_hypothesis_tests.md; results/08_sensitivity_analyses.md]**

Smaller effects deserve more caution: the NMP-domain tests (n = 30; q = 0.071), the characterised-mutation family (n = 3), and the enrichment of evidence-supported dynamics residues, which appeared only as a sensitivity analysis (odds ratio 6.97, unadjusted p = 0.011).

### Further limitations

- **The dynamics set is domain membership.** It is all residues of the NMP and LID domains rather than residue-level evidence; 57 of its 68 residues have no supporting evidence tier, so it is a weak test of dynamic constraint. **[Project source: results/05_annotation.md]**
- **Interaction surfaces and hinges could not be evaluated:** there were no interface annotations, and the hinge calls are unverified.
- **The functional-site comparison is partly circular.** Some annotated motifs, notably the P-loop and the DGFPR loop, were originally identified because they are conserved [@Capra2007].
- **Sampling and structures.** The sequence sample is restricted to reviewed bacterial entries. Cluster representatives depend on input order and are not phylogenetically independent. The analysis is anchored on a single reference sequence and one structure per conformational state, so conclusions apply to bacterial Adk in *E. coli* K-12 numbering. **[Project source: results/01_sequence_dataset.md]**
- **The study is observational.** It establishes associations between conservation, accessibility and existing annotation. It does not show that accessibility causes conservation, or that any conserved residue is functionally essential [@Capra2007; @MacGowan2024A].
