# Glossary

Terms and abbreviations used across this project, for a reader meeting it for the first time.

## The biology

**Adenylate kinase (Adk, EC 2.7.4.3)** — A small enzyme that balances the cell's adenine-nucleotide pools by catalysing the reversible reaction ATP + AMP ⇌ 2 ADP. Present in essentially all organisms; in *E. coli* it is 214 amino acids long and essential.

**P69441** — The UniProt accession for *E. coli* K-12 adenylate kinase. This is the project's reference sequence, and residues are numbered 1–214 against it throughout.

**4AKE / 1AKE** — Protein Data Bank entries for *E. coli* Adk. **4AKE** is the open, substrate-free ("apo") structure at 2.20 Å and is the primary structure used here. **1AKE** is the closed structure at 2.00 Å, bound to the inhibitor AP5A, used for context about what changes when the enzyme closes.

**CORE / LID / NMP** — The three domains of Adk. **CORE** is the stable scaffold. **LID** (also "ATP-lid") closes over ATP. **NMP** (also "AMPbd") binds the acceptor nucleotide. LID and NMP are the two *mobile* domains: they swing closed over the substrates during catalysis and reopen afterwards.

**Open and closed states** — Adk cycles between an open conformation that can accept substrates and a closed one where the chemistry happens. Reopening is thought to be the slowest step of the cycle.

**P-loop, DGFPR loop** — Conserved sequence motifs in the nucleotide-binding site, named for their residue sequences. The P-loop (phosphate-binding loop) wraps the ATP phosphates; the DGFPR loop (Asp-Gly-Phe-Pro-Arg, residues 84–88) contributes Asp84, which helps coordinate the catalytic magnesium ion.

**Ortholog** — The same gene in a different species, descended from a common ancestor. The 355 sequences analysed here are adenylate kinase orthologs from 353 distinct bacterial taxa (NCBI taxonomy IDs) and 253 genera.

## The measurements

**Conservation** — How resistant a position is to change over evolution. A position that is the same amino acid in every species examined is highly conserved; one that varies freely is not. Here conservation is defined as **`−rate`**, where *rate* is a per-site evolutionary rate estimated by IQ-TREE. Higher = more conserved. Invariant sites have rate 0, so they score 0, the maximum.

**Site rate / empirical Bayes rate** — A per-position estimate of how fast that position evolves, inferred from the alignment *and the phylogenetic tree* together. Accounting for the tree matters: if 300 of your 355 sequences are closely related, a naive count would mistake their shared ancestry for evolutionary constraint.

**Shannon entropy** — A simpler conservation measure that only counts how varied the amino acids are in an alignment column, ignoring the tree. Kept here as a baseline for comparison, not as the primary metric.

**RSA (relative solvent accessibility)** — How exposed a residue is to the surrounding water, expressed as a fraction from 0 (completely buried inside the protein) to 1 (fully exposed on the surface). Computed as the residue's accessible surface area divided by the maximum it could have.

**Buried / partial / exposed** — The RSA classes used here: **buried** below 0.10, **partial** between 0.10 and 0.25, **exposed** above 0.25. The main buried-versus-exposed comparison leaves out the partial residues deliberately, to compare clear cases.

**MaxASA / Tien scale** — The denominator in the RSA calculation: the largest surface area a given amino acid could possibly expose. The Tien et al. (2013) scale is used because earlier scales were too small, which could push RSA values above 1.

**Highly conserved** — Defined here as the **top quartile** of conservation scores among analysed residues. An arbitrary but pre-specified cut.

**Conserved-exposed** — A residue that is both in the top conservation quartile *and* classed exposed. These are the interesting exceptions: conserved despite not being buried, so something other than structural burial is likely holding them in place. There are 19 of them.

## The methods

**MSA (multiple sequence alignment)** — Lining up related sequences so that corresponding positions sit in the same column. Every conservation score is computed down a column of this alignment.

**MAFFT / L-INS-i / FFT-NS-i** — MAFFT is the alignment program. **L-INS-i** is its slower, more accurate strategy, used for every alignment here; **FFT-NS-i** is the faster one, kept as a sensitivity check. Fixing the strategy matters so that comparisons differ in only one respect at a time.

**MUSCLE** — A different alignment program, used to check that conclusions do not depend on MAFFT specifically.

**CD-HIT** — A clustering program that removes near-duplicate sequences. At 90% identity it groups sequences that are at least 90% identical and keeps one representative of each, so that heavily sequenced organisms do not dominate the result.

**Redundancy reduction** — The general problem CD-HIT solves. Without it, a position could look conserved simply because 200 of your sequences came from closely related strains.

**IQ-TREE / ModelFinder** — IQ-TREE builds the phylogenetic tree and estimates site rates. **ModelFinder** is its component that picks which model of amino-acid substitution fits best, scored by BIC. Here it chose **Q.YEAST+I+G4**.

**Substitution model** — A statistical description of how amino acids replace one another over time. Site-rate estimates depend on which model is used, which is why alternatives are run as sensitivity analyses.

**FreeSASA / DSSP** — Programs that compute solvent-accessible surface area from a structure. FreeSASA produces the values used; DSSP was run independently as a cross-check and agreed closely (ρ ≈ 0.995).

**Gap rule / gap occupancy** — Alignment columns where many sequences have no residue at all are unreliable. Here, a reference residue is dropped from the primary tests if more than **50%** of sequences are gapped at its column. That excludes 5 residues, leaving 209 of 214.

## The statistics

**H1, H2, H3** — The three hypotheses. **H1**: buried residues are more conserved than exposed ones. **H2**: some highly conserved exposed residues fall in functionally annotated or mobile-domain regions. **H3**: accessibility alone does not account for the functional context of conserved residues (interpretive, not a formal test).

**H0** — The null hypothesis: the statement that there is no effect, which a test tries to rule out.

**Spearman's ρ (rho)** — A correlation coefficient based on ranks rather than raw values, so it detects any consistent increase or decrease without assuming a straight line. Runs from −1 to +1. Here a *negative* ρ means more conserved residues tend to be less exposed.

**Mann–Whitney U** — A test for whether two groups differ, based on ranks, with no assumption that the data are normally distributed.

**Cliff's δ (delta)** — An effect size for that comparison: the probability that a randomly chosen member of one group outranks a randomly chosen member of the other, rescaled to run from −1 to +1. Unlike a p-value it says *how big* the difference is, not just whether it is detectable.

**Confidence interval (CI)** — A range of values consistent with the data. A 95% CI that excludes zero indicates an effect in a consistent direction.

**Bootstrap** — Estimating uncertainty by resampling the observed data many times (10,000 here) and watching how much the answer moves.

**Permutation test** — Testing significance by repeatedly shuffling the group labels and seeing how often chance alone produces an effect as large as the observed one.

**BH-FDR (Benjamini–Hochberg false discovery rate)** — A correction applied when several tests are run together. Run twenty tests at the usual 5% threshold and one will likely look significant by chance; this adjusts for that. The adjusted value is reported as **q**.

**Sensitivity analysis** — Repeating the whole analysis with one choice changed — a different alignment, model, threshold or dataset — to see whether the conclusion survives. Twenty are reported in `results/08_sensitivity_analyses.md`.

**Pre-registration** — Writing down and committing every analysis choice *before* running the analysis, so that thresholds cannot be adjusted after seeing what gives a significant answer.

## Project-specific terms

**Analysis set** — The 355 sequences actually aligned: 354 CD-HIT representatives plus the *E. coli* reference, added back because it was not itself selected as a representative.

**Reference-forced** — Deliberately adding P69441 back into the sequence set after clustering, so that every conservation score can be mapped to a residue in the reference structure.

**Functional set (27 residues)** — Reference positions flagged in any of the functional annotation columns: nucleotide binding, catalytic, P-loop, DGFPR loop, Lys13, the conserved arginine cluster, aspartate-orienting, or characterised mutation.

**Dynamics set (68 residues)** — Positions flagged `conformational_transition`. Note that this set is **identical to membership of the LID and NMP domains**, so results based on it describe domain location rather than independently annotated dynamics.

**Evidence tier** — How well supported an annotation is: `annotation` (from UniProt), `experimental`, `literature`, `inferred`, or `none`. Recorded per residue.

**D-numbers (D2, D3, D5 …)** — Numbered project decisions, each with a written record in `reports/reviews/`. **D9** is the independent review gate that the results are currently awaiting.

**RUN-NNN** — A single recorded computational step. Each has a JSON log in `logs/` listing the command, tool versions, parameters, seed, input and output checksums, and timestamps.
