# Discussion & Future Research Proposal

## Summary of findings

Across 355 bacterial Adk orthologues mapped onto the open, apo structure of
*Escherichia coli* K-12 Adk, the 209 analysable reference residues show an inverse
association between evolutionary conservation and relative solvent accessibility:
more conserved residues tend to be less exposed (Spearman ρ = −0.515, 95% CI
[−0.613, −0.404]). The association is present in every structural domain without
changing direction, survives all nineteen pre-registered sensitivity analyses, and
is undiminished by removing the functionally annotated residues altogether. The
full estimates, their intervals and their adjusted p-values are in the Results;
only the values needed to interpret them are repeated here.

Four of those results shape everything that follows, and the rest of this chapter
is concerned with them.

The NMP domain is the one place where the estimate is imprecise rather than
contrary (ρ = −0.335, 95% CI [−0.681, 0.050], q = 0.0713, resting on four buried
residues against eighteen exposed). It is **inconclusive, not null**.

Nineteen residues are simultaneously highly conserved and exposed — the
combination the overall association makes least expected — and they are strongly
enriched for annotated function (odds ratio 20.00 [6.85, 58.36], q = 0.0002).

That enrichment is a property of the open state, not of protein surfaces. Under
closed-state accessibility only four residues still meet the conserved-and-exposed
criterion and the enrichment disappears (odds ratio 2.29, permutation p = 1.0),
because eleven of the twelve annotated residues are covered when the LID and NMP
domains close over the substrate cleft.

Accessibility does not account for conservation on its own. Within the
functionally annotated residues the correlation with accessibility essentially
vanishes (ρ = −0.087, n = 27) while remaining strong among the unannotated ones
(ρ = −0.692, n = 125).

Every estimate above is an association. Conservation alone is not evidence of
function, and no causal claim is made or implied.

## Interpretation

The central association — that more evolutionarily conserved residues tend to be less solvent-accessible — is consistent with a long line of work showing that structural and functional constraint shapes site-specific evolutionary rates [@Franzosa2009Structural; @Yeh2013Site-Specific]. Its strength and consistency across domains, sensitivity analyses and conformational states suggest a genuine feature of Adk sequence–structure evolution rather than an artefact of a single alignment, tree or structure.

However, three nuances qualify a simple "burial equals conservation" reading.

First, **conformation matters**. The same residue can be buried in the closed state and exposed in the open state, and the strength of the correlation differs accordingly. This means any interpretation of conservation in terms of accessibility must specify the structural reference state. For Adk, the open apo state reveals substrate-cleft residues that are hidden upon closure; these include several highly conserved, functionally annotated residues (e.g., R88, R119, R156, R167) whose conservation cannot be explained by burial in the open structure alone.

Second, **functional annotation captures constraint that accessibility does not**. Among functionally annotated residues, the correlation with accessibility essentially vanishes, while it remains strong among unannotated residues. This indicates that conservation reflects both structural packing (captured partly by RSA) and functional importance (captured partly by annotation), and that the two are not redundant. Residues that are both conserved and exposed are the clearest cases where accessibility fails to explain conservation: they cluster in the nucleotide-binding cleft and include four fully conserved (rate zero) arginines.

Third, **the reference state is not neutral**. H2 (functional enrichment among conserved-exposed residues) is significant in the open state but disappears in the closed state. This does not invalidate H2; it reframes it as a claim about the open, unliganded enzyme's substrate cleft rather than about protein surfaces generally.

## Limitations

Several limitations qualify these conclusions and bound the claims that can
be drawn from them.

### Dependence of the functional-site result on the reference conformation

The clearest caveat concerns the second hypothesis. When relative solvent accessibility was taken from the open, ligand-free structure (PDB 4AKE), the pre-registered reference state, functionally annotated residues were strongly over-represented among highly conserved, solvent-exposed residues. Twelve of the 19 conserved-exposed residues were functionally annotated (odds ratio 20.00, 95% CI 6.85–58.36; BH q = 0.0002).

When accessibility was instead taken from the closed, Ap5A-bound structure (PDB 1AKE, ligand removed), only four residues met the conserved-exposed definition, and the enrichment disappeared (odds ratio 2.29; permutation p = 1.0).

The reason is structural. Of the 12 functional residues classed as conserved and exposed in the open state, 11 were partially exposed or buried in the closed state:
- the P-loop residues P9, G10, G12, G14 and T15;
- the arginines R36, R119, R156 and R167;
- L58;
- D158.

Only R88 remained exposed. These are substrate-cleft residues that the LID and NMP domains cover on closure, which is consistent with the closure-coupled catalytic mechanism described for Adk [@Ojeda-May2021Dynamic; @Schrank2013Conformational].

The H2 finding is therefore best stated narrowly. Conserved residues that are exposed in the open, apo conformation are enriched for annotated nucleotide-binding and catalytic sites, which mainly line the substrate cleft. They are not conserved surface residues in a conformation-independent sense. This illustrates the general point that a single static RSA value approximates a quantity that varies with conformational state [@Tien2013Maximum; @Rost1994Conservation].

The first hypothesis was not weakened in the same way: the negative association between conservation and accessibility was stronger with closed-state RSA (Spearman ρ = −0.694, against −0.515 with the open state). With the full asymmetric unit, where the crystallographic partner chain covers the open cleft, the functional enrichment was reduced but still present (12 conserved-exposed residues; odds ratio 12.39, 95% CI 3.60–42.70, unadjusted permutation p < 0.0001).

### Resolution of the conservation score

Phylogeny-aware conservation was the negated empirical-Bayes posterior mean site rate under the BIC-selected Q.YEAST+I+G4 model. With four discrete gamma categories plus an invariant class, these posterior means are coarse. The 209 analysed residues took only 64 distinct values, so most residues share their value with at least one other.

The rank-based tests handle ties correctly, but the ties reduce resolution among the most conserved positions and make the "highly conserved" set sensitive to its threshold. A single score value, shared by 43 residues, fell exactly at the top-quartile cut-off, so the set contained 57 rather than the nominal 52 residues.

The functional enrichment did not depend on this choice: it remained under the stricter invariant-only definition (odds ratio 51.7) and the broader top-tertile definition (odds ratio 15.4). Classification of individual residues near the threshold should still not be over-interpreted. More generally, site rates estimated this way are conditional on the substitution and rate-heterogeneity model. Agreement between models was high (Spearman ρ ≥ 0.98 between the primary scores and the LG and BLOSUM62 variants), but the scores remain model-based estimates rather than model-independent measurements [@Ashkenazy2016]. A finer rate model was not pre-registered. If one is fitted, it should be reported as a post-hoc check.

### Non-independence of residues

All tests treated residues as independent observations, and they are not. Residues that are close in sequence or structure share structural environment, local alignment quality and phylogenetic history, so their conservation and accessibility values are correlated [@Franzosa2009Structural; @Yeh2014Local]. The effective sample size is therefore smaller than the 209 residues analysed. The reported p-values, false-discovery-rate adjustments and residue-level bootstrap intervals should be read as approximate, and are probably optimistic. No sequence- or structure-block resampling was pre-registered, and the size of the effect was not estimated.

The main conclusion for the first hypothesis does not rest on significance alone:
- the effect is large (ρ = −0.515, 95% CI −0.613 to −0.404; Cliff's δ = 0.610);
- it is stable to removing any single residue (leave-one-out ρ from −0.535 to −0.508);
- it was consistent across all 19 sensitivity analyses.

Smaller effects deserve more caution: the NMP-domain tests (n = 30; q = 0.071), the characterised-mutation family (n = 3), and the enrichment of evidence-supported dynamics residues, which appeared only as a sensitivity analysis (odds ratio 6.97, unadjusted p = 0.0112).

### Further limitations

- **The dynamics set is domain membership.** It is all residues of the NMP and LID domains rather than residue-level evidence; 57 of its 68 residues have no supporting evidence tier, so it is a weak test of dynamic constraint.
- **Interaction surfaces and hinges could not be evaluated:** there were no interface annotations, and the hinge calls are unverified.
- **The functional-site comparison is partly circular.** Some annotated motifs, notably the P-loop and the DGFPR loop, were originally identified because they are conserved [@Capra2007].
- **Sampling and structures.** The sequence sample is restricted to reviewed bacterial entries. Cluster representatives depend on input order and are not phylogenetically independent. The analysis is anchored on a single reference sequence and one structure per conformational state, so conclusions apply to bacterial Adk in *E. coli* K-12 numbering.
- **The study is observational.** It establishes associations between conservation, accessibility and existing annotation. It does not show that accessibility causes conservation, or that any conserved residue is functionally essential [@Capra2007; @MacGowan2024A].

### Scope of the structural and domain evidence

- **A single reference structure for the primary analysis.** RSA was computed on
  chain A of the open, apo structure 4AKE treated as an isolated monomer. The
  author-assigned biological assembly of 4AKE is a C2 homodimer, whereas 1AKE is
  monomeric; the monomeric choice was made for comparability between the two
  states, but it means oligomer interfaces were not assessed. Because the
  crystallographic partner chain covers part of the open cleft, this choice is
  consequential for H2 rather than incidental.
- **The NMP domain result is inconclusive, not null.** Its correlation does not
  reach the conventional threshold and its interval includes zero, but the point
  estimate is directionally consistent with CORE and LID. The comparison rests on
  four buried residues against eighteen exposed, so the limitation is precision,
  not the absence of an effect.

## Future research proposal

### Short term (within the current project)

1. **Independent methodological review.** Obtain an independent scientific review of the dataset criteria, the alignment and conservation estimation, the SASA/RSA calculation, the statistical analysis and the reproducibility record before any external reporting.
2. **Independent reconstruction of the dynamics annotation.** The evidence-restricted dynamics enrichment (odds ratio 6.97) is a single unadjusted sensitivity result and lies outside both corrected test families. Rebuild the dynamics set from an independent source, without reference to the current annotations, before the enrichment is interpreted.
3. **Closed-state enrichment analysis.** Formally test whether functional enrichment among conserved-exposed residues differs between open and closed states using a paired comparison of dependent proportions, rather than describing the two states separately.
4. **Sensitivity expansion.** Extend the nineteen pre-registered sensitivity analyses to include additional MaxASA scales (e.g., Chothia, Tien empirical) and a finer grid of gap thresholds, to confirm that the relationship does not depend on the Tien et al. (2013) normalisation or on the exact position of the 50% occupancy rule.

### Medium term

1. **Multiple open/closed structure pairs.** Replicate the primary analysis with additional experimentally determined Adk structures (other species, other ligand states, cryo-EM or NMR ensembles where available) to determine whether the open-state understatement and the conformational flip generalise beyond *E. coli* K-12 4AKE/1AKE.
2. **Conformational ensembles.** Replace single-structure RSA with ensemble-averaged accessibility from molecular dynamics or NMR ensembles, so that accessibility reflects conformational sampling rather than one crystal snapshot. This is particularly relevant for the LID domain, where the association was strongest and where flexibility is functionally important.
3. **Phylogenetically informed statistics.** Given residue non-independence, implement block-bootstrap or phylogenetic permutation procedures that respect sequence and spatial clustering, to obtain calibrated confidence intervals and p-values.
4. **Broader taxonomic sampling.** Extend beyond the reviewed bacterial set to include archaeal and eukaryotic Adk orthologues (or exclude them deliberately and justify the restriction) to test whether the conservation–accessibility relationship holds across domains of life.

### Long term

1. **Experimental validation.** Test predictions from the conserved-exposed set (e.g., R88, R119, R156, R167; Q28; D61) with site-directed mutagenesis and activity assays to assess whether conservation in exposed, functionally annotated residues correlates with mutational sensitivity, moving from association toward causal evidence.
2. **Other enzyme families.** Apply the same pipeline (curation → alignment → phylogeny-aware conservation → conformation-specific RSA → association testing) to other conformational-change enzymes to determine whether the Adk pattern (stronger correlation in the closed state; conserved-exposed substrate-cleft residues) is general or specific to nucleotide-dependent kinases with large domain motions.
3. **Integrative constraint models.** Combine conservation, accessibility, dynamics, packing density, and functional annotation in a multivariable model to partition the variance in site evolutionary rates and quantify how much of conservation is explained by accessibility alone versus functional constraint. The descriptive H3 results (accessibility does not account for conservation among annotated residues) motivate this directly.

## Conclusion

In 355 bacterial Adk sequences mapped onto the open *E. coli* K-12 structure, evolutionary conservation and solvent accessibility are inversely associated: more conserved residues tend to be less exposed, across the whole protein and within CORE, LID, and (less precisely) NMP domains. The relationship is robust to sensitivity analysis and is not an artefact of the active site. However, it is conformation-dependent: the association is stronger in the closed state, and residues that are conserved-and-exposed in the open state are largely substrate-cleft residues that become buried upon closure. Functional annotation is associated with conservation beyond what accessibility captures, particularly among exposed residues. The principal caveats are residue non-independence, score ties, dependence on a single monomeric reference structure, and partial circularity in the functional-enrichment test. These should be addressed through independent review, sensitivity extensions, and the future research directions above before the results are generalised beyond this dataset.
