<!-- Front matter. Pages are numbered in lower-case Roman numerals; the raw LaTeX
     block at the end switches to Arabic numbering so the Abstract begins at 1.
     The Table of Contents, List of Figures and List of Tables are GENERATED from
     the chapter headings and the figure and table captions - do not type them by
     hand, or they will drift from the document. Build with:
       pandoc --toc --toc-depth=2 ... (run from the repository root)

     OUTSTANDING BEFORE SUBMISSION. Five title-page values are still
     placeholders and must be supplied by the author:
       1. degree and programme
       2. supervisor name and title
       3. second reader name and title (or delete that line)
       4. submission date
       5. copyright year
     The honours project course code was confirmed as BIOL 4908. -->

```{=latex}
\pagenumbering{roman}
\thispagestyle{empty}
```

\begin{center}

\vspace*{2cm}

**Conservation and solvent accessibility in bacterial adenylate kinase: a
pre-registered association study across 355 sequences**

\vspace{1.5cm}

by

**Alex Jeschor**

Student number 100830394

\vspace{1.5cm}

A thesis submitted to the Department of Biology\
in partial fulfilment of the requirements for the degree of\
Bachelor of Science with Honours in Biology

BIOL 4908

\vspace{1.5cm}

Department of Biology\
Carleton University\
Ottawa, Ontario, Canada

\vspace{1.5cm}

Supervisor: [[PLACEHOLDER: supervisor name and title]]

Second reader: [[PLACEHOLDER: second reader / co-supervisor, or delete this line if none]]

\vspace{1.5cm}

[[PLACEHOLDER: submission date, e.g. April 2027]]

\vspace{1cm}

© [[PLACEHOLDER: year]] Alex Jeschor

\end{center}

```{=latex}
\newpage
\tableofcontents
\newpage
\listoffigures
\listoftables
\newpage
```

## List of Abbreviations

| | |
| --- | --- |
| **Adk** | adenylate kinase (EC 2.7.4.3) |
| **ADP** | adenosine 5′-diphosphate |
| **AMP** | adenosine 5′-monophosphate |
| **AMPPNP** | adenosine 5′-(β,γ-imido)triphosphate |
| **Ap5A** | P¹,P⁵-bis(adenosine-5′)-pentaphosphate; PDB chemical component AP5 |
| **ASA** | accessible surface area |
| **ATP** | adenosine 5′-triphosphate |
| **AU** | asymmetric unit (of a crystal structure) |
| **BH-FDR** | Benjamini–Hochberg false discovery rate |
| **BIC** | Bayesian information criterion |
| **CD-HIT** | Cluster Database at High Identity with Tolerance (sequence-clustering program) |
| **CI** | confidence interval |
| **CORE** | the structurally conserved core domain of Adk (residues 1–29, 60–121, 160–185, 191–214) |
| **DSSP** | Define Secondary Structure of Proteins (program; used here only for the accessibility cross-check) |
| **mkdssp** | DSSP command-line program used for the accessibility cross-check |
| **DS** | dataset identifier (`DS-NNN` in `datasets.tsv`) |
| **EC** | Enzyme Commission number |
| **FASTA** | plain-text format for biological sequences |
| **FFT-NS-i** | MAFFT progressive alignment strategy with iterative refinement (sensitivity analysis) |
| **FreeSASA** | program used to compute SASA (primary) |
| **G4** | four discrete gamma rate categories (IQ-TREE rate heterogeneity; `+G4`) |
| **InterPro** | integrated database of protein families, domains and functional sites |
| **IQ-TREE** | maximum-likelihood phylogenetics program; source of the site rates |
| **L-INS-i** | MAFFT iterative-refinement alignment strategy using local pairwise alignment information (primary) |
| **LID** | the nucleotide-binding lid domain of Adk (residues 122–159) |
| **MAFFT** | Multiple Alignment using Fast Fourier Transform (alignment program) |
| **MaxASA** | maximum accessible surface area, used to normalise SASA |
| **MSA** | multiple sequence alignment |
| **MUSCLE** | Multiple Sequence Comparison by Log-Expectation (alignment program; sensitivity analysis) |
| **NMP** | the nucleoside monophosphate-binding domain of Adk (residues 30–59) |
| **NMR** | nuclear magnetic resonance |
| **OR** | odds ratio |
| **PF00406** | Pfam accession, adenylate kinase domain (ADK) |
| **PF05191** | Pfam accession, adenylate kinase lid (ADK_lid) |
| **PDB** | Protein Data Bank |
| **Pfam** | protein families database |
| **PROSITE** | database of protein domains, families and functional sites |
| **QC** | quality control |
| **Q.YEAST+I+G4** | ModelFinder BIC-selected substitution model (Q.YEAST + invariant class + `G4`) |
| **RUN** | run-record identifier (`RUN-NNN` in `runs.tsv`, `RUN-NNN.log`) |
| **STR** | structure identifier (`STR-001` 4AKE, `STR-002` 1AKE in `structures.tsv`) |
| **RCSB** | Research Collaboratory for Structural Bioinformatics (host of the PDB) |
| **RSA** | relative solvent accessibility (SASA ÷ MaxASA) |
| **SASA** | solvent-accessible surface area |
| **SD** | standard deviation |
| **TSV** | tab-separated values |
| **UniProt** | UniProt Knowledgebase (database); see `UniProtKB` |
| **UniProtKB** | UniProt Knowledgebase |

H1, H2 and H3 denote the three pre-registered hypotheses and H0₁–H0₃ their null
forms. Greek symbols follow statistical convention: ρ is Spearman's rank
correlation coefficient, δ Cliff's delta, κ Cohen's kappa, and q a
Benjamini–Hochberg-adjusted p-value.

```{=latex}
\newpage
\pagenumbering{arabic}
```

<!-- ===================== CHAPTER BREAK ===================== -->

# Abstract

**Background.** Adenylate kinase (Adk) is a conserved bacterial enzyme whose catalytic cycle involves large domain motions between open and closed conformations. Conservation is routinely read as evidence that a residue matters, but a residue may be conserved because it is buried and structurally constrained or because it is functionally engaged, and conservation alone cannot separate the two. Solvent accessibility offers a tractable axis on which to begin that separation, yet whether conservation covaries with accessibility — and whether the relationship depends on which conformation is measured — has not been tested systematically in a single bacterial Adk family.

**Methods.** Site-specific evolutionary rates were estimated from 355 curated, redundancy-reduced bacterial Adk sequences under a phylogeny-aware empirical-Bayes model, and conservation was defined as the negated rate, so that higher values mean more conserved. Relative solvent accessibility was computed on the open, apo *Escherichia coli* K-12 structure (PDB 4AKE, chain A), with the closed structure 1AKE as a pre-registered alternative. Of the 214 reference residues, 209 passed the pre-registered gap rule. Three hypotheses were pre-registered: that buried residues are more conserved than exposed ones (H1), that highly conserved exposed residues coincide with annotated functional or dynamics-associated positions (H2), and, descriptively, that accessibility alone does not account for conservation (H3). Effect sizes with bootstrap intervals are the primary quantities; residues are not independent observations, so p and q values are approximate. One caution applies throughout: the 68-residue "dynamics" set is coextensive with the NMP and LID domains, so the second limb of H2 is a contrast of domain membership and not a test of residue-level dynamic behaviour.

**Results.** Conservation falls as accessibility rises (Spearman ρ = −0.515, 95% bootstrap CI [−0.613, −0.404], q < 0.0001). The association holds in every domain without changing direction, is reproduced across nineteen pre-registered sensitivity analyses (ρ = −0.434 to −0.694, no interval including zero), and strengthens rather than weakens when the annotated active-site residues are removed. Nineteen residues are both highly conserved and exposed; 12 of the 19 carry a functional annotation against 15 of the remaining 190, an odds ratio of 20.00 [6.85, 58.36] and an enrichment factor of 8.00 (q = 0.0002). That enrichment is a property of the open state: under closed-state accessibility only four residues qualify and the enrichment is no longer demonstrable, because the mobile domains cover the substrate cleft on closure. Four post-hoc analyses — a better-fitting free-rate substitution model, a block bootstrap for residue non-independence, a paired test of the conformational contrast, and three further accessibility normalisations — leave every conclusion intact.

**Conclusion.** Evolutionary conservation and solvent accessibility are inversely associated in bacterial Adk, consistently across domains and analytical choices, but the relationship is conformation-dependent: the open apo state understates it, and the conserved exposed residues are the lining of an unliganded substrate cleft rather than conserved protein surface in general. Functional annotation tracks conservation beyond what accessibility captures. All estimates are associations; no causal claim is made or implied.

<!-- ===================== CHAPTER BREAK ===================== -->

# Introduction & Literature Review

**Definitions used in this chapter.** *Functionally annotated* denotes a P69441 position assigned to at least one of the nucleotide-binding, catalytic, P-loop, DGFPR-loop, Lys13, conserved-arginine-cluster, D-orienting or characterised-mutation sets (27 residues). *Dynamics-associated* denotes a position assigned to the conformational-transition set (68 residues: nine high-confidence annotations, two medium-confidence inferences and 57 low-confidence entries with no evidence tier). That set coincides exactly with membership of the NMP and LID domains, so it is treated throughout as a domain-membership label rather than as residue-level evidence of dynamic behaviour. The two sets overlap at 11 positions. No position has a positive interaction-surface annotation, and hinge assignments are unverified hints; neither is treated as a positive class. *Highly conserved* denotes the top quartile of the conservation score, as defined in the Methods. RSA classes are buried `<0.10`, partial `≥0.10 and ≤0.25`, and exposed `>0.25`.

Evolutionary conservation is widely used as evidence that an amino-acid position matters: conserved sites are often enriched for functionally important residues [@Capra2007]. Yet conservation is an ambiguous signal, because the same pattern can arise from different causes. A buried residue may be conserved because replacing it would disrupt hydrophobic packing and destabilise the fold [@Franzosa2009Structural; @Gong2009Structural], whereas an exposed residue may be conserved because it coordinates a substrate, contributes to an interface, or tunes a conformational equilibrium [@Capra2007; @Franzosa2009Structural; @Hilser2025Statistical]. These causes are not mutually exclusive, and conservation alone cannot distinguish them [@Capra2007; @MacGowan2024A]. Distinguishing them is a prerequisite for using conservation as a reliable indicator of residue importance.

Solvent accessibility provides a tractable structural axis on which to begin this separation. Across diverse protein families, buried residues evolve more slowly than exposed residues, and the relationship appears to be approximately continuous rather than a binary buried/exposed dichotomy [@Franzosa2009Structural; @Scherrer2012Modeling; @Gong2009Structural]. At the same time, catalytic and ligand-contact positions can be strongly conserved even when they are exposed [@Capra2007; @Ojeda-May2021Dynamic]. The central problem addressed here is therefore not simply whether conserved residues are important, but whether and how their structural environment explains why they are conserved.

Bacterial adenylate kinase (Adk) provides a focused system for examining this problem. It is a small, monomeric phosphotransferase whose homologues have been structurally and kinetically characterised [@Krishnamurthy2004Associative; @Buchko2010Structural; @Muir2025Evolutionary-scale]. Specific nucleotide-binding and catalytic positions in the *E. coli* enzyme have been characterised experimentally or by simulation [@Ojeda-May2021Dynamic; @Rose1991Structural; @Krishnamurthy2004Associative]. Glycine-mediated dynamic positions have been characterised in *M. tuberculosis* Adk [@Lee2026NMR-driven]. Large-scale measurements of hundreds of Adk orthologues and mutants show catalytic heterogeneity organised by domain architecture [@Muir2025Evolutionary-scale]. The annotation used here, rather than that study, defines which nucleotide-binding or catalytic positions are treated as annotated. The reference used here is *E. coli* K-12 Adk (UniProt P69441; PDB 4AKE chain A, open apo structure at 2.20 Å). The investigation restricts itself to one measurable relationship — evolutionary conservation versus relative solvent accessibility (RSA) — in a single bacterial family, with catalytic residues and characterised mutations treated as a secondary validation layer rather than additional primary variables. Known conformational changes are considered when interpreting conserved positions, particularly those associated with mobile domains and functional transitions [@Schrank2013Conformational; @Lee2026NMR-driven; @Mattsson2025Exploring]. This distinction is important: the study can establish whether evolutionary conservation is associated with residue-level solvent accessibility and whether conserved positions correspond to regions implicated in conformational changes in Adk. However, it cannot, by itself, establish that solvent accessibility causes evolutionary conservation or that highly conserved residues are necessarily functionally important. This chapter develops the biological background, reviews the literature critically, and states the questions, objectives and hypotheses guiding the study.

## Protein evolution and structural constraints

Natural selection removes substitutions that compromise fitness [@Koonin2010Constraints]. Because function depends on a correctly folded, stable structure, residues that stabilise the fold experience purifying selection — as do residues that participate directly in function [@Franzosa2009Structural; @Koonin2010Constraints; @Moon2014Integrated]. Structural and functional constraints therefore overlap, and assigning conservation to one requires information beyond the score itself.

Buried residues generally evolve more slowly because the protein interior is densely packed and intolerant of perturbation; substitution can create cavities, alter packing geometry or disrupt noncovalent networks [@Franzosa2009Structural; @Gong2009Structural]. The pattern recurs in comparative analyses [@Franzosa2009Structural; @Gong2009Structural], in structure-aware codon models fitted to hundreds of yeast genes [@Scherrer2012Modeling], and in work that exploits the difference in conservation between buried and exposed hydrophobic residues to predict their burial state across 218 monomeric proteins [@Gowder2014Prediction]. The relationship is graded: a model in which the nonsynonymous-to-synonymous rate ratio varies linearly with RSA fits better than binned alternatives [@Scherrer2012Modeling], and population-genomic work in *Drosophila* and *Arabidopsis* identifies solvent exposure as a major determinant of adaptive evolution, with exposed residues undergoing adaptive nonsynonymous substitutions about ten times more often than buried residues [@Moutinho2019The].

Structural constraint is not synonymous with burial. Local packing density has been reported to correlate more strongly with evolutionary rate than solvent exposure, with RSA making only a minor independent contribution [@Yeh2013Site-Specific]; a survey of 216 enzymes estimated the best packing measure's independent contribution at roughly four times that of the best accessibility measure [@Yeh2014Local]. Other work retains solvent exposure as the dominant predictor and packing density as a weak secondary constraint [@Franzosa2009Structural], and ranks accessibility above hydrogen bonding and secondary structure, with buried hydrogen-bond-satisfied polar residues more conserved than buried hydrophobic ones [@Gong2009Structural]. Compensatory coevolution adds a further layer: coevolving pairs are typically slow-evolving and core-located, though charge-compensating sites evolve faster [@Chaurasia2022The]. RSA is therefore a useful but incomplete proxy for structural constraint.

Mutagenic evidence illustrates why core positions are constrained. In Adk, thermal stabilisation has been achieved by reducing local structural entropy and optimising global noncovalent interactions such as hydrophobic contacts and ion pairs [@Moon2014Integrated]; comparative work links improved CORE packing to higher stability [@Moon2019Structural], whereas even small additions of atoms to nonpolar cores destabilise the protein [@Spuergin1995Stability]. Helix capping is difficult because small stabilising effects can be offset by disruptive structural changes [@Spuergin1995Stability]. Conservation at buried sites is therefore consistent with requirements of folding and packing stability [@Franzosa2009Structural; @Gong2009Structural].

Solvent-exposed residues are not merely unconstrained: they can be under strong selection because they mediate ligand binding, catalysis, protein–protein interactions and conformational dynamics [@Capra2007; @Hilser2025Statistical]. Exposure has been modelled as a burial-scaled structural constraint plus a fixed functional constraint whenever a residue participates in an interface [@Franzosa2009Structural], and missense-depleted positions are enriched among buried and binding residues, with population constraint complementing evolutionary conservation [@MacGowan2024A]. More fundamentally, proteins are selected as ensembles, so equilibria between functional states can themselves be conserved [@Hilser2025Statistical]. High conservation at an exposed position therefore suggests possible functional or dynamic importance, although conservation alone cannot establish the specific role of that residue.

Several limitations qualify RSA-based interpretation. RSA varies across homologous structures and with thermal fluctuations, so a single static value is an approximation; published maximum accessible-surface-area scales have been too small by up to 20%, and rescaling can shift an individual RSA by over 10% [@Tien2013Maximum]. Correlations of relative accessibility between structurally aligned homologues are about 0.77, whereas homology-model-based prediction is about 0.68 and a neural-network predictor reaches a correlation near 0.54 with roughly 58% three-state accuracy; RSA is less conserved than secondary structure [@Rost1994Conservation]. Structure-aware models assume RSA is constant through evolution, which is violated as sites diverge [@Scherrer2012Modeling], while RSA-scaled models assume fully exposed residues are neutral and neglect epistasis, limiting accuracy for activity and fitness relative to stability [@Tsishyn2025Residue]. RSA is thus an explanatory variable, not a direct measure of structural importance.

## Bacterial adenylate kinase biology

Adenylate kinase (EC 2.7.4.3) maintains cellular adenine-nucleotide homeostasis by catalysing the reversible phosphoryl transfer **ATP + AMP ⇌ 2 ADP** [@Krishnamurthy2004Associative]. The *adk* gene is essential and Adk activity is coupled to *E. coli* fitness under the tested conditions [@Adkar2017Optimization; @Adkar2019Substrate]; the enzyme is widely distributed across prokaryotes and eukaryotes [@Buchko2010Structural; @Muir2025Evolutionary-scale]. The reference used in this study is the *Escherichia coli* K-12 enzyme Adk (UniProt P69441), solved as the 2.20 Å X-ray structure PDB 4AKE, chain A.

Adk comprises three domains: a central CORE that provides the stable scaffold and nucleotide-binding framework, a LID (ATP-lid) that closes over ATP, and an NMP-binding domain (AMPbd) that recognises the acceptor nucleotide [@Krishnamurthy2004Associative]. Closure over bound substrates is central to catalysis, and reopening can be rate-limiting [@Ojeda-May2021Dynamic; @Schrank2013Conformational]. Long variants such as *E. coli* Adk move both mobile domains, whereas short variants such as *M. tuberculosis* Adk have a truncated ATP-lid and rely more on glycine-mediated flexibility [@Buchko2010Structural; @Lee2026NMR-driven]. LID architectures vary across homologues, and catalytic neighbourhoods are organised by domain architecture rather than being identical across the family [@Muir2025Evolutionary-scale].

Open-to-closed transitions couple substrate binding to chemistry [@Ojeda-May2021Dynamic; @Schrank2013Conformational]. The active-site arginine cluster comprises R36, R88, R123, R156 and R167, which position phosphoryl groups and balance nucleotide charge with Mg²⁺ [@Ojeda-May2021Dynamic]. Relative to wild type, R88A, R123A, R156K and R167A retain less than 1% activity, whereas R36A retains about 17% [@Ojeda-May2021Dynamic]. These arginines lower the phosphoryl-transfer barrier and delay reopening, maintaining the closed state [@Ojeda-May2021Dynamic; @Dulko-Smith2023Mechanistic]. R36, R123, R156, R167 and D158 form a coordinated network; D158 and D159 coordinate R123, R156 and R167, with R36 in the broader network rather than being oriented directly by these aspartates [@Dulko-Smith2023Mechanistic]. In the conserved Asp-Gly-Phe-Pro-Arg loop, Asp84 stabilises the Mg²⁺–water complex, and Gly85 and Phe86 stabilise a β-turn [@Rose1991Structural; @Krishnamurthy2004Associative]. D84H retained about 1% of wild-type activity under standard assays (1.5% ATP formation and 4.4% ADP formation at high Mg²⁺/nucleotide), whereas G85V and F86L were estimated at no more than about 0.5% [@Rose1991Structural]. Molecular-dynamics simulations indicate that ATP phosphates are strongly bound, that conserved Lys13 bridges ATP and AMP phosphates, and that hydrogen bonds to the AMP adenine contribute to NMP specificity [@Krishnamurthy2004Associative].

Beyond static interactions, conformational dynamics are functionally important in Adk [@Schrank2013Conformational; @Verma2022Insights]. In *M. tuberculosis* Adk, G32 and G46 in AMPbd and G128 in the ATP-lid undergo slow millisecond exchange; G32P and G128P significantly impair turnover and lock an open, less-active state, whereas G46P has a moderate activity effect, destabilises the hinge and hinders domain closure [@Lee2026NMR-driven]. Rate-limiting opening of substrate-binding domains is implicated in catalysis across Adk homologues [@Verma2022Insights], and LID heterogeneity mediates substrate binding in *E. coli* Adk [@Schrank2013Conformational]. Rationally designed, surface-exposed glycine substitutions can perturb the excited-state conformational ensemble while leaving the ground-state crystallographic structure unaffected, revealing a locally unfolded state that is depopulated upon binding [@Schrank2009Rational], while thermodynamic frameworks exist for characterising linked binding and local-folding reactions [@Schrank2011Strategies]. In *E. coli* Adk, distal changes can tune substrate affinity and turnover through domain-specific dynamic effects [@Saavedra2018Dynamic]. In prokaryotic adenylate kinases, thermal adaptation shifts flexibility rather than compactness [@Kontopoulos2025Changes], and different lineages appear to respond to similar thermal challenges with different evolutionary solutions [@Kontopoulos2025Changes]; highly homologous Adks modify intramolecular interactions to maintain a stability–flexibility balance [@Bae2004Structures]. Comparative work on *E. coli* Adk, *Odinarchaeota* Adk and human AK1 links bending, fraying or unfolding of helix termini in structural hot spots to dynamics and catalysis [@Mattsson2025Exploring]. These features make Adk a suitable model for testing whether conservation tracks burial and whether conserved positions can also be associated with regions involved in conformational transitions.

## Critical literature review

The literature converges on solvent exposure as a major, approximately linear correlate of residue-level evolutionary rate [@Franzosa2009Structural; @Scherrer2012Modeling; @Gong2009Structural]. Structure-aware modelling in yeast found a linear dependence of ω on RSA to outperform exposure-independent and binned alternatives [@Scherrer2012Modeling], consistent with earlier comparative observations [@Franzosa2009Structural] and with the use of conservation to separate buried from exposed hydrophobic residues in a nonredundant set of monomeric proteins [@Gowder2014Prediction]. Hydrophobic-core engineering in Adk provides a mechanistic counterpart: reduced local structural entropy and optimised hydrophobic contacts increase stability [@Moon2014Integrated], and even small additions of atoms to nonpolar cores destabilise the fold [@Spuergin1995Stability]. Broad agreement therefore exists that packing contributes substantially to conservation at buried sites [@Yeh2013Site-Specific; @Yeh2014Local].

Agreement weakens over the relative weight of competing structural predictors. Packing-density measures have been reported to outperform RSA, with solvent exposure making only a minor independent contribution [@Yeh2013Site-Specific; @Yeh2014Local], whereas other analyses retain exposure as primary and packing density as weak and secondary [@Franzosa2009Structural]. Gong and colleagues ranked accessibility first but emphasised hydrogen bonding and secondary structure [@Gong2009Structural], and compensatory coevolution identifies slowly evolving core-located pairs whose substitutions are mutually dependent [@Chaurasia2022The]. These differences may reflect different protein sets, rate estimators and descriptors, and indicate that RSA captures only part of the constraint acting on a site. The ensemble view offers a partial reconciliation: conservation may target conformational populations and equilibria rather than a single static structure [@Hilser2025Statistical].

Methodological studies clarify what conservation metrics measure. Alignments are the prerequisite for site-specific scores [@Pei2001; @Ashkenazy2016]; AL2CO implements entropy-, variance- and matrix-based indices and shows that averaging over neighbouring positions improves motif detection [@Pei2001]; Jensen–Shannon divergence can outperform simple Shannon entropy in identifying functional sites [@Capra2007]. ConSurf implements empirical Bayesian site-rate estimation that explicitly accounts for phylogeny and the stochasticity of substitution [@Ashkenazy2010; @Ashkenazy2016], and this Bayesian implementation was reported as more accurate than the maximum-likelihood method used in an earlier release [@Landau2005]. ConSurf-DB provides pre-calculated conservation profiles for PDB structures [@Goldenberg2008; @Chorin2019]. Mapping scores onto structures reveals clustered patches typical of functional sites [@Landau2005; @Ashkenazy2016]. Conservation is nevertheless much less effective at protein–protein interfaces than at catalytic or ligand-binding sites [@Capra2007], and attempts to recover folding-nucleus residues from conservation have reached conflicting conclusions: a re-analysis using a physicochemically weighted score found that nucleus residues were not significantly more conserved than the remainder of the protein, and attributed the earlier disagreement to differences in data sets, alignment quality and the definition of the nucleus rather than to the use of entropy-based scores [@Liu2006Folding]. Conservation therefore does not map cleanly onto any single structural or functional category. Reduced amino-acid alphabets can improve fold-assignment sensitivity and selectivity by grouping physicochemically similar residues [@Peterson2009].

Several limitations recur: evaluating RSA on a single structure misses variability among homologues and thermodynamic fluctuations in flexible/surface regions [@Tien2013Maximum]; choice of maximum-ASA normalisation alters RSA values and downstream hydrophobicity scales [@Tien2013Maximum]; and treating RSA as evolutionarily invariant can break down across sequence evolution [@Scherrer2012Modeling]. Sequence conservation alone conflates distinct structural and functional signals across buried/core positions, interfaces and specificity sites, and population constraint can help disentangle them [@MacGowan2024A]; RSA-scaled models neglect epistasis [@Tsishyn2025Residue]. Simulation-based conclusions about Adk dynamics can be sensitive to simulation conditions; early molecular-dynamics work found reliable nucleotide-binding dynamics only when solvent was represented explicitly [@Kern1994Nucleotide], and substrate binding and hinge unfolding can give different pictures depending on the modelled pathway [@Brokaw2010]. In addition, broader conclusions about evolutionary determinants draw on work in selected model organisms and experimental systems, so generalisation beyond those systems requires caution [@Zhang2015Determinants; @Koonin2010Constraints; @Bloom2014Experimentally]. Most importantly, direct residue-level RSA–conservation correlations in bacterial Adk are sparse; existing Adk work instead documents catalytic, substrate-contacting and dynamic positions [@Ojeda-May2021Dynamic; @Dulko-Smith2023Mechanistic; @Lee2026NMR-driven], while large-scale measurements show catalytic heterogeneity across orthologues and mutants [@Muir2025Evolutionary-scale].

## Research gap and scientific rationale

The synthesis identifies a specific gap. General studies establish that buried residues tend to be more conserved [@Franzosa2009Structural; @Scherrer2012Modeling], and Adk studies show that particular catalytic, Mg-coordinating and glycine-mediated dynamic positions are functionally characterised [@Ojeda-May2021Dynamic; @Dulko-Smith2023Mechanistic; @Lee2026NMR-driven]. What remains untested in bacterial Adk is whether conservation covaries with RSA across the whole protein and whether residues departing from the burial pattern can be interpreted structurally or functionally, particularly in relation to known conformational changes [@Schrank2013Conformational; @Lee2026NMR-driven; @Mattsson2025Exploring].

Three classes of conserved residues must be distinguished. First, buried residues conserved primarily through structural packing and folding stability, consistent with hydrophobic-core mutagenesis results [@Moon2019Structural; @Spuergin1995Stability]. Second, surface-exposed residues conserved because of substrate binding or catalytic chemistry [@Rose1991Structural; @Franzosa2009Structural]. Third, residues in clefts and mobile-domain termini that may be interpreted in relation to conformational transitions [@Schrank2009Rational; @Lee2026NMR-driven; @Mattsson2025Exploring]; ensemble thinking provides a general reason to consider conformational populations [@Hilser2025Statistical]. Conservation alone cannot separate these classes [@Capra2007; @MacGowan2024A], and RSA alone is an imperfect structural descriptor [@Tien2013Maximum].

Bacterial Adk is a suitable model for addressing this gap because it is a compact, well-characterised enzyme and because large sets of bacterial orthologues are available for comparative analysis [@Muir2025Evolutionary-scale; @Buchko2010Structural]. The design that follows is a residue-level comparison, on a single reference structure, between a phylogeny-aware conservation estimate derived from a redundancy-reduced bacterial alignment [@Katoh2013MAFFT] and relative solvent accessibility computed from that structure [@Mitternacht2016FreeSASA; @Tien2013Maximum]. Redundancy reduction limits the influence of closely related sequences but does not by itself guarantee taxonomic spread or phylogenetic independence, so taxonomic diversity is verified and reported, an entropy-based baseline is retained alongside the phylogeny-aware score, and score direction is fixed so that higher values always mean greater conservation. Dataset sizes, clustering thresholds, alignment parameters, the gap-occupancy rule, the annotation sets and the statistical procedures are specified in the Methods and are not anticipated here. No laboratory work, molecular-dynamics simulation, docking or predictive modelling is introduced.

The analysis quantifies conservation and solvent accessibility at every reference position and examines conserved surface positions against annotated functional residues and regions associated with known conformational transitions. This makes it possible to determine whether conservation is associated with residue-level solvent accessibility and whether deviations from the expected burial–conservation relationship correspond to structurally or functionally characterised regions of Adk. Non-causal scope, single-structure/single-family limits and the status of conformational-change associations are stated in Significance of the study; the hypothesis boundaries are as defined above.

## Research questions

The central research question is: **How is evolutionary conservation related to residue-level solvent accessibility in bacterial Adk, and can existing functional and dynamics annotations help interpret conserved exceptions?** In narrower terms, this becomes: are highly conserved residues in bacterial Adk disproportionately located in buried regions of the structure, and how do conserved positions relate to known conformational changes?

Three secondary questions refine this inquiry. First, what is the relationship between evolutionary conservation and relative solvent accessibility across Adk residues? Second, do buried residues exhibit greater conservation than solvent-exposed residues, and how large is any difference? Third, are highly conserved surface-exposed residues more often found among functionally annotated or dynamics-associated positions, as defined at the start of this chapter, than among the remaining positions? Together these questions examine both the general association and the informative exceptions.

## Research objectives

The investigation pursues five objectives.

1. Quantify evolutionary conservation across bacterial adenylate kinase residues from a taxonomically diverse, redundancy-reduced bacterial Adk alignment, with the clustering threshold and its pre-registered alternatives specified in the Methods. Redundancy reduction does **not** by itself guarantee taxonomic spread or phylogenetic independence; taxonomic diversity is verified and reported, and conservation is estimated from phylogeny-aware site rates with a Shannon-entropy baseline.
2. Assess the relationship between residue conservation and relative solvent accessibility calculated from the reference structure.
3. Determine whether buried residues (`RSA <0.10`) exhibit greater evolutionary conservation than solvent-exposed residues (`RSA >0.25`), with partial residues excluded from the primary binary comparison.
4. Investigate whether highly conserved surface-exposed residues correspond to functionally annotated or dynamics-associated positions, using the functional set and the conformational-transition set as interpretive context rather than as proof of essentiality (the conformational-transition set's membership is defined under Hypotheses).
5. Evaluate whether solvent accessibility helps distinguish structural constraints from functional constraints on evolutionary conservation, while identifying the limitations of interpreting conservation as evidence of functional importance.

These objectives remain confined to conservation, accessibility and their interpretation; they do not extend to additional structural metrics, docking or predictive modelling.

## Hypotheses

**H1 — Buried residues are more conserved than solvent-exposed residues.** Because core residues are required for folding, packing and stability, low RSA is expected to accompany high conservation, and conservation should correlate negatively with RSA [@Franzosa2009Structural; @Scherrer2012Modeling; @Moon2019Structural]. The null hypothesis (H0₁) is that no significant relationship exists between conservation and RSA and that buried (`RSA <0.10`) and exposed (`RSA >0.25`) residues do not differ; partial residues are excluded from this primary test. This is testable by Spearman correlation and Mann–Whitney U comparison, with effect sizes and confidence intervals reported alongside significance tests.

**H2 — A subset of highly conserved, solvent-exposed residues occurs in functionally annotated or dynamics-associated regions.** Catalytic arginines and DGFPR-loop residues are functionally characterised in Adk [@Ojeda-May2021Dynamic; @Rose1991Structural], and helix-terminal plasticity provides additional dynamic context [@Mattsson2025Exploring]. In the annotation set used here, the 27 functionally annotated residues and the 68 dynamics-associated residues overlap at 11 positions; the annotation table therefore provides a defined basis for asking whether flagged positions are more conserved than the remaining positions, and whether conserved exposed positions coincide with these sets. The dynamics-associated set is coextensive with the NMP and LID domains, so the second limb of H2 is a contrast of domain membership and not a test of residue-level dynamic behaviour; the 11 positions that carry a recorded evidence tier are examined separately, as an exploratory check. The null hypothesis (H0₂) is that conserved exposed residues are independent of annotated functional or dynamics-associated positions and that flagged positions show no greater conservation. This is testable by comparing annotated and remaining positions with a permutation or non-parametric test. Any observed correspondence will be interpreted as an association, not proof that conservation establishes functional importance.

**H3 — Solvent accessibility alone does not explain the functional or dynamic context of conserved residues.** This is an interpretive, non-predictive hypothesis. It asks whether conserved exposed positions include annotated functional or dynamics-associated residues that a burial-based account would not by itself identify: interfaces can impose a separable constraint [@Franzosa2009Structural], population constraint complements evolutionary conservation [@MacGowan2024A], and Adk conformational heterogeneity and helix-terminal plasticity link dynamics to function [@Schrank2013Conformational; @Mattsson2025Exploring]. The null hypothesis (H0₃) is that RSA-based classification alone is sufficient to interpret conserved residues, so that functional and dynamics annotations add no interpretive information. This is evaluated descriptively by checking conserved exposed positions against the defined annotation sets and known transition regions, not by fitting predictive models. H3 is accordingly not accompanied by a test statistic, a p-value or an adjusted q-value: the quantities reported for it are summaries, H0₃ is stated for symmetry with H1 and H2 rather than formally tested, and no H3 summary should be read as a rejected null.

The rationale is mechanistic: H1 reflects folding and packing requirements, H2 catalytic, binding and dynamic requirements, and H3 the integration of multiple selective pressures that one structural variable cannot resolve. These hypotheses test associations and correspondence with existing annotations; they do not establish causation or demonstrate that conservation alone is sufficient evidence of functional importance. Each hypothesis is evaluated using only the conservation, accessibility and annotation data described in the Methods.

## Significance of the study

The investigation clarifies how protein evolution interacts with structural constraint and functional importance. Quantifying the conservation–RSA association in a well-characterised bacterial enzyme tests whether the general buried-versus-exposed pattern holds in Adk and would provide an effect size for that relationship. It also refines the interpretation of conservation: a strong association would be consistent with substantial structural constraint, whereas a weak one would suggest that other selective pressures, including functional requirements not captured by static exposure, may contribute substantially.

Examining conserved surface positions against catalytic, binding, mutagenesis and conformational annotations provides a means of identifying residues whose conservation is consistent with known structural or functional roles. It also helps distinguish potential functional constraints from the general pattern of structural conservation without assuming that every conserved residue is experimentally essential.

This study can establish whether evolutionary conservation is associated with residue-level solvent accessibility and whether conserved positions correspond to regions implicated in conformational changes in Adk. It cannot, by itself, establish that solvent accessibility causes evolutionary conservation or that highly conserved residues are necessarily functionally important. Such conclusions would require additional experimental or mechanistic evidence capable of testing causal relationships and individual residue functions.

Methodologically, the work integrates conservation with structural information while acknowledging its limits (single family, single reference state, sequence sampling, choice of conservation metric); conclusions are bounded to bacterial Adk and to the relationships measured here, not a universal rule.

<!-- ===================== CHAPTER BREAK ===================== -->

# Methods

## Sequence dataset curation

Adk sequences were retrieved in full from the reviewed section of UniProtKB, restricted to Bacteria and annotated as adenylate kinase: 695 entries (release 2026_04). Entries were kept if they carried the Pfam PF00406 domain, were 150–250 residues long — keeping short-LID variants while excluding fragments and probable fusions — held only standard amino acids and were not exact duplicates. Four failed the length filter and 170 were duplicates, leaving 521 sequences. Redundancy was reduced with CD-HIT 4.8.1 [@Fu2012CDHIT; @Li2006CDHIT] at 90% identity, giving 354 representatives; 80% and 70% were piloted (280 and 193), 70% being judged too restrictive. Clustering reduces redundancy but does not confer phylogenetic independence. The redundancy sensitivity analyses are CD-HIT-70% and the full pool.

## Structural representatives

The open and closed conformations were represented by PDB 4AKE (open, apo; 2.20 Å) and 1AKE (closed, Ap5A-bound; 2.00 Å), chain A of each, with 4AKE chain A the pre-registered reference state. This is the conventional open/closed pair for the enzyme and the only one determined for the same sequence at comparable resolution; both match P69441 exactly across residues 1–214, with no missing atoms and no modelling. The bisubstrate inhibitor Ap5A [@Mueller1992Ap5A] was removed before accessibility was computed, so closed-state values describe the closed arrangement without the ligand occluding it rather than a relaxed apo closed state, which does not exist experimentally. The highest-occupancy conformer was taken throughout.

## Functional annotation

Annotation came from named sources without computed inference: the reviewed UniProtKB entry for P69441 gave the ATP- and AMP-binding sites, the domain boundaries NMP (30–59), LID (122–159) and CORE, and the mutagenesis records, while conserved-motif, characterised-mutation and conformational-transition assignments came from the primary literature. Every residue carries an evidence tier (Appendix B).

One property of the conformational-transition set — the dynamics set — must be stated before any result that uses it. It was built by assigning every residue of the two mobile domains, so its 68 members are exactly the 30 NMP and 38 LID residues: a domain-membership label, not a record of dynamic behaviour, and only 11 carry an evidence tier. It is reported here as a contrast between the mobile domains and the CORE.

## Conservation scoring

The analysis set of 355 sequences — the 354 representatives plus the reference-forced P69441, spanning 253 genera — was aligned with MAFFT 7.526 [@Katoh2013MAFFT] using L-INS-i, fixed explicitly rather than left to `--auto` so that the redundancy sensitivity analysis varies the threshold alone. Sensitivity alignments used FFT-NS-i, MUSCLE 5.3 [@Edgar2022MUSCLE5] and L-INS-i on the smaller set and full pool.

Conservation was estimated from empirical-Bayes posterior mean site rates computed with IQ-TREE 3.1.4 [@Wong2026IQTREE3] under ModelFinder selection [@Kalyaanamoorthy2017ModelFinder] with a fixed seed. Q.YEAST+I+G4 was selected by BIC, ahead of LG+I+G4 by ΔBIC 33.6; such names refer to the data a matrix was estimated from, not to the data analysed (Appendix C). Site rates being model-conditional, LG+I+G4 and BLOSUM62+F+I+G4 were re-estimated on the fixed tree as sensitivity analyses, agreeing at Spearman ρ ≥ 0.98.

The conservation score is the negated rate, so higher means more conserved and the score stays finite at invariant sites, taking its maximum of zero. Residues were mapped from alignment column to structure, the reference sequence matching chain A of both structures across all 214 positions. A residue was excluded when its column exceeded 50% gaps, removing five (A186–N190); cut-offs of 0.3 and 0.2 are sensitivity analyses.

Posterior means under four gamma categories are coarse: the 209 analysed residues take 64 distinct values, 43 tying at the top-quartile cut-off, so the highly conserved set holds 57 rather than 52; invariant-only and top-tertile definitions are pre-registered sensitivity analyses. The candidate set held no free-rate model, so that class went unevaluated (see Results).

## Solvent accessibility (RSA)

Solvent-accessible surface area was computed per residue with FreeSASA 2.2.1 [@Mitternacht2016FreeSASA] (Lee–Richards, 1.4 Å probe) and divided by the Tien et al. (2013) maximum [@Tien2013Maximum], giving RSA classed buried (< 0.10), partially exposed (0.10–0.25) or exposed (> 0.25). Primary values come from isolated chain A of 4AKE; closed-state and full-asymmetric-unit values are sensitivity analyses, the latter because the crystallographic partner covers part of chain A's NMP cleft. Isolated chains gave comparability between states, so oligomer interfaces were not assessed. The reference state is consequential rather than neutral: substrate-cleft residues, most nucleotide-binding and catalytic positions among them, are exposed when open and buried once the domains close (see Discussion).

Accessibility was cross-checked against mkdssp 4.6.1 [@Kabsch1983DSSP; @Touw2015DSSP] on identical inputs; the two agree closely (Spearman ρ ≥ 0.995, class agreement ≥ 96.7%, κ ≥ 0.948), with every disagreement borderline and no systematic offset (Appendix B).

## Statistical analysis

Every test was at the level of the reference residue and two-sided, with no directional alternative specified in advance. H1 used Spearman rank correlation overall and per domain, buried and exposed residues being compared by Mann–Whitney U with Cliff's δ. H2 compared each annotation family with the remainder by a permutation test on Cliff's δ, and tested conserved-and-exposed membership by permutation enrichment against three backgrounds, reported as an odds ratio with a Woolf interval, an enrichment factor and a permutation p. H3 was descriptive: no model fitting, no test statistic.

Multiplicity was controlled by Benjamini–Hochberg within two pre-registered families at q < 0.05. The H1 family of eight is the Spearman and Mann–Whitney tests over all residues and within CORE, NMP and LID (2 × 4); the H2 family of twenty comprises **5 conservation comparisons** (each testable annotation family vs the remainder) **+ 15 enrichment comparisons** (five testable annotation families × three backgrounds); total 5 + (5 × 3) = **20 tests**. Two further families were not testable. Sensitivity analyses, H3 quantities and post-hoc analyses lie outside both families, unadjusted. Four post-hoc analyses, added after the pre-registered results were known under a recorded decision, revise nothing above and are reported separately in the Results (protocol, Appendix C). Effect sizes with 95% percentile bootstrap intervals (10,000 resamples, fixed seed) are primary; implementation choices settled before the first run are in Appendix C.

**Caveat (non-independence).** Residues are not independent observations: neighbours in sequence and in space share structural environment, alignment quality and phylogenetic history, so the effective sample size is smaller than the residue count, nominal p values are anti-conservative, and no block resampling was pre-registered (see Discussion).

## Software environment

Analyses ran in a pinned, lock-file-controlled environment (Appendix C) using CD-HIT 4.8.1 [@Fu2012CDHIT; @Li2006CDHIT], MAFFT 7.526 [@Katoh2013MAFFT], MUSCLE 5.3 [@Edgar2022MUSCLE5], IQ-TREE 3.1.4 [@Wong2026IQTREE3; @Nguyen2015IQTREE], FreeSASA 2.2.1 [@Mitternacht2016FreeSASA] and mkdssp 4.6.1 [@Kabsch1983DSSP; @Touw2015DSSP], with analysis code in Python [@Cock2009Biopython; @Harris2020NumPy; @Virtanen2020SciPy; @McKinney2010pandas; @Seabold2010Statsmodels]. Figures were drawn with matplotlib [@Hunter2007Matplotlib] from frozen tables, recomputing no statistic; Figure 3's structural panels were rendered in PyMOL [@PyMOL]. ConSurf is cited as a comparator only [@Ashkenazy2010; @Ashkenazy2016].

## Review, reproducibility and data availability

An independent reviewer, uninvolved in selecting parameters or executing analyses, assessed the design against a written template and returned a verdict of approved with actions before the reported analyses were run; a review of the executed analysis was not complete when this draft was prepared. Every analysis ran from a deterministic, scripted command line, with versions, parameters, seeds, checksums and timestamps recorded per run. The accessions, datasets, alignments, tree and site rates, per-residue tables and test outputs are deposited in the project repository with checksums and run records, and indexed in Appendices A to D. Structures 4AKE and 1AKE are available from the RCSB Protein Data Bank, P69441 from UniProtKB.

<!-- ===================== CHAPTER BREAK ===================== -->

# Results

All estimates below are associations. Conservation is not evidence of function,
and no causal claim is made or implied.

## Analysis set

The complete UniProtKB retrieval returned 695 reviewed bacterial adenylate kinase
entries, of which 521 survived curation and 354 remained after clustering at 90%
identity; adding the *Escherichia coli* K-12 reference P69441 gave an analysis
set of 355.

Of the 214 reference residues, five (A186–N190) fall in alignment columns more
than half gap and were excluded by the gap rule, leaving **209 residues** in
every test reported here: 61 buried, 35 partially exposed and 113 exposed.
Fifty-seven meet the definition of highly conserved — top-quartile conservation,
score ≥ −0.1650 — larger than the nominal 52 because 43 residues tie at the
threshold. Ties are pervasive: 72.7% of included residues share a score with
another. Conservation and accessibility along the sequence are in Supplementary
Figure S1.

Two features of the data govern how the numbers below should be read. Residues
are not independent observations, so nominal p-values are anti-conservative and
effect sizes with intervals are primary; and heavy ties limit resolution among
the most conserved residues, so membership near the threshold should not be
over-interpreted.

## Global correlation between accessibility and conservation

Across all 209 residues, conservation falls as accessibility rises (Figure 1).
![**Figure 1. Evolutionary conservation decreases as relative solvent accessibility increases across the 209 analysed residues of *Escherichia coli* adenylate kinase.** Each point is one reference residue of *E. coli* K-12 adenylate kinase (UniProt P69441), plotted by relative solvent accessibility (RSA) computed with FreeSASA 2.2.1 (Lee–Richards, 1.4 Å probe) on the isolated chain A of PDB 4AKE (open, apo; ligands and waters removed) and expressed as a fraction of the Tien et al. (2013) theoretical maximum accessibility, against conservation, defined as the negative of the empirical-Bayes posterior mean site rate estimated by IQ-TREE 3.1.4 under Q.YEAST+I+G4 from 355 bacterial adenylate kinase orthologues aligned with MAFFT L-INS-i (308 alignment columns), so that higher values denote stronger conservation and 0 denotes an invariant site. Point colour denotes structural domain (CORE, n = 141; NMP, n = 30; LID, n = 38). Vertical dashed lines mark the pre-registered RSA class boundaries (buried < 0.10, exposed > 0.25); the horizontal dotted line marks the 14 invariant sites. Open rings mark the 19 residues meeting the pre-registered conserved-and-exposed criterion (conservation in the top quartile, score ≥ −0.1650, together with RSA > 0.25), of which 12 carry an independent functional annotation; the three most accessible of these are labelled. Marginal histograms show the univariate distributions. Spearman's rank correlation is ρ = −0.515 (95% bootstrap CI −0.613 to −0.404; Benjamini–Hochberg q < 0.0001 within a family of 8 tests; n = 209), from 10,000 bootstrap resamples. The five gap-rule-excluded residues (A186–N190) are omitted.](F1_rsa_vs_conservation.png)
 Spearman's rank correlation is **ρ = −0.515, 95% bootstrap CI [−0.613, −0.404],
q < 0.0001**: the more conserved a residue, the less exposed it tends to be.

The relationship holds when accessibility is reduced to the pre-registered
classes: the 61 buried residues against the 113 exposed give **Cliff's δ = 0.610
[0.478, 0.733], q < 0.0001**, positive δ indicating greater conservation among
buried residues. Median conservation decreases monotonically across the three
classes (−0.1666, −0.5338, −1.0746), so the effect is not produced by the
extremes alone, and leaving out any single residue moves ρ only within
[−0.535, −0.508].

Both H1 tests reject H0₁ at q < 0.05.

## Domain-specific breakdown

The association is present in all three domains and never changes direction
(Figure 2): strongest in LID and CORE, least precisely estimated in NMP.
![**Figure 2. Buried residues are more conserved than exposed residues within the CORE and LID domains, with the NMP domain under-powered.** Conservation (defined as in Figure 1) for every residue of each structural domain, stratified by the pre-registered RSA class (buried < 0.10, partially exposed 0.10–0.25, exposed > 0.25; RSA as in Figure 1). Points are jittered horizontally for visibility and the horizontal bar marks the class median; counts are given beneath each class. Brackets report Cliff's δ for the buried versus exposed comparison with its 95% bootstrap CI and Benjamini–Hochberg-adjusted q value (Mann–Whitney U test, family of 8 tests): CORE δ = 0.664 (0.503 to 0.809), NMP δ = 0.583 (0.222 to 0.889), LID δ = 0.615 (0.316 to 0.859). Positive δ indicates greater conservation among buried residues. The NMP comparison rests on four buried residues and does not reach the conventional q < 0.05 threshold (q = 0.0713); it is reported as inconclusive rather than null. Partially exposed residues are plotted as open symbols and are not part of the buried versus exposed test. The five gap-rule-excluded residues (A186–N190) are omitted.](F2_domain_burial.png)

**Table 1. The conservation–accessibility association within each structural domain.** Spearman's ρ and Cliff's δ (buried versus exposed) with 95% bootstrap confidence intervals and Benjamini–Hochberg-adjusted q values.

| Domain | n | Spearman ρ [95% CI] | q | Cliff's δ [95% CI] | q |
| --- | --- | --- | --- | --- | --- |
| CORE | 141 | −0.569 [−0.675, −0.442] | < 0.0001 | 0.664 [0.503, 0.809] | < 0.0001 |
| LID | 38 | −0.627 [−0.782, −0.392] | < 0.0001 | 0.615 [0.316, 0.859] | 0.0088 |
| NMP | 30 | −0.335 [−0.681, 0.050] | 0.0713 | 0.583 [0.222, 0.889] | 0.0713 |

The NMP result requires care. Its correlation does not reach the conventional
threshold and its interval includes zero, but both point estimates run the same
way as the other domains and the burial comparison rests on four buried residues
against eighteen exposed. What distinguishes NMP here is the precision of the
estimate, not the direction of the effect: the result is **inconclusive rather
than null**.

Highly conserved residues are distributed unevenly: 35 of 141 in CORE, 13 of 30
in NMP and 9 of 38 in LID.

## Residues that depart from the trend

Nineteen residues are simultaneously highly conserved and exposed — the
combination the global correlation makes least expected (Figure 3; Table 2).
Twelve carry a functional annotation and nine fall in the dynamics set;
seventeen are in at least one, and only Q28 and D61 in neither.

![**Figure 3. Conservation and solvent accessibility mapped onto the structure of *Escherichia coli* adenylate kinase.** Cartoon representation of chain A of PDB 4AKE (open, apo conformation), in one orientation across all three panels. (a) Domain architecture, coloured as in Figures 1 and 2 (CORE, NMP, LID), provided as an orientation key. (b) Conservation and (c) relative solvent accessibility, both as defined in Figure 1, each binned into the categories used in the statistical analysis: conservation by quartile of the analysed residues, with the top bin the pre-registered highly conserved set (n = 57); RSA by the pre-registered classes (buried < 0.10, partial, exposed > 0.25). Discrete bins are used because the conservation values are strongly left-skewed. Black sticks mark the side chains of the 19 conserved-and-exposed residues; the five gap-rule-excluded residues (A186–N190) are grey in every panel. Values are supplied as coordinate files carrying conservation and RSA in the B-factor column (`F3_4AKE_chainA_conservation.pdb`, `F3_4AKE_chainA_rsa.pdb`); no structural metric beyond solvent accessibility was derived from the coordinates.](F3_structures.png)

**Table 2. The nineteen residues that are simultaneously highly conserved and exposed in the open, apo reference state (4AKE).** Conservation is the negated site rate; RSA is given for both conformations to four decimal places, the precision at which the pre-registered class boundaries (buried < 0.10, exposed > 0.25) were applied. Annotation columns are the pre-registered functional and dynamics sets.

| Residue | Domain | Conservation | RSA (open) | RSA (closed) | Functional | Dynamics |
| --- | --- | --- | --- | --- | --- | --- |
| P9 | CORE | −0.1650 | 0.3339 | 0.1278 | yes | no |
| G10 | CORE | −0.1650 | 0.3756 | 0.1526 | yes | no |
| G12 | CORE | 0.0000 | 0.3338 | 0.2139 | yes | no |
| G14 | CORE | −0.1650 | 0.4490 | 0.2344 | yes | no |
| T15 | CORE | −0.1650 | 0.4622 | 0.1965 | yes | no |
| Q28 | CORE | −0.1650 | 0.3256 | 0.1523 | no | no |
| D33 | NMP | −0.1650 | 0.4133 | 0.2206 | no | yes |
| R36 | NMP | −0.1650 | 0.5728 | 0.1856 | yes | yes |
| M53 | NMP | −0.1650 | 0.3934 | 0.1447 | no | yes |
| G56 | NMP | 0.0000 | 0.6793 | 0.0356 | no | yes |
| L58 | NMP | −0.1650 | 0.8180 | 0.2421 | yes | yes |
| D61 | CORE | −0.1650 | 0.2548 | 0.1994 | no | no |
| R88 | CORE | 0.0000 | 0.3387 | 0.2952 | yes | no |
| R119 | CORE | 0.0000 | 0.3042 | 0.1752 | yes | no |
| S129 | LID | −0.1650 | 0.3604 | 0.2905 | no | yes |
| T149 | LID | −0.1650 | 0.4155 | 0.3672 | no | yes |
| R156 | LID | 0.0000 | 0.4050 | 0.1088 | yes | yes |
| D158 | LID | 0.0000 | 0.3370 | 0.0766 | yes | yes |
| R167 | CORE | 0.0000 | 0.3131 | 0.1083 | yes | no |

This set is strongly enriched for annotated function. Two quantities are reported
and are not interchangeable: the **odds ratio** compares the odds of carrying an
annotation inside and outside the set, while the **enrichment factor** is the
ratio of the two annotated proportions, the odds ratio being the larger whenever
the proportions are high. Against all remaining
residues, 12 of the 19 carry a functional annotation against 15 of 190 elsewhere:
odds ratio **20.00 [6.85, 58.36]**, enrichment factor **8.00**, q = 0.0002. The
sharpest contrast is with residues exposed but not conserved (12/19 against 3/94;
OR 52.00 [11.83, 228.53], factor 19.79), and enrichment against buried residues
is also strong (OR 15.71 [4.47, 55.21], factor 6.42). Ten of the nineteen are
nucleotide-binding (OR 15.13 [5.23, 43.76], factor 7.69, q = 0.0004) and four
catalytic (OR 25.07 [4.24, 148.20], q = 0.0013).

The conservation comparison agrees: annotated residues are more conserved than
the remainder (δ = 0.744 [0.586, 0.875], q = 0.0002), as are the
nucleotide-binding (δ = 0.698), catalytic (δ = 0.867) and characterised-mutation
(δ = 0.762, q = 0.0336) subsets (Supplementary Figure S2).

The dynamics set behaves differently: δ = 0.147 [−0.011, 0.304], q = 0.0904, and
it is not enriched among conserved-exposed residues (OR 2.00 [0.77, 5.18],
factor 1.53, q = 0.2062). This
is not a finding about protein dynamics and is not reported as one: its 68
members are exactly the 30 NMP and 38 LID residues, so the comparison asks
whether the mobile domains are more conserved than the CORE, overlapping the
per-domain analyses above. Only 11 carry an evidence tier, and that subset is
examined under Robustness.

The most accessible members are L58 (RSA 0.8180), G56 (0.6793) and R36 (0.5728),
all in NMP. Four arginines — R88, R119, R156 and
R167 — carry a site rate of zero yet remain exposed; all are annotated
nucleotide-binding or catalytic, and they are the clearest cases of conservation
that accessibility does not explain. One qualification applies to the enrichment:
some motifs involved, notably the P-loop and the DGFPR loop, were historically
identified partly *because* their residues are conserved, so the test is not
fully independent of the conservation estimates it uses.

## Conformational-state comparison

Adenylate kinase closes over its substrates, so accessibility is not fixed.
Taking RSA from the closed structure 1AKE gives a **stronger** association
(ρ = −0.694 [−0.752, −0.623]), and chain A within the full asymmetric unit gives
ρ = −0.594 [−0.671, −0.502]. H1 is therefore not an artefact of the open
conformation; if anything the open state understates it.

The H2 enrichment behaves in the opposite way, the most important qualification
in these results. Under closed-state accessibility only four residues meet the
criterion (M1, R88, S129, T149) and the enrichment is no longer demonstrable
(OR 2.29, p = 1.0).
That is absence of evidence rather than evidence of absence: with four residues
the comparison has almost no power. The collapse is visible per residue — of the
twelve annotated conserved-exposed residues in the open state, eleven become
partially exposed or buried on closure, and only R88 remains exposed.

M1, the one member of the closed-state set not carried over from the open one, is
the unannotated N-terminal residue; its accessibility rises from RSA 0.2321 to
0.2941 on closure, crossing the 0.25 boundary by 0.044 units. It enters the set
by crossing a hard class threshold, not through any change in conservation. S129
and T149 are unannotated LID residues exposed in both states, and R88 is the only
annotated residue common to both.

The conserved-exposed residues are therefore substrate-cleft residues accessible
*because the enzyme is open and unliganded*, and H2 must not be generalised to
surface residues independently of conformation. In the full asymmetric unit,
where the crystallographic partner partly covers the cleft, twelve residues
qualify and the enrichment is reduced but clear (OR 12.39 [3.60, 42.70],
unadjusted p < 0.0001): it survives partial occlusion, but its magnitude depends
on how much cleft is exposed.

## Robustness

Nineteen pre-registered sensitivity analyses re-estimate the primary correlation
under alternative conservation metrics, substitution models, alignments,
redundancy filters, structural states, MaxASA scales, class boundaries and gap
thresholds (Figure 4). Estimates range from
−0.434, using the Shannon baseline, to −0.694 for the closed state. **No interval includes zero.** Sixteen use the full
209 residues; the three that alter the residue set are the stricter gap
thresholds of 0.3 (n = 195) and 0.2 (n = 185), and the active-site exclusion
(n = 182).

![**Figure 4. The conservation–accessibility association is reproduced under every pre-registered alternative analysis.** Spearman's ρ between conservation and RSA (as defined in Figure 1) re-estimated under each of the 19 sensitivity analyses specified in the analysis plan, spanning the conservation metric, the substitution model, the multiple sequence alignment, the redundancy filter, the structural state and MaxASA reference used for RSA, the RSA class boundaries, the definition of high conservation, the gap-exclusion threshold, and exclusion of the functionally annotated residues. Points are the point estimates and horizontal lines the 95% bootstrap CIs (10,000 resamples); the shaded band is the 95% CI of the primary analysis (ρ = −0.515, −0.613 to −0.404). Estimates range from −0.434 to −0.694 and no interval includes zero. Analyses that alter the residue set report their own n (182, 185, 195); all others use the primary n = 209. These are unadjusted robustness checks, not part of either corrected test family.](F4_sensitivity.png)

Two deserve mention. Removing the 27 functionally annotated residues and
re-running H1 on the remaining 182 gives ρ = −0.618 [−0.704, −0.513], at least as
strong as the primary estimate, so the relationship is not an artefact of the
active site. And restricting the dynamics set to its 11 evidence-tiered residues
makes it both more conserved than the remainder (δ = 0.616 [0.345, 0.833],
unadjusted p = 0.0005) and enriched among conserved-exposed residues (OR 6.97 [1.83, 26.53],
unadjusted p = 0.0112), where the unrestricted set showed neither. That second
result is exploratory and needs an independently curated annotation before it can
be interpreted.

The pre-registered descriptive quantities for H3 follow. They are descriptive by
design: no test statistic or q-value is computed, and the intervals are bootstrap
intervals around summaries rather than evidence against H0₃. Conservation varies
far more among exposed residues than buried ones (SD 0.8140 against 0.2501), and
within the functionally annotated residues its correlation with accessibility
essentially vanishes (ρ = −0.087 [−0.462, 0.314], n = 27) while remaining strong
among residues with neither functional nor dynamics annotation (ρ = −0.692
[−0.768, −0.592], n = 125; the sets overlap at 11 positions, so their union is 84
of 209). These summaries are consistent with accessibility accounting for less of
the conservation pattern among annotated residues; they do not establish it.

## Post-hoc analyses

Four further analyses were run **after** the pre-registered results above were
known, under a recorded decision. They are not pre-registered, replace nothing
above, and revised no pre-registered threshold or estimate. Scope is unchanged.

![**Figure 5. Four post-hoc analyses, none of which overturns a pre-registered result.** (a) Number of distinct conservation values among the 209 analysed residues under the pre-registered Q.YEAST+I+G4 and under two free-rate models fitted on the same tree, with the percentage of residues sharing a value annotated. (b) Spearman ρ between conservation and RSA with moving-block bootstrap 95% intervals at block lengths 1–30 residues; the shaded band is the pre-registered i.i.d. interval. (c) Conserved-exposed membership across conformational states for the 57 highly conserved residues, partitioned into those exposed in both states, in the open state only, and in the closed state only. (d) Spearman ρ with 95% bootstrap intervals under four maximum-ASA normalisation scales. These analyses were not pre-registered.](P1_posthoc_summary.png)

### A finer rate model

ModelFinder was invoked with `-m TEST`, whose candidate set held 59 models and
**no free-rate (`+R`) model** — the class best suited to the resolution problem
above was never in the competition Q.YEAST+I+G4 won.
Fitting Q.YEAST+R4 and +R6 on the fixed primary tree, against a refitted
Q.YEAST+I+G4 baseline, shows free-rate heterogeneity is not automatically better:
+R4 fits **worse** (ΔBIC +406.8), four categories being unable to absorb the
invariant sites and the variable spread at once, while +R6 fits **decisively
better** (ΔBIC −261.4).

Under +R6 the ties largely dissolve: distinct values rise from 64 to 134, the
tied fraction falls to 43.1%, and residues sitting exactly on the cut-off fall
from 43 to 4 (Figure 5a), leaving 53 highly conserved.
No conclusion depends on that: the two score sets correlate at ρ = 0.990, the
primary association is unchanged (ρ = −0.512 [−0.613, −0.397] against −0.515
[−0.611, −0.402]), the
conserved-exposed set holds 17 rather than 19, and the functional enrichment is
**stronger** (OR 28.32, factor 9.04, p < 0.0001). This is a defect in the
model-selection *procedure*, not its execution, and is reported rather than acted
on: the pre-registered model remains primary.

### Block bootstrap

Conservation and RSA both lose autocorrelation along the sequence quickly, the
±2/√n band being first crossed at lag 2 for each. A moving-block bootstrap over
residue order therefore widens the interval only slightly: the widest block
length tried, 10 residues, gives an interval 0.2343 wide against 0.2120 for the
i.i.d. bootstrap, an increase of 10.5%, and **no interval at any block length
from 1 to 30 includes zero** (Figure 5b). The anti-conservatism warned about
above is real but modest. This bounds dependence along the **sequence** only:
phylogenetic non-independence among the 355 sequences is untouched, as is spatial
clustering, which would require inter-residue distances this study excludes. The
caveat is narrowed, not retired.

### Paired state comparison

Conserved-exposed membership is a paired binary variable on the same 209
residues, so the open-versus-closed contrast can be tested rather than described
twice. Sixteen residues leave the set on closure and one joins: McNemar exact
two-sided p = 2.7 × 10⁻⁴ (Figure 5c), so the **change in membership** is
decisive. The **difference in enrichment** is far weaker evidence — a log-odds
difference of 2.17, 95% paired-bootstrap interval [0.02, 3.90], barely excluding
zero because the four-residue closed set gives an imprecise odds ratio. Hence the
enrichment is called *not demonstrable* when closed rather than absent.

### Normalisation scale

Under the Miller (1987), Sander and Rost (1994) and Ahmad (2003) maximum-ASA
scales the correlation hardly moves (ρ from −0.515 to −0.509; Figure 5d). Class
boundaries shift slightly, so the buried-versus-exposed effect falls modestly
(δ 0.610 to 0.547) and the conserved-exposed set grows from 19 to 24, but the
enrichment holds under every scale (OR 15.97–20.00, all p = 0.0001).

<!-- ===================== CHAPTER BREAK ===================== -->

# Discussion & Future Research Proposal

## Summary of findings

Across 355 bacterial Adk orthologues mapped onto the open, apo structure of
*Escherichia coli* K-12 Adk, the 209 analysable residues show an inverse
association between conservation and relative solvent accessibility. It is
moderate in size, present in every domain without changing direction, reproduced
across all nineteen pre-registered sensitivity analyses, and undiminished by
removing the annotated residues altogether. Estimates and intervals are in the
Results and are not restated here.

Four features of that result shape the rest of this chapter. The NMP domain is
the one place where the estimate is imprecise rather than contrary, resting on
four buried residues against eighteen exposed: **inconclusive, not null**.
Nineteen residues are simultaneously highly conserved and exposed — the least
expected combination — and are strongly enriched for annotated function. That enrichment is conformation-dependent (it depends on which reference state is measured; see Interpretation and Limitations). And accessibility does not
account for conservation alone, the correlation vanishing within annotated
residues while remaining strong among unannotated ones.

Every estimate above is an association. Conservation alone is not evidence of
function, and no causal claim is made or implied.

## Interpretation

The central association is consistent with a long line of work showing that structural and functional constraint shapes site-specific evolutionary rates [@Franzosa2009Structural; @Yeh2013Site-Specific]. Its consistency across domains, sensitivity analyses and conformational states suggests a genuine feature of Adk sequence–structure evolution rather than an artefact of one alignment, tree or structure.

Three nuances qualify a simple "burial equals conservation" reading, and they share one structural explanation. First, **conformation matters**: the same residue can be buried when closed and exposed when open, so any reading of conservation in terms of accessibility must specify the reference state. Second, **functional annotation captures constraint that accessibility does not** — within annotated residues the correlation vanishes while remaining strong among unannotated ones, and the conserved-exposed residues, including four fully conserved arginines, are the clearest cases where accessibility fails to explain conservation. Third, **the reference state is not neutral**: H2 holds when open and is not demonstrable when closed, reframing it as a claim about the unliganded substrate cleft.

The common explanation is that in Adk the catalytic machinery is not a pocket within a static fold; it is assembled when the LID and NMP domains fold over the bound nucleotides and taken apart when they reopen [@Ojeda-May2021Dynamic; @Schrank2013Conformational]. The residues that build it — the P-loop glycines, the arginine cluster, the DGFPR-loop aspartate — line the two faces of a cleft that is solvent-exposed when open because nothing lies between them, and in contact with itself and the ligand when closed. A residue's RSA here therefore encodes the conformational state as much as its place in the fold, and the conserved-exposed class is better described as the lining of an open cleft than as conserved surface. That also makes the LID result intelligible: it contains both buried scaffold positions and exposed cleft-lining ones, giving the correlation a wide range of accessibility to work across [@Verma2022Insights].

A second point concerns what RSA can stand in for. Accessibility is a one-dimensional summary of a residue's structural environment, and the literature is unsettled on how much constraint it captures: packing density has been reported to outperform it substantially [@Yeh2013Site-Specific; @Yeh2014Local], while other analyses retain exposure as dominant with packing secondary [@Franzosa2009Structural; @Gong2009Structural]. This study was pre-registered to use accessibility alone and introduced no packing or contact metric, so it cannot adjudicate that disagreement. What it does show is that the part of the pattern RSA leaves unexplained is not scattered noise but concentrated in annotated, cleft-lining positions — where a packing account would face a related difficulty, those residues not being densely packed when open either. Separating structural from functional constraint needs the metrics this study excluded by design.

Finally, these statements should not be over-read. Every quantity here is an association measured on one enzyme family, one reference sequence and one structure per state. That conserved residues tend to be buried does not establish that burial constrains substitution; that conserved exposed residues carry annotation does not establish that function causes their conservation, not least because several annotations were drawn partly on the basis of conservation. The defensible reading is that conservation, accessibility and annotation are three partially overlapping descriptions of the same positions, no two of them redundant.

## Limitations

Several limitations qualify these conclusions and bound the claims that can
be drawn from them.

### Dependence of the functional-site result on the reference conformation

The clearest caveat concerns the second hypothesis, which holds in the open, apo reference state and is not demonstrable in the closed one. A post-hoc paired test separates the two claims that could be read into this (Results): the change in conserved-exposed *membership* between states is decisive, whereas the *difference in enrichment* is only marginally supported, the closed-state set being too small for a precise odds ratio.

The reason is structural. Of the 12 functional residues classed as conserved and exposed when open, 11 — the P-loop residues P9, G10, G12, G14 and T15, the arginines R36, R119, R156 and R167, L58 and D158 — become partially exposed or buried on closure, leaving only R88. These are substrate-cleft residues that the LID and NMP domains cover, consistent with the closure-coupled catalytic mechanism described for Adk [@Ojeda-May2021Dynamic; @Schrank2013Conformational].

A single static RSA value approximates a quantity that varies with conformational state [@Tien2013Maximum; @Rost1994Conservation]. H1 was not weakened in the same way, being stronger with closed-state RSA.

### Resolution of the conservation score

Posterior mean site rates under four gamma categories plus an invariant class are coarse: the 209 analysed residues take only 64 distinct values. The rank-based tests handle ties correctly, but the ties reduce resolution among the most conserved positions and make the highly conserved set sensitive to its threshold, a single value shared by 43 residues falling exactly on the cut-off. The enrichment does not depend on that choice, holding under both the stricter invariant-only and the broader top-tertile definitions, though individual residues near the threshold should not be over-interpreted. Site rates are also model-conditional; agreement between models was high (ρ ≥ 0.98), yet the scores remain estimates rather than measurements [@Ashkenazy2016]. A finer rate model was not pre-registered and the candidate set contained none; one fitted post-hoc (Results) fits substantially better and halves the tied fraction while leaving every conclusion intact. The pre-registered model remains the basis of every estimate above.

### Non-independence of residues

All tests treated residues as independent observations, and they are not: residues close in sequence or structure share structural environment, alignment quality and phylogenetic history [@Franzosa2009Structural; @Yeh2014Local], so the effective sample size is smaller than 209 and the reported p-values, FDR adjustments and intervals are approximate and probably optimistic. A post-hoc moving-block bootstrap over residue order (Results) widens the primary interval by at most 10.5% with no interval including zero, so the penalty from sequence-order dependence is small. That bounds one component only: phylogenetic non-independence among the sequences and spatial clustering in three dimensions remain unquantified, the latter requiring inter-residue distances this study excludes.

The first hypothesis does not rest on significance alone: the effect is large (ρ = −0.515; Cliff's δ = 0.610), stable to removing any single residue, and consistent across all nineteen sensitivity analyses. Smaller effects deserve more caution — the NMP-domain tests (n = 30), the characterised-mutation family (P9, G10 and K13; n = 3), and the enrichment of evidence-supported dynamics residues, which appeared only as a sensitivity analysis.

### Further limitations

- **The dynamics set is domain membership, not dynamics.** Its 68 members are exactly the 30 NMP and 38 LID residues, and 57 carry no residue-level evidence tier. The dynamics limb of H2 is therefore a domain-location contrast and is reported as one; its null result carries no implication about conformational dynamics in Adk. The 11 evidence-tiered residues appear only as an exploratory sensitivity analysis.
- **Interaction surfaces and hinges could not be evaluated:** there were no interface annotations and the hinge calls are unverified.
- **The functional-site comparison is partly circular.** Some annotated motifs, notably the P-loop and the DGFPR loop, were originally identified because they are conserved [@Capra2007].
- **A single reference structure.** RSA was computed on chain A of 4AKE as an isolated monomer. The author-assigned assembly of 4AKE is a C2 homodimer whereas 1AKE is monomeric; the monomeric choice gave comparability between states but left oligomer interfaces unassessed, and because the crystallographic partner covers part of the open cleft the choice is consequential for H2 rather than incidental.
- **Sampling.** The sample is restricted to reviewed bacterial entries, cluster representatives are not phylogenetically independent, and the analysis is anchored on one reference sequence and one structure per state, so conclusions apply to bacterial Adk in *E. coli* K-12 numbering.
- **The study is observational.** It establishes associations between conservation, accessibility and existing annotation; it does not show that accessibility causes conservation, or that any conserved residue is functionally essential [@Capra2007; @MacGowan2024A].

## Future research proposal

The work reported here leaves three kinds of question open: those that can be
settled inside the present dataset, those that need new structural or sequence
data, and those that need experiment. They are set out in that order, each with
the reason it matters, what it would take, and what result would count as
informative.

### Short term (within the current project)

1. **Complete the independent review of the executed analysis.** The design
   review returned a verdict of approved with actions before the analyses were
   run, but no review has yet covered the analyses as executed. This is the
   cheapest remaining safeguard and the one on which external reporting should
   depend: a reviewer working from the frozen result tables and run records can
   confirm that the reported estimates follow from the recorded inputs without
   re-running anything. It should precede, not follow, any dissemination.

2. **Rebuild the dynamics annotation independently.** The single clearest
   weakness in the present design is that the dynamics set is domain membership
   wearing another name, and that the one result suggesting otherwise — the
   enrichment of evidence-tiered dynamics residues — is a lone unadjusted
   sensitivity check. The remedy is not a better statistic but a better
   variable: a dynamics set rebuilt from NMR relaxation, hydrogen-exchange or
   mutational data by someone working blind to the conservation scores and to
   the current annotation. If a genuinely residue-level set reproduced the
   enrichment, the dynamics limb of H2 would become a real test rather than a
   domain contrast; if it did not, the present null would be properly
   interpretable instead of merely uninformative.

3. **Pre-register a candidate set that includes free-rate models.** The post-hoc
   work showed that ModelFinder was never offered a free-rate model, and that
   one of them fits this alignment substantially better than the selected model
   while roughly halving the score ties. That is a defect in the selection
   procedure rather than its execution, and it is cheap to avoid: a future
   pre-registration should specify a candidate set spanning both rate-
   heterogeneity families, and should state in advance how ties at a percentile
   threshold will be handled. Had that been done here, the highly conserved set
   would not have depended on 43 residues sharing one score.

4. **Extend the pre-registered sensitivity grid.** Three additional
   normalisation scales have already been checked post-hoc and changed nothing.
   A fuller grid of gap thresholds, and a sensitivity analysis over the
   percentile defining high conservation, would establish whether any reported
   boundary is load-bearing. These are inexpensive and would be better placed
   inside a pre-registration than added afterwards.

5. **Report the enrichment factor alongside every odds ratio.** The present
   analysis reports both, but the distinction became clear only after an earlier
   draft described an odds ratio in the language of a fold change. Any
   continuation should fix the reporting convention in advance — which quantity
   is primary, which is contextual, and what proportions underlie both — because
   the two diverge most precisely where the result is most striking, and a
   reader given only the larger number will overstate the effect.

### Medium term (new data, same design)

1. **Multiple open and closed structure pairs.** Every conformational claim here
   rests on one pair, 4AKE and 1AKE. Replicating the analysis across further Adk
   structures — other species, other ligand states, NMR or cryo-EM ensembles
   where available — would test whether the two central conformational findings
   generalise: that the open state understates the conservation–accessibility
   association, and that conserved-exposed residues are cleft lining rather than
   surface. A larger closed-state set would also make the difference in
   enrichment between states estimable, which the present four-residue set does
   not permit.

2. **Ensemble-averaged accessibility.** A single crystal structure gives one
   realisation of a quantity that fluctuates. Replacing static RSA with
   accessibility averaged over a conformational ensemble would test whether the
   association reported here survives when exposure is treated as a
   distribution. This matters most for the LID, where the association is
   strongest and where flexibility is functionally important. It falls outside
   the present scope, which excludes molecular dynamics, and so belongs to a
   differently pre-registered study.

3. **Phylogenetically informed resampling.** The block bootstrap run here bounds
   dependence along the sequence and finds it small. It does not touch
   dependence among the 355 sequences, which share ancestry, nor clustering in
   three dimensions. Resampling schemes that respect the tree, or that
   block on spatial proximity, would give calibrated intervals rather than the
   heuristic ordering the present p-values provide. The spatial version requires
   inter-residue distances and therefore a wider scope than this study adopted.

4. **Broader taxonomic sampling.** Extending beyond reviewed bacterial entries
   to archaeal and eukaryotic orthologues — or deliberately excluding them and
   justifying the restriction — would show whether the relationship is a feature
   of bacterial Adk or of the fold.

### Long term (beyond association)

1. **Experimental validation of the conserved-exposed set.** The clearest
   prediction this study generates is that the conserved, exposed, cleft-lining
   residues — the four invariant arginines R88, R119, R156 and R167 above all —
   are more mutationally sensitive than conserved buried residues matched for
   conservation. Site-directed mutagenesis with activity assays would test it
   directly. Q28 and D61, conserved and exposed but carrying no annotation, are
   the most interesting cases precisely because the present data offer no
   explanation for their conservation.

2. **Partitioning structural against functional constraint.** This study was
   designed to measure accessibility alone and therefore cannot separate burial
   from packing, nor structural constraint from functional constraint. A study
   admitting packing density, contact number and annotation together could
   partition the variance in site rates among them. The descriptive H3 result —
   that accessibility explains much less among annotated residues than among
   unannotated ones — is what motivates that design, and is the clearest
   quantitative handle this thesis offers on where such a model would pay off.

3. **Other conformational-change enzymes.** Applying the same pipeline to other
   enzymes with large domain motions would show whether the Adk pattern — a
   stronger association in the closed state, and conserved-exposed residues that
   are cleft lining — is general to nucleotide-dependent enzymes with mobile
   lids, or specific to this family. The prediction is directional and therefore
   falsifiable: if the pattern reflects cleft geometry rather than anything
   peculiar to Adk, any enzyme whose active site is assembled by domain closure
   should show the same inversion between states, and an enzyme whose active
   site is a fixed pocket should not.

Taken together, these three horizons describe a progression rather than a list.
The short-term items make the present result defensible, the medium-term items
establish whether it generalises, and the long-term items ask whether the
association reflects anything causal. Only the last can answer the question the
Introduction posed — why a residue is conserved — and none of the earlier steps
can be skipped on the way to it.

## Conclusion

In short, conservation and solvent accessibility are inversely associated in bacterial Adk and functional annotation adds information beyond accessibility; the association is robust but conformation-dependent, and NMP is imprecise rather than null. These are associations, not causes, bounded by residue non-independence, score ties, a single monomeric reference structure and partial circularity (see Limitations), and should not be generalised beyond this dataset.

<!-- ===================== CHAPTER BREAK ===================== -->

<!-- Section 7: References, between the Discussion and the Appendices.
     Bibliography source embedded verbatim (BibTeX) in the raw-LaTeX block below;
     raw filecontents + \nocite{*} + \bibliography produce the list on conversion.
     The same file is bundled in appendix/references.bib; no key is typed by hand. -->

# References

<!-- Bibliography source embedded verbatim from literature/review/references.bib;
     BibTeX format preserved; nothing omitted. Rendered as a proper reference
     section by LaTeX + BibTeX on conversion. The same file is also bundled in appendix/. -->

```{=latex}
\begin{filecontents*}[overwrite]{references.bib}
% Bibliography. Keys follow the AuthorYear convention.

@article{Adkar2017Optimization,
  title   = {Optimization of lag phase shapes the evolution of a bacterial enzyme},
  author  = {Adkar, Bharat V. and Manhart, Michael and Bhattacharyya, Sanchari and Tian, Jian and Musharbash, Michael and Shakhnovich, Eugene I.},
  journal = {Nature Ecology \& Evolution},
  year    = {2017},
  month   = {apr},
  volume  = {1},
  number  = {6},
  pages   = {0149},
  doi     = {10.1038/s41559-017-0149},
  pmid    = {28812634},
  pmcid   = {PMC5640271},
  note    = {Article number 0149; Crossref reports no page range}
}

@article{Adkar2019Substrate,
  author  = {Adkar, Bharat V. and Bhattacharyya, Sanchari and Gilson, Amy I. and Zhang, Wenli and Shakhnovich, Eugene I.},
  title   = {Substrate inhibition imposes fitness penalty at high protein stability},
  journal = {Proceedings of the National Academy of Sciences},
  year    = {2019},
  volume  = {116},
  number  = {23},
  pages   = {11265--11274},
  doi     = {10.1073/pnas.1821447116}
}

@article{Ashkenazy2010,
  title   = {{ConSurf 2010}: calculating evolutionary conservation in sequence and structure of proteins and nucleic acids},
  author  = {Ashkenazy, H. and Erez, E. and Martz, E. and Pupko, T. and Ben-Tal, N.},
  journal = {Nucleic Acids Research},
  year    = {2010},
  month   = {may},
  volume  = {38},
  number  = {suppl\_2},
  pages   = {W529--W533},
  doi     = {10.1093/nar/gkq399}
}

@article{Ashkenazy2016,
  title   = {{ConSurf 2016}: an improved methodology to estimate and visualize evolutionary conservation in macromolecules},
  author  = {Ashkenazy, Haim and Abadi, Shiran and Martz, Eric and Chay, Ofer and Mayrose, Itay and Pupko, Tal and Ben-Tal, Nir},
  journal = {Nucleic Acids Research},
  year    = {2016},
  month   = {may},
  volume  = {44},
  number  = {W1},
  pages   = {W344--W350},
  doi     = {10.1093/nar/gkw408}
}

@article{Bae2004Structures,
  title   = {Structures and Analysis of Highly Homologous Psychrophilic, Mesophilic, and Thermophilic Adenylate Kinases},
  author  = {Bae, Euiyoung and Phillips, George N.},
  journal = {Journal of Biological Chemistry},
  year    = {2004},
  volume  = {279},
  pages   = {28202--28208},
  doi     = {10.1074/jbc.m401865200}
}

@article{Bloom2014Experimentally,
  author  = {Bloom, Jesse D.},
  title   = {An Experimentally Determined Evolutionary Model Dramatically Improves Phylogenetic Fit},
  journal = {Molecular Biology and Evolution},
  year    = {2014},
  volume  = {31},
  number  = {8},
  pages   = {1956--1978},
  doi     = {10.1093/molbev/msu173}
}

@article{Brokaw2010,
  title   = {On the Roles of Substrate Binding and Hinge Unfolding in Conformational Changes of Adenylate Kinase},
  author  = {Brokaw, Jason B. and Chu, Jhih-Wei},
  journal = {Biophysical Journal},
  year    = {2010},
  volume  = {99},
  number  = {10},
  pages   = {3420--3429},
  doi     = {10.1016/j.bpj.2010.09.040},
  pmid    = {21081091},
  pmcid   = {PMC2980752}
}

@article{Buchko2010Structural,
  title   = {Structural characterization of {Burkholderia pseudomallei} adenylate kinase ({Adk}): Profound asymmetry in the crystal structure of the {open} state},
  author  = {Buchko, Garry W. and Robinson, Howard and Abendroth, Jan and Staker, Bart L. and Myler, Peter J.},
  journal = {Biochemical and Biophysical Research Communications},
  year    = {2010},
  volume  = {394},
  number  = {4},
  pages   = {1012--1017},
  doi     = {10.1016/j.bbrc.2010.03.112}
}

@article{Capra2007,
  title   = {Predicting functionally important residues from sequence conservation},
  author  = {Capra, John A. and Singh, Mona},
  journal = {Bioinformatics},
  year    = {2007},
  month   = {may},
  volume  = {23},
  number  = {15},
  pages   = {1875--1882},
  doi     = {10.1093/bioinformatics/btm270}
}

@article{Chaurasia2022The,
  title   = {The Structural Determinants of Intra-Protein Compensatory Substitutions},
  author  = {Chaurasia, Shilpi and Dutheil, Julien Yann},
  journal = {Molecular Biology and Evolution},
  year    = {2022},
  volume  = {39},
  pages   = {msac063},
  doi     = {10.1093/molbev/msac063}
}

@article{Chorin2019,
  title   = {{ConSurf-DB}: An accessible repository for the evolutionary conservation patterns of the majority of {PDB} proteins},
  author  = {Ben Chorin, Adi and Masrati, Gal and Kessel, Amit and Narunsky, Aya and Sprinzak, Josef and Lahav, Shlomtzion and Ashkenazy, Haim and Ben-Tal, Nir},
  journal = {Protein Science},
  year    = {2019},
  month   = {nov},
  volume  = {29},
  number  = {1},
  pages   = {258--267},
  doi     = {10.1002/pro.3779},
  note    = {Print issue dated 2020; Crossref deposit date 2019}
}

@article{Cock2009Biopython,
  title={Biopython: freely available {Python} tools for computational molecular biology and bioinformatics},
  author={Cock, Peter J. A. and Antao, Tiago and Chang, Jeffrey T. and Chapman, Brad A. and Cox, Cymon J. and Dalke, Andrew and Friedberg, Iddo and Hamelryck, Thomas and Kauff, Frank and Wilczynski, Bartek and de Hoon, Michiel J. L.},
  journal={Bioinformatics}, year={2009}, volume={25}, number={11}, pages={1422--1423}
}

% 1AKE / 1ANK structure papers + Schrank key normalization.

@article{Dulko-Smith2023Mechanistic,
  title   = {Mechanistic Basis for a Connection between the Catalytic Step and Slow Opening Dynamics of Adenylate Kinase},
  author  = {Dulko-Smith, Beata and Ojeda-May, Pedro and {\AA}d{\'e}n, J{\"o}rgen and Wolf-Watz, Magnus and Nam, Kwangho},
  journal = {Journal of Chemical Information and Modeling},
  year    = {2023},
  volume  = {63},
  pages   = {1556--1569},
  doi     = {10.1021/acs.jcim.2c01629}
}

@article{Franzosa2009Structural,
  title   = {Structural Determinants of Protein Evolution Are Context-Sensitive at the Residue Level},
  author  = {Franzosa, Eric A. and Xia, Yu},
  journal = {Molecular Biology and Evolution},
  year    = {2009},
  volume  = {26},
  pages   = {2387--2395},
  doi     = {10.1093/molbev/msp146}
}

@article{Fu2012CDHIT,
  title={{CD-HIT}: accelerated for clustering the next-generation sequencing data},
  author={Fu, Limin and Niu, Beifang and Zhu, Zhengwei and Wu, Sitao and Li, Weizhong},
  journal={Bioinformatics}, year={2012}, volume={28}, number={23}, pages={3150--3152}
}

@article{Goldenberg2008,
  title   = {The {ConSurf-DB}: pre-calculated evolutionary conservation profiles of protein structures},
  author  = {Goldenberg, Ofir and Erez, Elana and Nimrod, Guy and Ben-Tal, Nir},
  journal = {Nucleic Acids Research},
  year    = {2008},
  month   = {oct},
  volume  = {37},
  number  = {Database},
  pages   = {D323--D327},
  doi     = {10.1093/nar/gkn822},
  note    = {Database issue dated 2009; Crossref deposit date 2008}
}

@article{Gong2009Structural,
  title   = {Structural and functional restraints in the evolution of protein families and superfamilies},
  author  = {Gong, Sungsam and Worth, Catherine L. and Bickerton, G. Richard and Lee, Semin and Tanramluk, Duangrudee and Blundell, Tom L.},
  journal = {Biochemical Society Transactions},
  year    = {2009},
  volume  = {37},
  pages   = {727--733},
  doi     = {10.1042/bst0370727}
}

@article{Gowder2014Prediction,
  title   = {Prediction and Analysis of Surface Hydrophobic Residues in Tertiary Structure of Proteins},
  author  = {Gowder, Shambhu Malleshappa and Chatterjee, Jhinuk and Chaudhuri, Tanusree and Paul, Kusum},
  journal = {The Scientific World Journal},
  year    = {2014},
  volume  = {2014},
  pages   = {1--7},
  doi     = {10.1155/2014/971258}
}

@article{Harris2020NumPy,
  title={Array programming with {NumPy}}, author={Harris, Charles R. and others},
  journal={Nature}, year={2020}, volume={585}, pages={357--362}
}

@article{Hilser2025Statistical,
  title   = {Statistical Thermodynamics of the Protein Ensemble: Mediating Function and Evolution},
  author  = {Hilser, Vincent J. and Wrabl, James O. and Millard, Claire E and Schmitz, Anna and Brantley, Sarah J. and Pearce, Marie and Rehfus, Joe and Russo, Miranda M. and Voortman-Sheetz, Keila},
  journal = {Annual Review of Biophysics},
  year    = {2025},
  volume  = {54},
  pages   = {227--247},
  doi     = {10.1146/annurev-biophys-061824-104900}
}

@article{Hunter2007Matplotlib,
  title={Matplotlib: a 2D graphics environment}, author={Hunter, John D.},
  journal={Computing in Science \& Engineering}, year={2007}, volume={9}, number={3}, pages={90--95}
}

@article{Kabsch1983DSSP,
  title={Dictionary of protein secondary structure: pattern recognition of hydrogen-bonded and geometrical features},
  author={Kabsch, Wolfgang and Sander, Christian},
  journal={Biopolymers}, year={1983}, volume={22}, number={12}, pages={2577--2637}
}

@article{Katoh2013MAFFT,
  title={{MAFFT} multiple sequence alignment software version 7: improvements in performance and usability},
  author={Katoh, Kazutaka and Standley, Daron M.},
  journal={Molecular Biology and Evolution}, year={2013}, volume={30}, number={4}, pages={772--780}
}

@article{Kern1994Nucleotide,
  title   = {Nucleotide-binding properties of adenylate kinase from {Escherichia coli}: a molecular dynamics study in aqueous and vacuum environments},
  author  = {Kern, P. and Brunne, R. M. and Folkers, G.},
  journal = {Journal of Computer-Aided Molecular Design},
  year    = {1994},
  volume  = {8},
  number  = {4},
  pages   = {367--388},
  month   = {aug},
  doi     = {10.1007/BF00125373}
}

@article{Kontopoulos2025Changes,
  title   = {Changes in flexibility but not in compactness underlie the thermal adaptation of prokaryotic adenylate kinases},
  author  = {Kontopoulos, Dimitrios-Georgios and Patmanidis, Ilias and Barraclough, Timothy G. and Pawar, Samraat},
  journal = {Evolution Letters},
  year    = {2025},
  volume  = {9},
  number  = {5},
  pages   = {598--609},
  doi     = {10.1093/evlett/qraf026},
  note    = {Preprint version: bioRxiv doi 10.1101/2024.09.04.611173}
}

@article{Koonin2010Constraints,
  author  = {Koonin, Eugene V. and Wolf, Yuri I.},
  title   = {Constraints and plasticity in genome and molecular-phenome evolution},
  journal = {Nature Reviews Genetics},
  year    = {2010},
  volume  = {11},
  number  = {7},
  pages   = {487--498},
  doi     = {10.1038/nrg2810}
}

@article{Krishnamurthy2004Associative,
  title   = {Associative mechanism for phosphoryl transfer: A molecular dynamics simulation of {Escherichia coli} adenylate kinase complexed with its substrates},
  author  = {Krishnamurthy, Harini and Lou, Hongfeng and Kimple, Adam J. and Vieille, Claire and Cukier, Robert I.},
  journal = {Proteins: Structure, Function, and Bioinformatics},
  year    = {2004},
  volume  = {58},
  pages   = {88--100},
  doi     = {10.1002/prot.20301}
}

@article{Landau2005,
  title   = {{ConSurf 2005}: the projection of evolutionary conservation scores of residues on protein structures},
  author  = {Landau, M. and Mayrose, I. and Rosenberg, Y. and Glaser, F. and Martz, E. and Pupko, T. and Ben-Tal, N.},
  journal = {Nucleic Acids Research},
  year    = {2005},
  month   = {jun},
  volume  = {33},
  number  = {suppl\_2},
  pages   = {W299--W302},
  doi     = {10.1093/nar/gki370}
}

@article{Lee2026NMR-driven,
  title   = {{NMR}-driven insights into the evolutionary adaptation and dynamic regulation of {Mycobacterium tuberculosis} adenylate kinase: The critical role of glycine-mediated flexibility},
  author  = {Lee, Chae Yeong and Lee, Woo Cheol and Chae, Kyusung and Kim, Eunhee and Hwang, Eunha and Kim, Yangmee},
  journal = {Biochemical and Biophysical Research Communications},
  year    = {2026},
  volume  = {804},
  pages   = {153357},
  doi     = {10.1016/j.bbrc.2026.153357}
}

@article{Li2006CDHIT,
  title={{CD-HIT}: a fast program for clustering and comparing large sets of protein or nucleotide sequences},
  author={Li, Weizhong and Godzik, Adam},
  journal={Bioinformatics}, year={2006}, volume={22}, number={13}, pages={1658--1659}
}

@article{Liu2006Folding,
  title   = {A new method for quantifying residue conservation and its applications to the protein folding nucleus},
  author  = {Liu, Xinsheng and Li, Jing and Guo, Wanlin and Wang, Wei},
  journal = {Biochemical and Biophysical Research Communications},
  year    = {2006},
  month   = {nov},
  volume  = {351},
  number  = {4},
  pages   = {1031--1036},
  doi     = {10.1016/j.bbrc.2006.10.157}
}

@article{MacGowan2024A,
  title   = {A unified analysis of evolutionary and population constraint in protein domains highlights structural features and pathogenic sites},
  author  = {MacGowan, Stuart A. and Madeira, F{\'a}bio and Britto-Borges, Thiago and Barton, Geoffrey J.},
  journal = {Communications Biology},
  year    = {2024},
  volume  = {7},
  pages   = {447},
  doi     = {10.1038/s42003-024-06117-5}
}

@article{Mattsson2025Exploring,
  title   = {Exploring Helical Fraying Linked to Dynamics and Catalysis in Adenylate Kinase},
  author  = {Mattsson, Jonna and Phoeurk, Chanrith and Schierholz, L{\'e}on and Ul Mushtaq, Ameeq and Rodriguez Buitrago, Jhon Alexander and Rogne, Per and Sauer-Eriksson, A.E. and Wolf-Watz, Magnus},
  journal = {Biochemistry},
  year    = {2025},
  volume  = {64},
  pages   = {4281--4295},
  doi     = {10.1021/acs.biochem.5c00306}
}

@inproceedings{McKinney2010pandas,
  author    = {McKinney, Wes},
  title     = {Data Structures for Statistical Computing in {Python}},
  booktitle = {Proceedings of the 9th Python in Science Conference},
  year      = {2010},
  pages     = {56--61},
  doi       = {10.25080/Majora-92bf1922-00a},
}

@article{Mitternacht2016FreeSASA,
  title={{FreeSASA}: an open source {C} library for solvent accessible surface area calculations},
  author={Mitternacht, Simon},
  journal={Journal of Open Source Software}, year={2016}, volume={1}, number={5}
}

@article{Moon2014Integrated,
  title   = {An integrated approach for thermal stabilization of a mesophilic adenylate kinase},
  author  = {Moon, S. and Jung, D. and Phillips, G. N. and Bae, E.},
  journal = {Proteins},
  year    = {2014},
  volume  = {82},
  number  = {9},
  pages   = {1947--1959},
  month   = {sep},
  doi     = {10.1002/prot.24549}
}

@article{Moon2019Structural,
  title   = {Structural and mutational analyses of psychrophilic and mesophilic adenylate kinases highlight the role of hydrophobic interactions in protein thermal stability},
  author  = {Moon, S. and Kim, J. and Koo, J. and Bae, E.},
  journal = {Structural Dynamics},
  year    = {2019},
  volume  = {6},
  number  = {2},
  pages   = {024702},
  month   = {mar},
  doi     = {10.1063/1.5089707}
}

@article{Moutinho2019The,
  title   = {The Impact of Protein Architecture on Adaptive Evolution},
  author  = {Moutinho, Ana Filipa and Giersdorf, Fernanda and Dutheil, Julien Yann},
  journal = {Molecular Biology and Evolution},
  year    = {2019},
  volume  = {36},
  pages   = {2013--2028},
  doi     = {10.1093/molbev/msz134}
}

@article{Mueller1992Ap5A,
  title={Structure of the complex between adenylate kinase from {Escherichia coli} and the inhibitor {Ap5A} refined at 1.9-{A} resolution. A model for a catalytic transition state},
  author={Müller, Claus W. and Schulz, Georg E.},
  journal={Journal of Molecular Biology}, year={1992}, volume={224}, number={1}, pages={159--177},
  doi={10.1016/0022-2836(92)90582-5}, note={PubMed 1548697; PDB 1AKE}
}

@article{Muir2025Evolutionary-scale,
  title   = {Evolutionary-scale enzymology enables exploration of a rugged catalytic landscape},
  author  = {Muir, Duncan F. and Asper, Garrison P. R. and Notin, Pascal and Posner, Jacob A. and Marks, Debora S. and Keiser, Michael J. and Pinney, Margaux M.},
  journal = {Science},
  year    = {2025},
  volume  = {388},
  pages   = {eadu1058},
  doi     = {10.1126/science.adu1058}
}

@article{Nguyen2015IQTREE,
  title={{IQ-TREE}: a fast and effective stochastic algorithm for estimating maximum-likelihood phylogenies},
  author={Nguyen, Lam-Tung and Schmidt, Heiko A. and von Haeseler, Arndt and Minh, Bui Quang},
  journal={Molecular Biology and Evolution}, year={2015}, volume={32}, number={1}, pages={268--274}
}

@article{Ojeda-May2021Dynamic,
  title   = {Dynamic Connection between Enzymatic Catalysis and Collective Protein Motions},
  author  = {Ojeda-May, Pedro and Ul Mushtaq, Ameeq and Rogne, Per and Verma, Apoorva and Ovchinnikov, Victor and Grundstr{\"o}m, Christin and Dulko-Smith, Beata and Sauer, Uwe H. and Wolf-Watz, Magnus and Nam, Kwangho},
  journal = {Biochemistry},
  year    = {2021},
  volume  = {60},
  pages   = {2246--2258},
  doi     = {10.1021/acs.biochem.1c00221}
}

@article{Pei2001,
  author  = {Pei, J. and Grishin, N.},
  title   = {{AL2CO}: calculation of positional conservation in a protein sequence alignment},
  journal = {Bioinformatics},
  year    = {2001},
  month   = {aug},
  volume  = {17},
  number  = {8},
  pages   = {700--712},
  doi     = {10.1093/bioinformatics/17.8.700}
}

@article{Peterson2009,
  author  = {Peterson, E. L. and Kondev, Jan{\'e} and Theriot, Julie A. and Phillips, Rob},
  title   = {Reduced amino acid alphabets exhibit an improved sensitivity and selectivity in fold assignment},
  journal = {Bioinformatics},
  year    = {2009},
  volume  = {25},
  number  = {11},
  pages   = {1356--1362},
  doi     = {10.1093/bioinformatics/btp164},
  pmid    = {19351620},
  pmcid   = {PMC2732308}
}

@article{Rose1991Structural,
  title   = {Structural and functional consequences of amino acid substitutions in the second conserved loop of {Escherichia coli} adenylate kinase},
  author  = {Rose, Thierry and Glaser, Philippe and Surewicz, Witold K. and Mantsch, Henry Horst and Reinstein, Jochen and Le Blay, K. and Gilles, Anne-Marie and B{\^a}rzu, Octavian},
  journal = {Journal of Biological Chemistry},
  year    = {1991},
  volume  = {266},
  pages   = {23654--23659},
  doi     = {10.1016/s0021-9258(18)54334-9}
}

@article{Rost1994Conservation,
  title   = {Conservation and prediction of solvent accessibility in protein families},
  author  = {Rost, Burkhard and Sander, Chris},
  journal = {Proteins: Structure, Function, and Bioinformatics},
  year    = {1994},
  volume  = {20},
  pages   = {216--226},
  doi     = {10.1002/prot.340200303}
}

@article{Saavedra2018Dynamic,
  title   = {Dynamic allostery can drive cold adaptation in enzymes},
  author  = {Saavedra, Harry G. and Wrabl, James O. and Anderson, Jeremy A. and Li, Jing and Hilser, Vincent J.},
  journal = {Nature},
  year    = {2018},
  volume  = {558},
  pages   = {324--328},
  doi     = {10.1038/s41586-018-0183-2}
}

@article{Scherrer2012Modeling,
  title   = {Modeling coding-sequence evolution within the context of residue solvent accessibility},
  author  = {Scherrer, Michael P and Meyer, Austin G. and Wilke, Claus O.},
  journal = {BMC Evolutionary Biology},
  year    = {2012},
  volume  = {12},
  pages   = {179},
  doi     = {10.1186/1471-2148-12-179}
}

@article{Schrank2009Rational,
  title   = {Rational modulation of conformational fluctuations in adenylate kinase reveals a local unfolding mechanism for allostery and functional adaptation in proteins},
  author  = {Schrank, T. P. and Bolen, D. W. and Hilser, V. J.},
  journal = {Proceedings of the National Academy of Sciences of the United States of America},
  year    = {2009},
  volume  = {106},
  number  = {40},
  pages   = {16984--16989},
  month   = {oct},
  doi     = {10.1073/PNAS.0906510106}
}

@article{Schrank2011Strategies,
  title   = {Strategies for the Thermodynamic Characterization of Linked Binding/Local Folding Reactions Within the Native State},
  author  = {Schrank, Travis Parke and Elam, W. Austin and Li, Jing and Hilser, Vincent J.},
  journal = {Methods in Enzymology},
  year    = {2011},
  volume  = {492},
  pages   = {253--282},
  doi     = {10.1016/b978-0-12-381268-1.00020-3}
}

@article{Schrank2013Conformational,
  title   = {Conformational Heterogeneity Within the {LID} Domain Mediates Substrate Binding to {Escherichia coli} Adenylate Kinase: Function Follows Fluctuations},
  author  = {Schrank, Travis Parke and Wrabl, James O. and Hilser, Vincent J.},
  journal = {Topics in current chemistry},
  year    = {2013},
  volume  = {337},
  pages   = {95--121},
  doi     = {10.1007/128_2012_410}
}

% Bibliographic correction: the source file listed journal "FEBS Journal" and
% DOI 10.1111/J.1432-1033.1995.0405E.X. Verification of the primary citation
% (PubMed 7635152 / PDB 3AKY) confirms "European Journal of Biochemistry"
% 231(2):405-413 and DOI 10.1111/j.1432-1033.1995.tb20713.x.

@inproceedings{Seabold2010Statsmodels,
  author    = {Seabold, Skipper and Perktold, Josef},
  title     = {Statsmodels: Econometric and Statistical Modeling with {Python}},
  booktitle = {Proceedings of the 9th Python in Science Conference},
  year      = {2010},
  pages     = {92--96},
  doi       = {10.25080/Majora-92bf1922-011},
}

@article{Spuergin1995Stability,
  title   = {Stability, Activity and Structure of Adenylate Kinase Mutants},
  author  = {Spuergin, P. and Abele, U. and Schulz, G. E.},
  journal = {European Journal of Biochemistry},
  year    = {1995},
  volume  = {231},
  number  = {2},
  pages   = {405--413},
  month   = {jul},
  doi     = {10.1111/j.1432-1033.1995.tb20713.x}
}

@article{Tien2013Maximum,
  title   = {Maximum Allowed Solvent Accessibilites of Residues in Proteins},
  author  = {Tien, Matthew Z. and Meyer, Austin G. and Sydykova, Dariya K. and Spielman, Stephanie J. and Wilke, Claus O.},
  journal = {PLoS ONE},
  year    = {2013},
  volume  = {8},
  pages   = {e80635},
  doi     = {10.1371/journal.pone.0080635}
}

@article{Touw2015DSSP,
  author  = {Touw, Wouter G. and Baakman, Coos and Black, Jon and
             te Beek, Tim A. H. and Krieger, E. and Joosten, Robbie P. and
             Vriend, Gert},
  title   = {A series of {PDB}-related databanks for everyday needs},
  journal = {Nucleic Acids Research},
  year    = {2015},
  volume  = {43},
  number  = {D1},
  pages   = {D364--D368},
  doi     = {10.1093/nar/gku1028},
  note    = {Crossref issued date 2014 (advance access); volume 43(D1) is the 2015 Database issue}
}

@article{Tsishyn2025Residue,
  title   = {Residue conservation and solvent accessibility are (almost) all you need for predicting mutational effects in proteins},
  author  = {Tsishyn, Matsvei and Hermans, Pauline and Rooman, Marianne J. and Pucci, Fabrizio},
  journal = {Bioinformatics},
  year    = {2025},
  volume  = {41},
  pages   = {btaf322},
  doi     = {10.1093/bioinformatics/btaf322}
}

@article{Verma2022Insights,
  title   = {Insights into the evolution of enzymatic specificity and catalysis: From {Asgard} archaea to human adenylate kinases},
  author  = {Verma, Apoorva and {\AA}berg-Zingmark, Emma and Sparrman, Tobias and Ul Mushtaq, Ameeq and Rogne, Per and Grundstr{\"o}m, Christin and Berntsson, Ronnie P.-A. and Sauer, Uwe H. and Backman, Lars and Nam, Kwangho and Sauer-Eriksson, A.E. and Wolf-Watz, Magnus},
  journal = {Science Advances},
  year    = {2022},
  volume  = {8},
  pages   = {eabm4089},
  doi     = {10.1126/sciadv.abm4089}
}

@article{Virtanen2020SciPy,
  title={{SciPy} 1.0: fundamental algorithms for scientific computing in {Python}}, author={Virtanen, Paul and others},
  journal={Nature Methods}, year={2020}, volume={17}, pages={261--272}
}

@article{Wong2026IQTREE3,
  title   = {{IQ-TREE 3}: phylogenomic inference software using complex evolutionary models},
  author  = {Wong, Thomas K. F. and Ly-Trong, Nhan and Ren, Huaiyan and Demotte, Piyumal and Ba{\~n}os, Hector and Roger, Andrew J. and Susko, Edward and Bielow, Chris and De Maio, Nicola and Goldman, Nick and Hahn, Matthew W. and dos Reis, Mario and Vinh, Le Sy and Huttley, Gavin and Lanfear, Robert and Minh, Bui Quang},
  journal = {Molecular Biology and Evolution},
  year    = {2026},
  volume  = {43},
  number  = {5},
  pages   = {msag117},
  doi     = {10.1093/molbev/msag117}
}

@article{Yeh2013Site-Specific,
  title   = {Site-Specific Structural Constraints on Protein Sequence Evolutionary Divergence: Local Packing Density versus Solvent Exposure},
  author  = {Yeh, So-Wei and Liu, Jen-Wei and Yu, Sung-Huan and Shih, Chien-Hua and Hwang, Jenn-Kang and Echave, Juli{\'a}n},
  journal = {Molecular Biology and Evolution},
  year    = {2013},
  volume  = {31},
  pages   = {135--139},
  doi     = {10.1093/molbev/mst178}
}

@article{Yeh2014Local,
  title   = {Local Packing Density Is the Main Structural Determinant of the Rate of Protein Sequence Evolution at Site Level},
  author  = {Yeh, So-Wei and Huang, Tsun-Tsao and Liu, Jen-Wei and Yu, Sung-Huan and Shih, Chien-Hua and Hwang, Jenn-Kang and Echave, Juli{\'a}n},
  journal = {BioMed Research International},
  year    = {2014},
  volume  = {2014},
  pages   = {1--10},
  doi     = {10.1155/2014/572409}
}

@article{Zhang2015Determinants,
  author  = {Zhang, Jianzhi and Yang, Jian-Rong},
  title   = {Determinants of the rate of protein sequence evolution},
  journal = {Nature Reviews Genetics},
  year    = {2015},
  volume  = {16},
  number  = {7},
  pages   = {409--420},
  doi     = {10.1038/nrg3950}
}

@article{Edgar2022MUSCLE5,
  author  = {Edgar, Robert C.},
  title   = {Muscle5: High-accuracy alignment ensembles enable unbiased assessments of sequence homology and phylogeny},
  journal = {Nature Communications},
  year    = {2022},
  volume  = {13},
  pages   = {6968},
  doi     = {10.1038/s41467-022-34630-w}
}

@article{Kalyaanamoorthy2017ModelFinder,
  title   = {{ModelFinder}: fast model selection for accurate phylogenetic estimates},
  author  = {Kalyaanamoorthy, Subha and Minh, Bui Quang and Wong, Thomas K. F. and von Haeseler, Arndt and Jermiin, Lars S.},
  journal = {Nature Methods},
  year    = {2017},
  volume  = {14},
  number  = {6},
  pages   = {587--589},
  doi     = {10.1038/nmeth.4285}
}

@misc{PyMOL,
  author       = {{Schr\"odinger, LLC}},
  title        = {The {PyMOL} Molecular Graphics System, Version 3.1.0},
  howpublished = {\url{https://pymol.org/}},
  year         = {2026},
  urldate      = {2026-11-30},
  note         = {Open-source build, conda-forge \texttt{pymol-open-source} 3.1.0
                  (build \texttt{py311hf80425b\_9}, binary dated 2026-11-09); the
                  year given is the build date of the package used}
}

\end{filecontents*}

\nocite{*}
\bibliographystyle{unsrtnat}
\bibliography{references}
```

<!-- ===================== CHAPTER BREAK ===================== -->

# Appendices

> **File references.** Files named in these appendices are supplied with the
> submission and are referred to by filename alone. A few repository names were
> given an explicit extension when copied (for example `cdhit90.fasta`,
> `cdhit90.clstr.txt` and `4AKE_chainA.dssp.txt`); their contents are
> byte-identical to the originals, whose names the run manifests record.

## Appendix A — Accession lists

### A1. UniProt sequences used

Raw retrieval (reviewed bacterial adenylate kinase, Bacteria, tax_id:2):
- Source: UniProtKB REST API, cursor pagination; UniProt release 2026_04
- Query: `(taxonomy_id:2) AND (reviewed:true) AND (protein_name:"adenylate kinase" OR gene:adk)`
- Retrieved: 695 records (= `x-total-results`), 2026-11-30 (DS-009; RUN-014)
- Raw retrieval retained as TSV and FASTA; checksums and dates in the dataset manifest (DS-009; RUN-014)

Curated set (after the curation filters: length 150–250 aa, PF00406 domain present, standard amino acids only, exact duplicates removed keeping the first occurrence; sorted by accession):
- Count: 521 sequences
- Retained as FASTA, sorted by accession; checksum in the dataset manifest (DS-010; RUN-015)

Full curated pool (pre-CD-HIT sensitivity dataset): the 521-sequence curated set before any CD-HIT reduction (exact duplicates removed during curation; near-duplicates not removed). Sensitivity analysis `red_pool`; not a substitute for the primary CD-HIT-90% set.

Non-redundant set (CD-HIT 90% identity; **primary**):
- Count: **354 CD-HIT-90% cluster representatives** (one per cluster; 253 genera, 353 distinct taxonomy IDs; not assumed phylogenetically independent)
- **P69441 is not itself a CD-HIT-90% representative** (its cluster representative is A4W7F8, 95.79% identity); it is **reference-forced**, giving the **analysis set of 355**; checksum in the dataset manifest (DS-011).
- CD-HIT output: `cdhit90.fasta` (+ cluster file `cdhit90.clstr.txt`); command `cd-hit -i curated_adk_v2.fasta -o cdhit90 -c 0.9 -n 5 -d 0` on accession-sorted input (RUN-016).

Sensitivity redundancy datasets: **CD-HIT-70%** (193 representatives → 194 with P69441; `nr70_ref.fasta`, DS-012) and the full curated pool (521); CD-HIT-80% pilot recorded (280 → 281; `nr80_ref.fasta`, DS-013).

Excluded sequences (curated set; 174 of 695):
| Accession | Name | Organism | Reason |
|---|---|---|---|
| P53398 | KAD_STRGR | Streptomyces griseus | Length 36 aa (fragment) |
| P43417 | KAD_STRSC | Streptomyces scabiei | Length 70 aa (fragment) |
| P35141 | KAD_STACA | Staphylococcus carnosus | Length 40 aa (fragment) |
| Q9PKR0 | KAD_CHLMU | Chlamydia muridarum | Length 253 aa (out of range) |
| P69442 | KAD_ECO57 | Escherichia coli O157:H7 | Exact sequence duplicate of P69441 |
| ... | ... | ... | ... |

(Full exclusion list: 170 exact-duplicate entries + 4 length exclusions = 174 excluded from 695; `dataset_excluded_sequences.tsv`.)

Representative accessions in the non-redundant set include (first 20, CD-HIT output order):
A0ALU7, A0K9X1, A0KL52, A0KY01, A0L8G8, A0LIL1, A0LRP1, A0PM98, A0PXW7, A0QSH8,
A0RQ72, A1ALW2, A1AVD5, A1BGN6, A1JNB1, A1K5I5, A1QZK3, A1SNJ7, A1STI3, A1T4T2

### A2. PDB structures used

| PDB ID | Chain | Conformation | Organism | Resolution | Ligands (original state) | Ligands (for SASA) | Source |
|---|---|---|---|---|---|---|---|
| 4AKE | A | Open (apo) | Escherichia coli K-12 | 2.20 Å | none | removed | RCSB PDB |
| 1AKE | A | Closed | Escherichia coli K-12 | 2.00 Å | Ap5A (PDB component AP5) | removed | RCSB PDB |

The reference structure is 4AKE open apo chain A. Chain A of each structure contains residues 1–214 with no missing residues or atoms (no REMARK 465/470), and no modelling was performed. The original ligand state was recorded and ligands were removed for SASA. 4AKE has no alternate conformations; in 1AKE the ARG167 side chain has altlocs A and B at occupancy 0.50 each, and altloc A was selected. 1AKE has two copies in the asymmetric unit and chain A was used.

The four structure files (`4AKE.pdb`, `4AKE.cif`, `1AKE.pdb`, `1AKE.cif`) were retrieved on 2026-11-29 from `https://files.rcsb.org/download/<PDB>.{pdb,cif}`. Their SHA-256 checksums, retrieval dates and provenance are recorded in `structures.tsv` (STR-001 for 4AKE, STR-002 for 1AKE), following the schema in `structures.schema.yml`. The UniProt entry P69441 was snapshotted on the same date and is checksummed in the dataset manifest (REF-005).

State-assignment rationale: 4AKE is the apo open conformation of *E. coli* adenylate kinase; 1AKE is the Ap5A-bound closed structure, interpreted by its authors as a catalytic transition-state model. The inhibitor is Ap5A (P¹,P⁵-bis(adenosine-5′)-pentaphosphate, also written P1,P5-bis(adenosine-5′)-pentaphosphate), a bisubstrate mimic whose PDB chemical-component label is AP5. Ligands were removed for SASA and the original ligand state recorded. The AMP+AMPPNP-bound closed structure is PDB 1ANK, not 1AKE. 1AKE has two copies in the asymmetric unit, and chain A was used. Conformational assignments were confirmed against the primary literature [@Ping2013Molecular; @Onuk2017Effects; @Kubitzki2008The] rather than from PDB titles alone.

## Appendix B — Per-residue conservation and RSA data tables

All tables are produced by `run_pipeline_v2.sh`, with run records RUN-019–024. Column definitions follow; the same columns are written for every sensitivity variant. Variant tables are named on the pattern `<variant>_phylo.tsv`, `<variant>_mapping.tsv` and `<variant>_shannon.tsv`, where `<variant>` is a placeholder, not part of any filename, standing for one of `primary`, `aln_fftnsi`, `aln_muscle`, `red_nr70`, `red_pool`, `model_LG` or `model_BLOSUM62F`. All members of each family, including the six variant sets, are in appendix.

### B1. Conservation table (per reference residue)

File: `primary_phylo.tsv` (214 reference residues; RUN-023). Shannon baseline over all 308 alignment columns: `primary_shannon.tsv` (RUN-019).

| Column | Description |
|---|---|
| residue_id | PDB residue identifier (structure:chain:resseq) |
| alignment_column | MSA column index |
| aa | Amino acid one-letter code |
| reference_resnum | P69441 residue number (1–214) |
| site_rate_raw | IQ-TREE 3 `--rate` empirical-Bayes posterior mean site rate (higher = faster) [@Wong2026IQTREE3] |
| conservation_raw | The untransformed site rate, preserved; numerically identical to `site_rate_raw` and used in no test |
| conservation_score | **−rate**; higher = more conserved; invariant sites score 0 (the maximum) |
| conservation_norm | Min–max normalised score (descriptive only; not used in tests) |
| conservation_entropy | Shannon entropy baseline for the column (bits) |
| gap_occupancy | Gap fraction: (gap or non-standard characters) / all aligned sequences at this column |
| gap_excluded | `yes` if gap_occupancy > 0.5, the pre-registered primary cut-off (`gap-occupancy-rule.md`) |
| qc_flag | QC status (`PASS` for all 214 primary rows) |

Note: conservation-score directionality is defined once ("higher = more conserved") and applied consistently.

### B2. RSA table (per structure, per residue)

File: `rsa_per_state.tsv` (isolated chain A; 4AKE + 1AKE, 428 rows; RUN-024). Asymmetric-unit sensitivity: `rsa_per_state_au.tsv`.

| Column | Description |
|---|---|
| residue_id | PDB residue identifier (structure:chain:resseq) |
| aa | Amino acid one-letter code |
| pdb_id | PDB ID (4AKE or 1AKE) |
| conformation | open or closed |
| sasa | Residue solvent-accessible surface area (Å²; FreeSASA, Lee–Richards, probe 1.4 Å) |
| maxasa / maxasa_source | Maximum accessible surface area (Å², Tien et al. 2013 theoretical scale) and its source |
| rsa | SASA / MaxASA |
| rsa_clamped | RSA after range check (values outside [0,1] flagged) |
| rel_total_freesasa | FreeSASA's own relative SASA (used only for the MaxASA-scale sensitivity analysis) |
| main_chain / side_chain / polar / apolar | FreeSASA SASA components (Å²) |
| buried_exposed | RSA class: buried < 0.10, partially_exposed 0.10–0.25, exposed > 0.25 |
| ligand_state | Original ligand context (apo / holo; ligands removed for SASA) |
| qc_flag | QC status |

### B3. Combined conservation–RSA table (input to the statistical analysis)

File: `conservation_rsa_combined.tsv` (214 rows; 209 included, 5 excluded by the gap rule; RUN-024). Asymmetric-unit version: `conservation_rsa_combined_au.tsv`.

| Column | Description |
|---|---|
| residue_id / reference_resnum / aa | Residue identifiers |
| conservation_raw / conservation_score / conservation_norm / conservation_entropy | As in B1 |
| gap_occupancy / gap_excluded | As in B1 |
| rsa_open | RSA in 4AKE (open; reference state) |
| rsa_closed | RSA in 1AKE (closed) |
| delta_rsa | RSA_open − RSA_closed (contextual only) |
| buried_exposed_open | RSA class in 4AKE |
| domain | Adk domain (CORE / NMP 30–59 / LID 122–159; from the annotation table) |
| maxasa_source | MaxASA scale used |
| qc_flag | QC status |
| included | `yes` only if no exclusion reason applies |
| exclude_reason | Semicolon-separated, from the fixed vocabulary `no_RSA`, `unmapped`, `conservation_score_undefined`, `gap_occupancy>T` |

The value `conservation_score_undefined` belongs to that fixed vocabulary but is
used by no row of this dataset, and its presence in the schema does not indicate
a missing score. It was defined against a scoring transform that can be undefined
where the estimated rate is zero; the pre-registered transform actually used,
`conservation_score = −rate`, is finite everywhere, so all 214 reference residues
carry a finite score and the 14 invariant residues take the maximum value of
zero. The only exclusions recorded in `conservation_rsa_combined.tsv` are the
five `gap_occupancy>T` rows (A186–N190), which is why 214 rows yield 209 included
residues. The unused value is retained so that the column vocabulary stays stable
across all sensitivity variants.

Missing residues/atoms in either structure are excluded with documented QC flags; no residue modelling is performed (none were missing in chain A of 4AKE or 1AKE). The primary conservation–RSA analysis uses reference-state RSA (4AKE open); `rsa_closed` and `delta_rsa` are contextual, and ΔRSA is an accessibility change, not an added metric or predictor. Buried < 0.10 / partial 0.10–0.25 / exposed > 0.25; highly conserved = top quartile.

### B4. Residue mapping table

Reference verified **P69441 == 4AKE-A == 1AKE-A (214; residues 1–214 identical)**; reference→structure map `residue_mapping_reference.tsv`.

File: `primary_mapping.tsv` (214 rows; RUN-019). Columns `column_id`, `alignment_column`, `pdb_chain` (A), `pdb_resseq`, `insertion_code`, `aa`, `reference_resnum`, `reference_aa`; reference **P69441 (1–214) ↔ 4AKE chain A** (+1AKE chain A); unmapped/missing excluded with QC; no modelling.

### B5. Functional / dynamic annotation table

Sources and identifiers: UniProtKB P69441 ATP-binding sites 10–15, 119, 123, 132–133 and 200 and AMP-binding sites 31, 36, 57–59, 85–88, 92, 156 and 167, with ChEBI ligands 30616 (ATP) and 456215 (AMP); PROSITE PS00113; Pfam PF00406 (ADK) and PF05191 (ADK_lid); InterPro IPR007862 (adenylate-kinase lid); mutagenesis records P9G, G10V and K13Q (PubMed 2223776, 2844237, 8451239); one modified residue K192 (PubMed 18723842); interaction partners P0A8T7 and P77806. Evidence tiers are `experimental`, `literature`, `annotation`, `inferred` or `none`.

File: `annotation_mapped.tsv` (RUN-020); one row per reference residue; `nucleotide_binding`, `catalytic`, `p_loop`, `dgfpr_loop`, `lys13`, `conserved_arg_cluster`, `d_orienting`, `characterised_mutation`, `interaction_surface`, `conformational_transition`, `hinge`, `domain`, `modified_residue`, `evidence_tier`, `source`, `cross_species_mapping`, `annotation_confidence`, `qc_flag`; named sources (see Methods); annotation only; no computed contacts or dynamics; `not_assessed` where no source applies.

### B6. SASA cross-check (QC only; RUN-013)

Files: `sasa_crosscheck_residues.tsv` (per residue) and `sasa_crosscheck_summary.json`. DSSP inputs: `{4AKE,1AKE}_chainA.dssp.txt` (same prepared chain-A files as FreeSASA) and `{4AKE,1AKE}_AU.dssp.txt` (full asymmetric unit; context).

| Column | Description |
|---|---|
| sasa_freesasa / acc_dssp | Residue SASA (Å²) from FreeSASA / DSSP ACC |
| rsa_freesasa / rsa_dssp / rsa_diff | Tien-normalised RSA from each tool, and their difference |
| class_freesasa / class_dssp / class_agree | Pre-registered RSA class from each tool; agreement |
| acc_dssp_au / au_minus_isolated | Chain A ACC in the full AU, and its difference from the isolated chain |
| flag | `class_disagree`; `abs_rsa_diff>0.1`; `crystal_contact_in_AU` (AU ACC ≥ 10 Å² lower) |

Summary: 4AKE ρ = 0.995, class agreement 98.1%, κ = 0.968; 1AKE ρ = 0.997, 96.7%, κ = 0.948. Disagreements are borderline: mean RSA difference ≤ 0.002, maximum 0.094. AU contacts affect 21 residues in 4AKE (NMP 30–58; R88, R156, D158, R167) and 7 in 1AKE.

### B7. Sensitivity alignments (RUN-017–018; `primary_fftnsi.fasta`, `primary_muscle.fasta`, `nr70_linsi.fasta`, `pool_linsi.fasta`, `v1set_linsi.fasta`)

| File | Content | n × width |
|---|---|---|
| `primary_fftnsi.fasta` | MAFFT FFT-NS-i (`--retree 2 --maxiterate 1000`), primary set | 355 × 315 |
| `primary_muscle.fasta` | MUSCLE 5.3 `-align` [@Edgar2022MUSCLE5], primary set | 355 × 343 |
| `nr70_linsi.fasta` | MAFFT L-INS-i, CD-HIT-70% + P69441 | 194 × 314 |
| `pool_linsi.fasta` | MAFFT L-INS-i, full curated pool | 521 × 306 |

Each was scored with IQ-TREE 3 under the primary model on its own maximum-likelihood tree (RUN-022) and mapped to the reference (RUN-023).

## Appendix C — Custom scripts and computational methods

### C1. Scripts created for this project

| Script | Path | Purpose |
|---|---|---|
| Sequence retrieval | `curate_sequences.py` | Queries the UniProtKB REST API with cursor pagination (asserts records = `x-total-results`); writes raw TSV + FASTA; appends a dataset manifest row with checksums and dates |
| Curation | `curate_from_raw.py` | Curation filters (length 150–250 aa, PF00406, standard amino acids, exact duplicates); output sorted by accession |
| Reference forcing | `ensure_reference.py` | Appends P69441 to a CD-HIT output when it is not a representative |
| CD-HIT redundancy reduction | External tool (CD-HIT v4.8.1 [@Fu2012CDHIT; @Li2006CDHIT]) via `run_pipeline_v2.sh` | **90% identity (primary)**; 70% and the full pool as sensitivity; 80% pilot record |
| Multiple sequence alignment | External tools (MAFFT v7.526 [@Katoh2013MAFFT]; MUSCLE 5.3 [@Edgar2022MUSCLE5]) via `run_pipeline_v2.sh` | **L-INS-i fixed for every alignment**, single-threaded; FFT-NS-i and MUSCLE as sensitivity |
| Shannon baseline and mapping | `goal4_conservation.py`, `goal4_qc.py` | Shannon entropy per column; residue mapping `column→pdb_chain→pdb_resseq→icode→aa`, P69441↔4AKE-A (+1AKE-A); alignment QC |
| Phylogeny-aware conservation | External tool (IQ-TREE 3.1.4 [@Wong2026IQTREE3]; ModelFinder [@Kalyaanamoorthy2017ModelFinder]) + `goal4_iqtree_conservation.py` | ModelFinder BIC model, fixed seed, `--rate` empirical-Bayes site rates; score = −rate; gap flags |
| Annotation | `goal4_annotate.py` | Functional/dynamics annotation table from named sources |
| SASA/RSA calculation | `goal5_rsa.py` (FreeSASA v2.2.1 [@Mitternacht2016FreeSASA] Python module) | Per-residue SASA→RSA (Tien MaxASA); **4AKE reference state primary** + 1AKE + ΔRSA contextual; isolated chain A (primary) or asymmetric unit (`--assembly au`); ligands removed; no modelling |
| SASA QC cross-check | `run_sasa_crosscheck.sh` + `qc_sasa_crosscheck.py` (mkdssp/DSSP v4.6.1 [@Kabsch1983DSSP; @Touw2015DSSP]) | FreeSASA vs DSSP agreement on identical chain-A inputs (ρ, class agreement, κ, flags) + asymmetric-unit contact context; QC only (RUN-013) |
| Statistical analysis | `goal6_analysis.py` (pre-registered; committed in `0a81615` before its first run, RUN-025; re-run without `data_v1` as RUN-026, see the deviation in `analysis-decisions-2026-11-29.md`) | **H1 Spearman + Mann–Whitney U**; **H2 permutation + enrichment**; **H3 descriptive**; effect sizes + CIs; **BH-FDR**; 19 sensitivity analyses; **no predictive modelling** |
| Pipeline driver | `run_pipeline_v2.sh` + `record_run.py` | Curation through RSA with automatic run records (RUN-015–024) |
| Results compendium | `compile_results.py` | Descriptive and QC results 01–06, computed with source checksums |
| Figure generation | `goal9_figures.py` | Builds every figure from the frozen result tables; recomputes no statistic |
| Post-hoc analyses (**not pre-registered**) | `posthoc_analysis.py` (D-POSTHOC-001; RUN-029–030) | Free-rate conservation metric; moving-block bootstrap over residue order; McNemar exact paired state test; alternative MaxASA scales. Imports its estimators from `goal6_analysis.py`; builds Figure 5; revises no pre-registered result |

### C2. Reproducibility record

- Results compendium: eight generated documents covering the dataset, alignments and gap rule, conservation, accessibility, annotation, quality control, the hypothesis tests and the sensitivity analyses, plus a ninth covering the post-hoc analyses (**not pre-registered**). Every value in them is computed from checksummed sources; none is typed.
- Environment specification: `environment.yml` (micromamba/conda, conda-forge + bioconda channels)
- Resolved package versions: `software-versions.md`; explicit lock `conda-linux-64.explicit.txt` (181 packages, including IQ-TREE 3.1.4 and MUSCLE 5.3)
- Run records: one per execution, with the command, tool versions, parameters, seed, input and output checksums and timestamps; the results reported here come from RUN-013 onward. Pre-registration and decision records cover the gap-occupancy rule, the analysis decisions of 2026-11-29, the redundancy-threshold sign-off, the independent review and its reviewer assignment, the implementation approvals, and the post-hoc decision of 2026-12-02
- Data manifests: dataset and structure manifests (DS-009–DS-013 and STR-001–STR-002 for the material analysed here), each against a published schema

All custom scripts are written in Python 3. External CLI tools (CD-HIT [@Fu2012CDHIT], MAFFT [@Katoh2013MAFFT], MUSCLE 5.3 [@Edgar2022MUSCLE5], IQ-TREE 3 [@Wong2026IQTREE3], FreeSASA [@Mitternacht2016FreeSASA], mkdssp [@Kabsch1983DSSP; @Touw2015DSSP]) are called via scripted command lines with parameters recorded in run manifests; there are no web-only primary analyses and no undocumented manual steps in the analysis pipeline.

### C3. Model selection, parameters and implementation choices

These are the methodological details relocated from the Methods chapter. Nothing
here is additional work; every value was fixed before the analyses were run,
except where marked post-hoc.

**Substitution-model selection.** ModelFinder was invoked with `-m TEST`, whose
candidate set for this alignment contained 59 models. Ranking by BIC:

| Rank | Model | BIC | ΔBIC |
|---|---|---|---|
| 1 | Q.YEAST+I+G4 (selected) | 166321.1 | 0.0 |
| 2 | LG+I+G4 | 166354.7 | 33.6 |
| 3 | Q.PFAM+I+G4 | 166414.3 | 93.2 |
| 4 | WAG+I+G4 | 166626.8 | 305.7 |

No free-rate (`+R`) model was in the candidate set, so that class was never
evaluated during selection; the post-hoc comparison that includes it is in the
Results. Re-estimating LG+I+G4 and BLOSUM62+F+I+G4 on the fixed primary tree
gives per-residue scores correlating with the primary ones at Spearman ρ = 0.991
and ρ = 0.980; all three return the same 14 invariant reference residues, and the
primary correlation with accessibility shifts by at most 0.015 between them.

**Redundancy reduction.** `cd-hit -c <T> -n 5 -d 0` (CD-HIT 4.8.1), run on
accession-sorted input at T = 0.9 (primary), 0.8 and 0.7.

**Residue mapping.** Alignment column to structure through
`column_id → pdb_chain (A) → pdb_resseq → insertion_code → aa`.

**Implementation choices settled before the first run.**

- Analysis set: reference residues passing the gap rule with both a conservation score and an RSA value (209 of 214).
- "Highly conserved": score at or above the 75th percentile, inclusive of ties.
- Resampling: 10,000 bootstrap resamples and 10,000 label permutations, seed 20261129; percentile bootstrap intervals, stratified for the buried-versus-exposed comparison.
- Effect sizes: Cliff's δ as the rank-biserial correlation; odds ratios with a Woolf confidence interval and Haldane's +0.5 correction when a cell is zero.
- Nineteen sensitivity analyses, each unadjusted: conservation metric (Shannon; LG; BLOSUM62+F); alignment (FFT-NS-i; MUSCLE); redundancy (CD-HIT-70%; full pool); RSA state (1AKE), assembly (asymmetric unit), MaxASA scale, and binary RSA cut-offs (0.20, 0.25); "highly conserved" definition (invariant only; top tertile); gap cut-off (0.3; 0.2); active-site exclusion for H1; annotation evidence restrictions (functional; dynamics).
- Not testable, and excluded from H2: `interaction_surface` (no positive calls) and `hinge` (unverified hints only).

**Post-hoc protocol (not pre-registered).** Four analyses added after the
pre-registered results were known, under decision D-POSTHOC-001: a free-rate
conservation metric (Q.YEAST+R4 and +R6 on the fixed primary tree), a
moving-block bootstrap over residue order, a McNemar exact test of paired
conserved-exposed membership between conformational states, and three further
maximum-ASA scales. Conditions: the pre-registered analysis is neither revised
nor regenerated; results are reported separately and labelled; the scope rules
are unchanged, which is why a spatial block bootstrap was excluded and only a
sequence block bootstrap run; estimators are imported from `goal6_analysis.py`
rather than reimplemented; and no causal claim follows. Same seed and resampling
counts as the pre-registered tests.

**Software.** micromamba 2.10.0 (conda-forge and bioconda, strict channel
priority), Python 3.11.16, Biopython 1.88, NumPy 2.4.6, SciPy 1.17.1,
pandas 3.1.1, statsmodels 0.15.0, matplotlib 3.11.2; CD-HIT 4.8.1, MAFFT 7.526,
MUSCLE 5.3, IQ-TREE 3.1.4, FreeSASA 2.2.1, mkdssp/DSSP 4.6.1. PyMOL 3.1.0
(open-source build) rendered the Figure 3 panels and is outside the lock file; no
analysis result depends on it. The primary alignment and the Shannon baseline
predate the final environment and were produced under Python 3.15.2 with a
standalone MAFFT 7.526 build. Figures were written at 300 dpi as raster and
vector pairs.

## Appendix D — Data products and results (summary)

| Content | Location | Record |
|---|---|---|
| Raw retrieval, 695 entries (UniProt 2026_04; `x-total-results` = 695) | `uniprot_bacterial_adk_reviewed_20261130-040612.{tsv,fasta}` | DS-009; RUN-014 |
| Curated pool, 521 (sorted by accession) | `curated_adk_v2.fasta` | DS-010; RUN-015 |
| CD-HIT 90% / 80% / 70% (354 / 280 / 193 representatives; +P69441 → 355 / 281 / 194) | `cdhit{90,80,70}.fasta` (+ `cdhit{90,80,70}.clstr.txt`), `nr{90,80,70}_ref.fasta` | DS-011–013; RUN-016 |
| Alignments: primary L-INS-i (355 × 308); FFT-NS-i; MUSCLE 5.3; nr70 and pool L-INS-i | `nr70_linsi.fasta`, `pool_linsi.fasta`, `primary_fftnsi.fasta`, `primary_linsi.fasta`, `primary_muscle.fasta`, `v1set_linsi.fasta` | RUN-017–018 |
| Shannon baseline + P69441 mapping, per alignment | `primary_shannon.tsv`, `primary_mapping.tsv`; six further variants `aln_fftnsi_shannon.tsv`, `aln_muscle_shannon.tsv`, `red_nr70_shannon.tsv`, `red_pool_shannon.tsv`, `aln_fftnsi_mapping.tsv`, `aln_muscle_mapping.tsv`, `red_nr70_mapping.tsv`, `red_pool_mapping.tsv` | RUN-019 |
| Annotation | `annotation_mapped.tsv` | RUN-020 |
| IQ-TREE primary (ModelFinder BIC: Q.YEAST+I+G4; seed 20261129) and 6 sensitivity runs | `primary.treefile`, `primary.rate`, `primary.iqtree`, `primary_phylo.tsv` | RUN-021–022 |
| Conservation tables (score = −rate; gap flags), primary + 6 variants | `primary_phylo.tsv`, `aln_fftnsi_phylo.tsv`, `aln_muscle_phylo.tsv`, `red_nr70_phylo.tsv`, `red_pool_phylo.tsv`, `model_LG_phylo.tsv`, `model_BLOSUM62F_phylo.tsv` | RUN-023 |
| RSA, isolated chain A (primary) and asymmetric unit (sensitivity); combined tables | `conservation_rsa_combined.tsv`, `conservation_rsa_combined_au.tsv`, `rsa_per_state.tsv`, `rsa_per_state_au.tsv` | RUN-024 |
| Hypothesis tests (H1–H3) and 19 sensitivity analyses | `07_hypothesis_tests.md`, `08_sensitivity_analyses.md`, `goal6_*.tsv`, `goal6_results.json` | RUN-026 |
| Descriptive and QC results | `01_sequence_dataset.md`, `02_alignments_and_gap_rule.md`, `03_conservation.md`, `04_solvent_accessibility.md`, `05_annotation.md`, `06_qc_and_reproducibility.md`, result tables | `compile_results.py` |
| Post-hoc analyses (**not pre-registered**): free-rate site rates, block bootstrap, paired state test, MaxASA scales | `10_posthoc_analyses.md`, `posthoc_A_free_rate.tsv`, `posthoc_A_scores_per_residue.tsv`, `posthoc_B_block_bootstrap.tsv`, `posthoc_C_paired_state.tsv`, `posthoc_D_maxasa_scales.tsv`, `posthoc_results.json`, `posthoc_{R4,R6,IG4}.{rate,iqtree,log}` | RUN-029–030 |

## Appendix E — Supplementary figures

Both figures are produced by `goal9_figures.py` from the same frozen result
tables as the main-text figures, and neither recomputes a statistic. They are
referred to in the Results as Supplementary Figure S1 and Supplementary Figure
S2. The captions below are the authored captions generated with the figures.

![**Supplementary Figure S1. Conservation and solvent accessibility along the adenylate kinase sequence.** Per-residue conservation (upper panel) and RSA (lower panel), both as defined in Figure 1, for the 209 analysed residues of *E. coli* K-12 adenylate kinase (UniProt P69441), with bars coloured by structural domain and the domain architecture shown beneath (CORE: 1–29, 60–121, 160–185, 191–214; NMP: 30–59; LID: 122–159). The dashed line in the lower panel marks the exposed threshold (RSA > 0.25). Triangles mark the 19 conserved-and-exposed residues. The hatched band covers the five gap-rule-excluded residues (A186–N190), omitted from all statistics.](S1_per_residue_track.png)

![**Supplementary Figure S2. Residues carrying functional annotation are more conserved than the remainder; residues in the mobile domains are not.** Cliff's δ comparing conservation (as defined in Figure 1) between annotated and unannotated residues, for each testable annotation family, with 95% bootstrap CIs and Benjamini–Hochberg-adjusted q values from a permutation test on δ (10,000 permutations; family of 20 tests). Positive δ indicates greater conservation among annotated residues, and the number of annotated residues is given beside each family label. The conformational-transition ("dynamics") row is a contrast of domain location, not of dynamic behaviour: its membership is identical to NMP plus LID, and it overlaps the per-domain analyses in Figure 2 (δ = 0.147, −0.011 to 0.304, q = 0.0904). Annotation is drawn from UniProt and the primary literature rather than from the conservation estimates, though some motifs in the functional set were historically delimited partly on the basis of conservation (see Results). The five gap-rule-excluded residues (A186–N190) are omitted.](S2_annotation_effects.png)
