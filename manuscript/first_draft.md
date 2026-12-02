<!-- Front matter. Pages are numbered in lower-case Roman numerals; the raw LaTeX
     block at the end switches to Arabic numbering so the Abstract begins at 1.
     The Table of Contents, List of Figures and List of Tables are GENERATED from
     the chapter headings and the figure and table captions - do not type them by
     hand, or they will drift from the document. Build with:
       pandoc --toc --toc-depth=2 ... (run from the repository root) -->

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
[[PLACEHOLDER: degree and programme, e.g. Bachelor of Science with Honours in Biology]]

[[PLACEHOLDER: honours project course code, e.g. BIOL 4908]]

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
| **EC** | Enzyme Commission number |
| **FASTA** | plain-text format for biological sequences |
| **FFT-NS-i** | MAFFT progressive alignment strategy with iterative refinement (sensitivity analysis) |
| **FreeSASA** | program used to compute SASA (primary) |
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
| **PDB** | Protein Data Bank |
| **Pfam** | protein families database |
| **PROSITE** | database of protein domains, families and functional sites |
| **QC** | quality control |
| **RCSB** | Research Collaboratory for Structural Bioinformatics (host of the PDB) |
| **RSA** | relative solvent accessibility (SASA ÷ MaxASA) |
| **SASA** | solvent-accessible surface area |
| **SD** | standard deviation |
| **TSV** | tab-separated values |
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

**Background.** Adenylate kinase (Adk) is a conserved bacterial enzyme whose catalytic cycle involves large domain motions between open and closed conformations. Whether evolutionary conservation covaries with solvent accessibility—and whether that relationship depends on conformational state—has not been tested systematically in a single bacterial Adk family.

**Methods.** A total of 695 reviewed bacterial Adk entries were retrieved from UniProtKB, of which 521 were retained after curation (Pfam PF00406 domain, length 150–250 aa, exact-sequence duplicates collapsed) and clustered at 90% identity with CD-HIT to obtain 354 representatives; the *Escherichia coli* K-12 reference P69441 was added, giving 355 sequences. Sequences were aligned with MAFFT L-INS-i (308 columns), and site evolutionary rates were estimated with IQ-TREE 3.1.4 under the ModelFinder BIC-selected model Q.YEAST+I+G4. Conservation was defined as the negative empirical-Bayes posterior mean site rate (higher = more conserved). Relative solvent accessibility (RSA) was computed with FreeSASA on isolated chain A of PDB 4AKE (open, apo *E. coli* Adk), scaled by the Tien et al. (2013) theoretical maximum. Of 214 reference residues, five (A186–N190) were excluded by the >50% gap rule, leaving 209 residues (61 buried, 35 partially exposed, 113 exposed). Tests used Spearman's rank correlation with bootstrap confidence intervals and Benjamini–Hochberg correction within two pre-registered families (H1: 8 tests; H2: 20 tests). Residues are not independent observations; effect sizes are primary and p/q values are approximate.

**Results.** Across all 209 residues, conservation declines as accessibility rises (ρ = −0.515, 95% bootstrap CI [−0.613, −0.404], q < 0.0001). The relationship holds within CORE (ρ = −0.569, n = 141), LID (ρ = −0.627, n = 38), and NMP (ρ = −0.335, n = 30; interval includes zero). It is robust to nineteen pre-registered sensitivity analyses (range ρ = −0.434 to −0.694; no interval includes zero) and is not an artefact of the active site (excluding 27 annotated residues: ρ = −0.618, n = 182). Nineteen residues are both highly conserved and exposed; they are strongly enriched for functional annotation (odds ratio 20.00, q = 0.0002), and ten of the nineteen are nucleotide-binding residues while four are catalytic. The association is stronger in the closed structure 1AKE (ρ = −0.694 [−0.752, −0.623]) than in the open reference state (ρ = −0.515), and the conserved–exposed enrichment disappears under closed-state accessibility (OR 2.29, permutation p = 1.0), indicating that these residues are substrate-cleft residues exposed because the enzyme is open and unliganded.

**Conclusion.** Evolutionary conservation and solvent accessibility are inversely associated in bacterial Adk across structural domains and sensitivity analyses, but the relationship is conformation-dependent: the open apo state understates it, and conserved–exposed residues reflect the unliganded substrate cleft rather than surface exposure generally. Functional annotation is associated with conservation beyond what accessibility captures, particularly among exposed residues. No causal claim is made or implied.

<!-- ===================== CHAPTER BREAK ===================== -->

# Introduction & Literature Review

**Definitions used in this chapter.** *Functionally annotated* denotes a P69441 position assigned to at least one of the nucleotide-binding, catalytic, P-loop, DGFPR-loop, Lys13, conserved-arginine-cluster, D-orienting or characterised-mutation sets (27 residues). *Dynamics-associated* denotes a position assigned to the conformational-transition set (68 residues: nine high-confidence annotations, two medium-confidence inferences and 57 low-confidence entries with no evidence tier). The two sets overlap at 11 positions. No position has a positive interaction-surface annotation, and hinge assignments are unverified hints; neither is treated as a positive class. *Highly conserved* denotes the top quartile of the conservation score, as defined in the Methods. RSA classes are buried `<0.10`, partial `≥0.10 and ≤0.25`, and exposed `>0.25`; the primary buried-versus-exposed test excludes partial residues.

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

Bacterial Adk is a suitable model for addressing this gap because it is a compact, well-characterised enzyme and because sets of bacterial orthologues are available for comparative analysis [@Muir2025Evolutionary-scale; @Buchko2010Structural]. The curated dataset contains 521 sequences, obtained after removing 170 exact duplicates and four sequences outside the 150–250 aa length range from the 695 UniProtKB entries returned by the retrieval query. CD-HIT-90% yields 354 cluster representatives; counts at 80% and 70% are 280 and 193. Because P69441 is not necessarily a CD-HIT-90% representative, the reference-forced analysis set is 355. Sensitivity analyses use CD-HIT-70% (194) and the full curated pre-CD-HIT pool (521). CD-HIT-90% reduces sequence redundancy but does not by itself guarantee taxonomic spread or phylogenetic independence; diversity is verified, conservation is estimated from phylogeny-aware site rates with a Shannon-entropy baseline, and score direction is fixed so that higher values mean greater conservation. RSA is derived from 4AKE chain A using FreeSASA [@Mitternacht2016FreeSASA] and the Tien maximum-ASA scale [@Tien2013Maximum], with buried `<0.10`, partial `≥0.10 and ≤0.25`, and exposed `>0.25`; the primary buried-versus-exposed comparison excludes partial residues. The pre-registered tests comprise Spearman correlation and Mann–Whitney U comparison for H1, permutation/non-parametric testing for H2, and descriptive interpretation for H3, with effect sizes and confidence intervals reported where applicable. The MAFFT L-INS-i alignment [@Katoh2013MAFFT] (n=355; width 308; 253 genera), the Shannon-entropy baseline, the maximum-likelihood tree and the empirical-Bayes site rates under the BIC-selected substitution model provide the primary conservation estimates; phylogeny-aware scores are derived from those rates with the pre-registered transform, which is finite at invariant sites. No laboratory work, molecular-dynamics simulation, docking or predictive modelling is introduced.

The analysis quantifies conservation and solvent accessibility at every reference position and examines conserved surface positions against annotated functional residues and regions associated with known conformational transitions. This makes it possible to determine whether conservation is associated with residue-level solvent accessibility and whether deviations from the expected burial–conservation relationship correspond to structurally or functionally characterised regions of Adk. However, the study is observational and relies on a single reference structure and existing annotations. It cannot establish that solvent accessibility causes evolutionary conservation, demonstrate the causal effects of individual substitutions, or conclude that highly conserved residues are necessarily functionally important. Likewise, associations with conformational changes are interpreted using existing structural and experimental evidence rather than treated as direct measurements of conformational dynamics.

## Research questions

The central research question is: **How is evolutionary conservation related to residue-level solvent accessibility in bacterial Adk, and can existing functional and dynamics annotations help interpret conserved exceptions?** In narrower terms, this becomes: are highly conserved residues in bacterial Adk disproportionately located in buried regions of the structure, and how do conserved positions relate to known conformational changes?

Three secondary questions refine this inquiry. First, what is the relationship between evolutionary conservation and relative solvent accessibility across Adk residues? Second, do buried residues exhibit greater conservation than solvent-exposed residues, and how large is any difference? Third, are highly conserved surface-exposed residues more often found among functionally annotated or dynamics-associated positions, as defined in the evidence and scope note, than among the remaining positions? Together these questions examine both the general association and the informative exceptions.

## Research objectives

The investigation pursues five objectives.

1. Quantify evolutionary conservation across bacterial adenylate kinase residues from a taxonomically diverse, non-redundant bacterial Adk alignment, using CD-HIT-90%, with a reference-forced analysis set of 355 and pre-registered CD-HIT-70% and full-pool sensitivity analyses. CD-HIT-90% reduces sequence redundancy but does **not** by itself guarantee taxonomic spread or phylogenetic independence; taxonomic diversity is verified and reported, and conservation is estimated from phylogeny-aware site rates with a Shannon-entropy baseline.
2. Assess the relationship between residue conservation and relative solvent accessibility calculated from the reference structure.
3. Determine whether buried residues (`RSA <0.10`) exhibit greater evolutionary conservation than solvent-exposed residues (`RSA >0.25`), with partial residues excluded from the primary binary comparison.
4. Investigate whether highly conserved surface-exposed residues correspond to functionally annotated or dynamics-associated positions, using the 27-residue functional set and 68-residue conformational-transition set as interpretive context rather than as proof of essentiality.
5. Evaluate whether solvent accessibility helps distinguish structural constraints from functional constraints on evolutionary conservation, while identifying the limitations of interpreting conservation as evidence of functional importance.

These objectives remain confined to conservation, accessibility and their interpretation; they do not extend to additional structural metrics, docking or predictive modelling.

## Hypotheses

**H1 — Buried residues are more conserved than solvent-exposed residues.** Because core residues are required for folding, packing and stability, low RSA is expected to accompany high conservation, and conservation should correlate negatively with RSA [@Franzosa2009Structural; @Scherrer2012Modeling; @Moon2019Structural]. The null hypothesis (H0₁) is that no significant relationship exists between conservation and RSA and that buried (`RSA <0.10`) and exposed (`RSA >0.25`) residues do not differ; partial residues are excluded from this primary test. This is testable by Spearman correlation and Mann–Whitney U comparison, with effect sizes and confidence intervals reported alongside significance tests.

**H2 — A subset of highly conserved, solvent-exposed residues occurs in functionally annotated or dynamics-associated regions.** Catalytic arginines and DGFPR-loop residues are functionally characterised in Adk [@Ojeda-May2021Dynamic; @Rose1991Structural], and helix-terminal plasticity provides additional dynamic context [@Mattsson2025Exploring]. In the annotation set used here, the 27 functionally annotated residues and 68 dynamics-associated residues overlap at 11 positions; the annotation table therefore provides a defined basis for asking whether flagged positions are more conserved than the remaining positions, and whether conserved exposed positions coincide with these sets. The null hypothesis (H0₂) is that conserved exposed residues are independent of annotated functional or dynamics-associated positions and that flagged positions show no greater conservation. This is testable by comparing annotated and remaining positions with a permutation or non-parametric test. Any observed correspondence will be interpreted as an association, not proof that conservation establishes functional importance.

**H3 — Solvent accessibility alone does not explain the functional or dynamic context of conserved residues.** This is an interpretive, non-predictive hypothesis. It asks whether conserved exposed positions include annotated functional or dynamics-associated residues that a burial-based account would not by itself identify: interfaces can impose a separable constraint [@Franzosa2009Structural], population constraint complements evolutionary conservation [@MacGowan2024A], and Adk conformational heterogeneity and helix-terminal plasticity link dynamics to function [@Schrank2013Conformational; @Mattsson2025Exploring]. The null hypothesis (H0₃) is that RSA-based classification alone is sufficient to interpret conserved residues, so that functional and dynamics annotations add no interpretive information. This is evaluated descriptively by checking conserved exposed positions against the defined annotation sets and known transition regions, not by fitting predictive models.

The rationale is mechanistic: H1 reflects folding and packing requirements, H2 catalytic, binding and dynamic requirements, and H3 the integration of multiple selective pressures that one structural variable cannot resolve. These hypotheses test associations and correspondence with existing annotations; they do not establish causation or demonstrate that conservation alone is sufficient evidence of functional importance. Each hypothesis is evaluated using only the conservation, accessibility and annotation data described in the Methods.

## Significance of the study

The investigation clarifies how protein evolution interacts with structural constraint and functional importance. Quantifying the conservation–RSA association in a well-characterised bacterial enzyme tests whether the general buried-versus-exposed pattern holds in Adk and would provide an effect size for that relationship. It also refines the interpretation of conservation: a strong association would be consistent with substantial structural constraint, whereas a weak one would suggest that other selective pressures, including functional requirements not captured by static exposure, may contribute substantially.

Examining conserved surface positions against catalytic, binding, mutagenesis and conformational annotations provides a means of identifying residues whose conservation is consistent with known structural or functional roles. It also helps distinguish potential functional constraints from the general pattern of structural conservation without assuming that every conserved residue is experimentally essential.

This study can establish whether evolutionary conservation is associated with residue-level solvent accessibility and whether conserved positions correspond to regions implicated in conformational changes in Adk. It cannot, by itself, establish that solvent accessibility causes evolutionary conservation or that highly conserved residues are necessarily functionally important. Such conclusions would require additional experimental or mechanistic evidence capable of testing causal relationships and individual residue functions.

Methodologically, the work integrates conservation with structural information while acknowledging its limits: a single family, a single reference state, sequence-sampling effects and the choice of conservation metric. Conclusions are therefore bounded to bacterial Adk and to the relationships measured here. The study provides an assessment of how structural accessibility relates to evolutionary conservation in this enzyme, rather than a universal rule for protein evolution or a definitive classification of functionally important residues.

<!-- ===================== CHAPTER BREAK ===================== -->

# Methods

## Sequence dataset curation

Adenylate kinase (Adk) sequences were retrieved from the reviewed (Swiss-Prot) section of UniProtKB, restricted to Bacteria (NCBI taxonomy ID 2) and annotated as adenylate kinase (by protein name or gene symbol *adk*). The query was retrieved in full by cursor pagination, returning all 695 matching entries (`x-total-results` = 695; UniProt release 2026_04). These quantities are distinct: 695 entries do not imply 695 species or 695 unique sequences, because multiple entries can represent different strains of the same species and identical amino-acid sequences.

Entries were retained only if they (i) contained the adenylate kinase domain (Pfam PF00406), (ii) were 150–250 amino acids long (a range chosen to retain short-LID variants while excluding fragments and likely multi-domain fusions; median 214 aa), (iii) contained only the 20 standard amino acids, and (iv) were not exact sequence duplicates. Four entries fell outside the length range (fragments of 36, 40 and 70 aa, and one 253-aa outlier) and 170 were exact-sequence duplicates of an entry already retained; no entry failed the PF00406 or standard-residue checks. The curated set therefore contains 521 sequences, each a distinct UniProtKB entry with a unique amino-acid sequence.

Redundancy was reduced with CD-HIT v4.8.1 [@Fu2012CDHIT; @Li2006CDHIT] at 90% sequence identity, producing 354 non-redundant cluster representatives from the 521 curated sequences. The 90% threshold was chosen after a pilot comparison (90% → 354 clusters; 80% → 280; 70% → 193 clusters from 521 sequences); 70% was considered excessively restrictive for this sampling objective because it collapsed 521 sequences to only 193 representatives. Clustering at 90% reduces redundancy but does not eliminate phylogenetic dependence: CD-HIT cluster representatives are not necessarily phylogenetically independent.

The full curated pool is the 521-sequence set after the curation filters and before any CD-HIT reduction (exact duplicates removed, near-duplicates not removed); it is a distinct pre-CD-HIT sensitivity dataset. The pre-registered sensitivity analyses are CD-HIT-70% and the full curated pool; the CD-HIT-80% pilot is recorded; the primary set is CD-HIT-90%. The clustering command was `cd-hit -c <T> -n 5 -d 0` (CD-HIT 4.8.1). The CD-HIT-70% (193 representatives; 194 with the reference-forced P69441) and CD-HIT-80% (280; 281) sets were generated by `run_pipeline_v2.sh`.

## Structural representatives

Experimentally determined structures of *E. coli* K-12 adenylate kinase were selected to represent the open and closed conformations: PDB 4AKE (open, apo; 2.20 Å) and PDB 1AKE (closed, Ap5A-bound; 2.00 Å), chain A, with 4AKE chain A as the primary reference state. 1AKE contains Ap5A (P¹,P⁵-bis(adenosine-5′)-pentaphosphate; PDB chemical-component label AP5), a bisubstrate-mimicking inhibitor; the original publication interprets the resulting structure as a model for a catalytic transition state [@Mueller1992Ap5A]. The AMP+AMPPNP-bound closed structure is PDB 1ANK, not 1AKE. The original publication reports 1.9 Å for 1AKE; the current RCSB entry and the deposited file report 2.00 Å. The values reported here are those in the deposited files (1AKE 2.00 Å, 4AKE 2.20 Å).

Chain A of each structure contains residues 1–214 with no missing residues or atoms (no REMARK 465/470), and no modelling was performed. Ligands were removed for SASA and the original ligand state recorded. 1AKE has two copies in the asymmetric unit and chain A was used. Alternate conformations were resolved by selecting the highest-occupancy conformer: in 1AKE the ARG167 side chain has altlocs A and B at occupancy 0.50 each, and altloc A was selected; 4AKE has no alternate conformations. Both structures are from *E. coli* K-12 and match the curated reference sequence P69441, which reduces sequence-related structural differences between the two states.

The structures were downloaded from `https://files.rcsb.org/download/...` on 2026-11-29; SHA-256 checksums and provenance are recorded in `structures.tsv` (schema `structures.schema.yml`).

## Functional annotation

Annotation was taken from named sources and recorded without computed inference; no additional structural metric was derived from it. The primary source was the reviewed UniProtKB entry for P69441 (*E. coli* K-12; snapshot `P69441_uniprot.json`; last annotation update 2026-11-04). It supplied the ATP-binding sites (10–15, 119, 123, 132–133 and 200) and AMP-binding sites (31, 36, 57–59, 85–88, 92, 156 and 167) with their ChEBI ligands (30616 and 456215); the ATP-binding and nucleotide-binding keywords; PROSITE PS00113 (ADENYLATE_KINASE); Pfam PF00406 (ADK) and PF05191 (ADK_lid); InterPro entries including IPR007862 (adenylate-kinase lid); the FUNCTION and CATALYTIC ACTIVITY (EC 2.7.4.3) descriptions; and the mutagenesis records (P9G and G10V without loss of function, K13Q drastic; PubMed 2223776, 2844237 and 8451239). The entry carries no active-site feature, no variant set, and one modified residue (K192 N6-acetyllysine; PubMed 18723842). Its region and domain comments defined the NMP (30–59), LID (122–159) and CORE boundaries and record LID closure.

Interactions recorded in UniProt (P0A8T7/rpoC and P77806/ybdL) and in BioGRID, IntAct, DIP, STRING and FunCoup were used only to define an interaction-surface set, and ligand contacts in PDB 1AKE, 4AKE and 1ANK were recorded as annotation only, with no contact metric computed and ligands removed for SASA. Conserved-motif, characterised-mutation and conformational-transition assignments came from the literature: the P-loop, the DGFPR loop, Lys13, R36/R88/R123/R156/R167, D158/D159 and the glycine hinges. Each residue was assigned an evidence tier (experimental, literature, annotation, inferred or none), a cross-species numbering map and a confidence value, and each field is marked `not_assessed` where no source applied. The resulting table is `annotation_mapped.tsv`.

## Conservation scoring

The 354 CD-HIT-90% representatives, together with the reference-forced P69441, form the analysis set of 355 sequences spanning 253 genera; there is one representative per cluster, and representatives are not assumed to be phylogenetically independent. Sequences were aligned with MAFFT v7.526 [@Katoh2013MAFFT] using L-INS-i, single-threaded and deterministic; the raw alignment was preserved and the version and parameters recorded. The strategy was fixed explicitly at L-INS-i for every alignment rather than left to `--auto`, so that the redundancy-threshold sensitivity analysis varies only the redundancy threshold and not the alignment algorithm. The primary alignment is `primary_linsi.fasta` (355 × 308). The sensitivity alignments `primary_fftnsi.fasta`, `primary_muscle.fasta`, `nr70_linsi.fasta`, `pool_linsi.fasta` are MAFFT FFT-NS-i of the primary set (355 × 315), MUSCLE 5.3 [@Edgar2022MUSCLE5] of the primary set (`-align`, `-threads 1`; 355 × 343), MAFFT L-INS-i of the CD-HIT-70% set (194 × 314) and MAFFT L-INS-i of the full 521-sequence pool (521 × 306).

Residue-level conservation used phylogeny-aware site rates as the primary measure. Empirical-Bayes posterior mean site rates were estimated with IQ-TREE 3.1.4 [@Wong2026IQTREE3] (`iqtree3 -s primary_linsi.fasta -m TEST --rate -seed 20261129 -T 8`); ModelFinder [@Kalyaanamoorthy2017ModelFinder] selected Q.YEAST+I+G4 by BIC. The maximum-likelihood tree (`primary.treefile`) and site rates (`primary.rate`) were preserved. Because site rates are conditional on the selected model, the LG and BLOSUM62+F models were run as sensitivity analyses.

Conservation was defined as `conservation_score = −rate`, so that higher values denote stronger conservation. The transform is finite at invariant sites, where the estimated rate is zero and the score therefore takes its maximum value.

Residues were mapped explicitly from alignment column to structure through `column_id → pdb_chain (A) → pdb_resseq → insertion_code → aa`. The reference sequence was verified identical to chain A of both structures (P69441 = 4AKE-A = 1AKE-A; 214 residues, 1–214 identical), and the map is `primary_mapping.tsv` (214 reference positions); unmapped or missing residues were excluded with QC flags and none was modelled.

A reference residue was excluded from the primary statistical tests when the gap fraction of its alignment column (gaps or non-standard characters divided by all aligned sequences) exceeded 0.5; this removed five residues (A186–N190) from the primary L-INS-i alignment. Sensitivity analyses used cut-offs of 0.3 (19 excluded) and 0.2 (29 excluded, spanning most of the LID insertion). Excluded residues were retained and flagged in all tables. LID-insertion residues (approximately 125–155) are 10–50% gapped because short-LID variants lack the insertion, so their conservation is estimated from long-LID sequences only.

The pipeline produced the curated set, the redundancy reduction, the primary and sensitivity alignments, the maximum-likelihood tree, the empirical-Bayes site rates, the Shannon-entropy baseline and the residue map. The phylogeny-aware conservation table was written from `primary.rate` under the pre-registered −rate transform; all 214 reference residues have finite scores, and the 14 invariant residues take the maximum score of zero. Sensitivity tables were computed in the same way: `model_LG` and `model_BLOSUM62F` were re-estimated on the fixed primary tree (`-te`), and `aln_fftnsi`, `aln_muscle`, `red_nr70` and `red_pool` each used their own maximum-likelihood tree under the primary model with the same seed.

Because the +G4 model has only four rate categories, posterior mean rates are coarse: the 209 included residues take only 64 distinct score values, so most residues share a score with at least one other. The top-quartile threshold coincides with a value shared by 43 residues, and ties at the threshold are included, so the "highly conserved" set contains 57 residues rather than the nominal 52. The invariant-only and top-tertile definitions were therefore run as pre-registered sensitivity analyses. A finer rate model was not pre-registered (see Discussion). Conservation was additionally compared with a Shannon-entropy baseline, and the alignment and redundancy sensitivity analyses are described above.

## Solvent accessibility (RSA)

Per-residue solvent-accessible surface area (SASA) was computed with FreeSASA v2.2.1 [@Mitternacht2016FreeSASA] using the library defaults (Lee–Richards algorithm, 1.4 Å probe) and cross-checked with mkdssp/DSSP v4.6.1 [@Kabsch1983DSSP; @Touw2015DSSP]. Ligands were removed before SASA and the original ligand state recorded; no residue had missing atoms and none was modelled; alternate conformations were handled as described for the structures. RSA was defined as SASA divided by the Tien et al. (2013) theoretical maximum ASA, giving values in [0, 1]. Residues were classed as buried (RSA < 0.10), partially exposed (0.10–0.25) or exposed (> 0.25). Outputs are `rsa_per_state.tsv`, `rsa_per_state_au.tsv`, `conservation_rsa_combined.tsv` and `conservation_rsa_combined_au.tsv`.

The primary RSA values are from the reference state, isolated chain A of 4AKE; RSA from the closed structure (1AKE) and ΔRSA = RSA_open − RSA_closed are contextual and are not used as predictors. The 4AKE header lists an author-determined dimeric biological unit, whereas 1AKE is monomeric and Adk is generally described as monomeric; isolated chain A was used for comparability between the two states, so oligomer interfaces were not assessed. The full asymmetric unit (chains A + B, ligands and waters removed; chain A values reported) is a sensitivity analysis, because in 4AKE the crystallographic partner chain covers chain A's NMP cleft and catalytic residues. The accessibility pipeline applied the pre-registered gap rule, assigned the domain from the annotation table, derived QC flags and excluded rows without a conservation score; the isolated-chain values are identical to the earlier run.

### SASA cross-check

mkdssp 4.6.1 was run on the same prepared, ligand-free chain-A files used for FreeSASA. Per-residue SASA was normalised with the same Tien MaxASA scale and RSA classes (Appendix C). Agreement:

| Structure | Spearman ρ (SASA) | Class agreement | Cohen's κ | Class disagreements |
|---|---|---|---|---|
| 4AKE | 0.995 | 98.1% | 0.968 | 4 |
| 1AKE | 0.997 | 96.7% | 0.948 | 7 |

All disagreements were borderline (within about 0.05 RSA of a class boundary), with no systematic offset (mean RSA difference ≤ 0.002; maximum 0.094). No pass/fail criterion was pre-registered; the agreement is reported descriptively.

A separate DSSP run on the full asymmetric unit, used only for context, shows that in 4AKE chain B contacts chain A's NMP cleft and residues R88, R156, D158 and R167: ACC is reduced by ≥ 10 Å² at 21 residues, 14 of which change RSA class. In 1AKE, 7 residues are affected (6 change class).

The choice of reference state is consequential. Using the open, apo structure (4AKE) was pre-registered, but it is not neutral for H2: substrate-cleft residues, including most nucleotide-binding and catalytic residues, are exposed in the open state and become partially or fully buried when the LID and NMP domains close. Closed-state (1AKE) and asymmetric-unit RSA were therefore pre-registered sensitivity analyses, and H2 is interpreted in relation to the open state (see Discussion).

## Statistical analysis

Scope was restricted to conservation, accessibility and their interpretation. No additional structural metric, docking or predictive model was used, and no causal claim is made. Every test was performed at the level of the reference residue, using the table that joins conservation to RSA.

For H1, the association between conservation and RSA was estimated with two-sided Spearman rank correlations, overall and within each domain, and buried and exposed residues were compared with a Mann–Whitney U test. Effect sizes (Spearman's ρ and Cliff's δ, the rank-biserial correlation) are reported with 95% confidence intervals, sample sizes and p values. For H2, annotated residues were compared with the remainder using a permutation test on Cliff's δ, with Mann–Whitney U as the alternative, separately for each annotation family; membership of the conserved-and-exposed set was tested by permutation enrichment against three backgrounds (all remaining residues, exposed-but-not-conserved residues and buried residues), reported as an odds ratio with a Woolf confidence interval, an enrichment factor and a permutation p value. H3 was evaluated descriptively, without model fitting.

Multiplicity was controlled by the Benjamini–Hochberg false-discovery-rate procedure within two pre-registered families: the eight H1 tests and the twenty H2 tests; q < 0.05 is the conventional threshold. No other stratification or covariate adjustment was used. Thresholds and sensitivity analyses were pre-registered, and assumptions were checked before the tests were run.

Implementation choices not fixed in advance were settled before the analyses were run and are recorded here:

- **Analysis set:** reference residues passing the gap rule with a conservation score and an RSA value (209/214).
- **"Highly conserved":** score ≥ the 75th percentile, inclusive of ties.
- **Resampling:** 10,000 bootstrap resamples and 10,000 label permutations, with seed 20261129. Percentile bootstrap confidence intervals were used, and a stratified bootstrap for the buried-versus-exposed comparison.
- **Effect sizes:** Cliff's δ is reported as the rank-biserial correlation; odds ratios carry a Woolf confidence interval, with Haldane's +0.5 correction when a cell is zero.
- **Sensitivity analyses:** 19, each reported unadjusted:
  - conservation metric (Shannon; LG; BLOSUM62+F);
  - alignment (FFT-NS-i; MUSCLE);
  - redundancy (CD-HIT-70%; full curated pool);
  - RSA state (1AKE), assembly (AU), MaxASA scale, and binary RSA cut-offs (0.20, 0.25);
  - "highly conserved" definition (invariant only; top tertile);
  - gap cut-off (0.3; 0.2);
  - active-site exclusion for H1;
  - annotation evidence restrictions (functional set; dynamics set).
- **Not testable:** `interaction_surface` (no positive calls) and `hinge` (unverified hints only) were excluded from H2.

**Caveat (non-independence).** All tests treated residues as independent observations. Residues that are neighbours in sequence or structure share structural environment, alignment quality and phylogenetic history, so the effective sample size is smaller than the number of residues. p-values, q-values and residue-level bootstrap CIs are therefore approximate and probably anti-conservative. No sequence- or spatial-block resampling was pre-registered. Effect sizes with CIs are treated as the primary quantities, and a leave-one-out check of the overall Spearman ρ is reported as an influence diagnostic (see Discussion).

## Independent review

An independent reviewer, not involved in selecting the parameters or executing the analyses, reviewed the study design against a written template covering the dataset criteria, the alignment and conservation estimation, the accessibility calculation, the statistical analysis and the reproducibility record. That review preceded the v2 analyses; final sign-off on the executed analysis remains outstanding, and results should not be reported externally before it. No missing-residue modelling was performed at any stage.

## Software environment

All analyses ran in a micromamba 2.10.0 environment (conda-forge and bioconda, strict channel priority) defined by `environment.yml` and locked in `conda-linux-64.explicit.txt` (`@EXPLICIT`, md5 per package, linux-64 only). Resolved versions were Python 3.11.16, Biopython 1.88 [@Cock2009Biopython], NumPy 2.4.6 [@Harris2020NumPy], SciPy 1.17.1 [@Virtanen2020SciPy], pandas 3.1.1 [@McKinney2010pandas], statsmodels 0.15.0 [@Seabold2010Statsmodels] and matplotlib 3.11.2 [@Hunter2007Matplotlib]. The external tools were CD-HIT 4.8.1 [@Fu2012CDHIT; @Li2006CDHIT], MAFFT 7.526 [@Katoh2013MAFFT], IQ-TREE 3.1.4 [@Wong2026IQTREE3] (with the IQ-TREE 2 lineage [@Nguyen2015IQTREE]), FreeSASA 2.2.1 [@Mitternacht2016FreeSASA], mkdssp/DSSP 4.6.1 [@Kabsch1983DSSP; @Touw2015DSSP] and MUSCLE 5.3 [@Edgar2022MUSCLE5]. PyMOL 3.1.0 (open-source build) [@PyMOL] was used only to render the structural panels of Figure 3 and is not part of the lock file; no analysis result depends on it. ConSurf is cited as a literature comparator and was not used for the primary analysis [@Ashkenazy2010; @Ashkenazy2016].

Three provenance points are worth recording. The primary alignment and the Shannon baseline were produced before the final environment was assembled, using a standalone MAFFT 7.526 build and an earlier Python environment (Python 3.15.2, NumPy 2.5.5, SciPy 1.18.1); the commands and versions are in the run manifests. The original CD-HIT run also predates the environment, and its reconstructed command omitted `-d 0`; with `-d 0`, CD-HIT 4.8.1 reproduces the original outputs byte-identically. Finally, the lock file contains packages that no analysis or figure script imports; they are not cited because they were not used.

### Figure preparation

Figures were generated by `goal9_figures.py` from the frozen result tables `alignment_summary.tsv`, `annotation_sets.tsv`, `assembly_contact_residues.tsv`, `cdhit_thresholds.tsv`, `checksum_verification.tsv`, `conservation_variants.tsv`, `dataset_excluded_sequences.tsv`, `gap_fraction_per_reference_residue.tsv`, `gap_rule_exclusions.tsv`, `goal6_conserved_exposed.tsv`, `goal6_excluded_residues.tsv`, `goal6_h1.tsv`, `goal6_h2_comparison.tsv`, `goal6_h2_enrichment.tsv`, `goal6_residue_table.tsv`, `goal8_sensitivity_summary.tsv`, `modelfinder_bic_ranking.tsv`, `rsa_class_counts.tsv`, `rsa_per_residue.tsv`, `sasa_crosscheck_disagreements.tsv`, `shannon_baseline_per_residue.tsv`, `taxonomic_diversity.tsv`; no statistic is recomputed at plotting time. Plots were drawn with matplotlib [@Hunter2007Matplotlib] and written as 300 dpi raster and vector pairs. The three structural panels of Figure 3 were rendered in PyMOL [@PyMOL] from copies of 4AKE chain A in which the B-factor column was replaced by the per-residue conservation and RSA values (`F3_render.pml`); coordinates are unchanged from the deposited entry, and no structural quantity beyond solvent accessibility was derived from them. Residue coordinates and annotation were read with Biopython [@Cock2009Biopython], and tabular handling used pandas [@McKinney2010pandas] and NumPy [@Harris2020NumPy].

## Reproducibility and record keeping

All analyses were run through deterministic, scripted command lines. Tool versions, parameters, random seeds, input and output hashes and dates were recorded (`runs.schema.yml`; `RUN-*.log`), and machine-readable manifests were maintained for datasets, structures, alignments, conservation scores, SASA/RSA values and statistics (`datasets.tsv`, `structures.tsv`). Raw data, curated sequences, CD-HIT outputs, structures, annotation, residue mapping and all analysis outputs were retained, and the environment is specified in `environment.yml`.

## Data availability

Raw UniProt accessions and retrieval manifests are retained with checksums in `datasets.tsv`. Raw retrieval files are `.gitkeep`, `uniprot_bacterial_adk_reviewed_20261129-075011.fasta`, `uniprot_bacterial_adk_reviewed_20261129-075011.tsv`, `uniprot_bacterial_adk_reviewed_20261130-040612.fasta`, `uniprot_bacterial_adk_reviewed_20261130-040612.tsv`. Curated sequences (354 non-redundant representatives at CD-HIT 90%; 355 with the reference forced) and the full 521-sequence curated set comprise `cdhit70`, `cdhit70.clstr`, `cdhit80`, `cdhit80.clstr`, `cdhit90`, `cdhit90.clstr`, `curated_adk_v2.fasta`, `nr70_ref.fasta`, `nr80_ref.fasta`, `nr90_ref.fasta`. The primary and sensitivity alignments are `nr70_linsi.fasta`, `pool_linsi.fasta`, `primary_fftnsi.fasta`, `primary_linsi.fasta`, `primary_muscle.fasta`, `v1set_linsi.fasta`; conservation tables are `aln_fftnsi_mapping.tsv`, `aln_fftnsi_phylo.tsv`, `aln_fftnsi_shannon.tsv`, `aln_muscle_mapping.tsv`, `aln_muscle_phylo.tsv`, `aln_muscle_shannon.tsv`, `model_BLOSUM62F_phylo.tsv`, `model_LG_phylo.tsv`, `primary_mapping.tsv`, `primary_phylo.tsv`, `primary_shannon.tsv`, `red_nr70_mapping.tsv`, `red_nr70_phylo.tsv`, `red_nr70_shannon.tsv`, `red_pool_mapping.tsv`, `red_pool_phylo.tsv`, `red_pool_shannon.tsv`. The tree and site rates include `primary.treefile` and `primary.rate`. RSA tables are `conservation_rsa_combined.tsv`, `conservation_rsa_combined_au.tsv`, `rsa_per_state.tsv`, `rsa_per_state_au.tsv`; hypothesis-test outputs are `goal6_results.json`, `07_hypothesis_tests.md` and `08_sensitivity_analyses.md`. SASA cross-check outputs are `sasa_crosscheck_residues.tsv`, `sasa_crosscheck_summary.json`. The four structure files (`4AKE.pdb`, `4AKE.cif`, `1AKE.pdb`, `1AKE.cif`) carry SHA-256 checksums and provenance in `structures.tsv`; the P69441 snapshot is `P69441_uniprot.json`. PDB entries 4AKE and 1AKE are publicly available from the RCSB Protein Data Bank.

<!-- ===================== CHAPTER BREAK ===================== -->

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

<!-- Project source: 01_sequence_dataset.md; 02_alignments_and_gap_rule.md; 03_conservation.md; 04_solvent_accessibility.md -->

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

<!-- Project source: 07_hypothesis_tests.md -->

Two consequences of the data structure govern how the numbers below should be
read. First, residues are not independent observations: neighbours in sequence
and in space share both structural environment and phylogenetic history, so the
effective sample size is smaller than 209 and the nominal p-values are
anti-conservative. Effect sizes and their confidence intervals are therefore the
primary quantities throughout, and p and q values are reported as approximate.
Second, the heavy ties limit resolution among the most conserved residues, so
membership near the top-quartile threshold should not be over-interpreted.

<!-- Project source: 09_caveats_and_limitations.md §2–§3 -->

## Global correlation between accessibility and conservation

Across all 209 residues, conservation falls as solvent accessibility rises
(Figure 1).
![**Figure 1. Evolutionary conservation decreases as relative solvent accessibility increases across the 209 analysed residues of *Escherichia coli* adenylate kinase.** Each point is one reference residue of *E. coli* K-12 adenylate kinase (UniProt P69441), plotted by relative solvent accessibility (RSA) computed with FreeSASA 2.2.1 (Lee–Richards, 1.4 Å probe) on the isolated chain A of PDB 4AKE (open, apo; ligands and waters removed) and expressed as a fraction of the Tien et al. (2013) theoretical maximum accessibility, against conservation, defined as the negative of the empirical-Bayes posterior mean site rate estimated by IQ-TREE 3.1.4 under Q.YEAST+I+G4 from 355 bacterial adenylate kinase orthologues aligned with MAFFT L-INS-i (308 alignment columns), so that higher values denote stronger conservation and 0 denotes an invariant site. Point colour denotes structural domain (CORE, n = 141; NMP, n = 30; LID, n = 38). Vertical dashed lines mark the pre-registered RSA class boundaries (buried < 0.10, exposed > 0.25); the horizontal dotted line marks the 14 invariant sites. Open rings mark the 19 residues meeting the pre-registered conserved-and-exposed criterion (conservation in the top quartile, score ≥ −0.1650, together with RSA > 0.25), of which 12 carry an independent functional annotation; the three most accessible of these are labelled. Marginal histograms show the univariate distributions. Spearman's rank correlation is ρ = −0.515 (95% bootstrap CI −0.613 to −0.404; Benjamini–Hochberg q < 0.0001 within a family of 8 tests; n = 209), from 10,000 bootstrap resamples. Five reference residues (A186, E187, A188, G189, N190) were removed by the pre-registered gap rule (alignment column gap fraction > 0.5) and are not included. All estimates are associations; conservation alone is not evidence of function and no causal interpretation is implied.](F1_rsa_vs_conservation.png)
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

<!-- Project source: goal6_h1.tsv -->

## Domain-specific breakdown

The association is present in all three structural domains, and its direction
never changes (Figure 2). It is strongest in the mobile LID domain and in the
CORE, and least precisely estimated in NMP.
![**Figure 2. Buried residues are more conserved than exposed residues within the CORE and LID domains, with the NMP domain under-powered.** Conservation (defined as in Figure 1) for every residue of each structural domain, stratified by the pre-registered RSA class (buried < 0.10, partially exposed 0.10–0.25, exposed > 0.25; RSA as in Figure 1). Points are jittered horizontally for visibility and the horizontal bar marks the class median; counts are given beneath each class. Brackets report Cliff's δ for the buried versus exposed comparison with its 95% bootstrap CI and Benjamini–Hochberg-adjusted q value (Mann–Whitney U test, family of 8 tests): CORE δ = 0.664 (0.503 to 0.809), NMP δ = 0.583 (0.222 to 0.889), LID δ = 0.615 (0.316 to 0.859). Positive δ indicates greater conservation among buried residues. The NMP comparison rests on four buried residues and does not reach the conventional q < 0.05 threshold (q = 0.0713); it is reported as inconclusive rather than null. Partially exposed residues are plotted as open symbols and are not part of the buried versus exposed test. Five reference residues (A186, E187, A188, G189, N190) were removed by the pre-registered gap rule (alignment column gap fraction > 0.5) and are not included. All estimates are associations; conservation alone is not evidence of function and no causal interpretation is implied.](F2_domain_burial.png)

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

<!-- Project source: goal6_h1.tsv; 07_hypothesis_tests.md -->

## Residues that depart from the trend

Nineteen residues are simultaneously highly conserved and exposed — the
combination the global correlation makes least expected (Figure 3; Table 2).
Twelve of the nineteen carry an independent functional annotation, nine fall in
the dynamics set, seventeen are in at least one of those categories, and only two
(Q28 and D61) are in neither.

![**Figure 3. Conservation and solvent accessibility mapped onto the structure of *Escherichia coli* adenylate kinase.** Cartoon representation of chain A of PDB 4AKE (open, apo conformation), in one orientation across all three panels. (a) Domain architecture, coloured as in Figures 1 and 2 (CORE, NMP, LID), provided as an orientation key. (b) Conservation and (c) relative solvent accessibility, both as defined in Figure 1, each binned into the categories used in the statistical analysis: conservation by quartile of the analysed residues, with the top bin the pre-registered highly conserved set (n = 57); RSA by the pre-registered classes (buried < 0.10, partial, exposed > 0.25). Discrete bins rather than a continuous ramp because the conservation values are strongly left-skewed, and residue lists rather than B-factor thresholds because the PDB B-factor field carries only two decimals. Black sticks mark the side chains of the 19 residues meeting the conserved-and-exposed criterion. The five residues removed by the pre-registered gap rule (A186, E187, A188, G189, N190) are grey in every panel. Underlying values are supplied as coordinate files with conservation and RSA written into the B-factor column (`F3_4AKE_chainA_conservation.pdb`, `F3_4AKE_chainA_rsa.pdb`); the structure is used only to display values computed elsewhere, and no structural metric beyond solvent accessibility was derived from the coordinates. All estimates are associations; conservation alone is not evidence of function and no causal interpretation is implied.](F3_structures.png)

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

<!-- Project source: goal6_h2_enrichment.tsv; goal6_h2_comparison.tsv; goal6_conserved_exposed.tsv -->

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

<!-- Project source: 08_sensitivity_analyses.md; 09_caveats_and_limitations.md §1 -->

## Robustness

Nineteen pre-registered sensitivity analyses re-estimate the primary correlation
under alternative choices of conservation metric, substitution model, alignment,
redundancy filter, structural state, MaxASA scale, class boundaries,
high-conservation definition and gap threshold (Figure 4). Estimates range from
−0.434, using the Shannon-entropy baseline instead of phylogeny-aware rates, to
−0.694 for the closed state. **No interval includes zero.** Sixteen of the
nineteen use the full 209 residues; the three that alter the residue set report
n = 195, 185 and 182.

![**Figure 4. The conservation–accessibility association is reproduced under every pre-registered alternative analysis.** Spearman's ρ between conservation and RSA (as defined in Figure 1) re-estimated under each of the 19 sensitivity analyses specified in the analysis plan, spanning the conservation metric, the substitution model, the multiple sequence alignment, the redundancy filter, the structural state and MaxASA reference used for RSA, the RSA class boundaries, the definition of high conservation, the gap-exclusion threshold, and exclusion of the functionally annotated residues. Points are the point estimates and horizontal lines the 95% bootstrap CIs (10,000 resamples); the shaded band is the 95% CI of the primary analysis (ρ = −0.515, −0.613 to −0.404). Estimates range from −0.434 to −0.694 and no interval includes zero. Analyses that alter the residue set report their own n (182, 185, 195, 209); all others use the primary n = 209. These are unadjusted robustness checks and are deliberately not part of either multiplicity-corrected test family. All estimates are associations; conservation alone is not evidence of function and no causal interpretation is implied.](F4_sensitivity.png)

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

<!-- Project source: goal8_sensitivity_summary.tsv; 07_hypothesis_tests.md -->

<!-- ===================== CHAPTER BREAK ===================== -->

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
% Consolidated bibliography for "Introduction & Literature Review"
% Keys follow the AuthorYear convention. Duplicate entries from the source
% research files have been merged; corrected records are noted inline.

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
  note    = {Article number 0149 (Crossref reports no page range); published
             2017-04-28. Replaced the bioRxiv preprint entry `Adkar2016Optimization`,
             deleted 2026-11-30; metadata verified against Crossref}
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

@article{Anderson2015Functional,
  title   = {Functional Unfolding in {E. coli} Adenylate Kinase},
  author  = {Anderson, Jeremy A. and Hilser, Vincent J.},
  journal = {Biophysical Journal},
  year    = {2015},
  volume  = {108},
  pages   = {30a},
  doi     = {10.1016/j.bpj.2014.11.190}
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

@article{Berry1994Closed,
  title={The closed conformation of a highly flexible protein: the structure of {E. coli} adenylate kinase with bound {AMP} and {AMPPNP}},
  author={Berry, Michael B. and Meador, Brian and Bilderback, Thomas and Liang, Pengchao and Glaser, Michael and Phillips, George N. Jr.},
  journal={Proteins: Structure, Function, and Genetics}, year={1994}, volume={19}, number={3}, pages={183--198},
  note={PubMed 7937733; PDB 1ANK; note: 1ANK is AMP+AMPPNP-bound, distinct from 1AKE=AP5A}
}

% Preprint version key used in Introduction; published version = @Adkar2017Optimization. Not editing Introduction (separate reviewer).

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

@article{Edgar2004MUSCLE,
  title={{MUSCLE}: multiple sequence alignment with high accuracy and high throughput},
  author={Edgar, Robert C.},
  journal={Nucleic Acids Research}, year={2004}, volume={32}, number={5}, pages={1792--1797}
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
  note      = {Consolidated 2026-11-30; metadata verified against Crossref. Merges the former duplicate key `mckinney2010`}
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
  note      = {Consolidated 2026-11-30; metadata verified against Crossref. Merges the former duplicate key `seabold2010`}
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
  note    = {Consolidated 2026-11-30; metadata verified against Crossref. Merges the former duplicate key `Touw2015PDB`;
             the author list previously read `Black, Jessica` and `Krieger, Elmar`,
             corrected here to the Crossref record. Crossref issued date is 2014
             (advance access); volume 43(D1) is the 2015 Database issue}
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
  doi     = {10.1093/molbev/msag117},
  note    = {Wong et al. (2026); IQ-TREE 3; primary phylogeny-aware conservation-scoring tool in this project (`--rate` empirical-Bayes site rates).}
}

% Software citations (append-only; canonical references; verify DOI/version in production).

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

% Added for IQ-TREE 3 primary conservation scoring (D5); user-supplied reference.

@article{Edgar2022MUSCLE5,
  author  = {Edgar, Robert C.},
  title   = {Muscle5: High-accuracy alignment ensembles enable unbiased assessments of sequence homology and phylogeny},
  journal = {Nature Communications},
  year    = {2022},
  volume  = {13},
  pages   = {6968},
  doi     = {10.1038/s41467-022-34630-w},
  note    = {Added 2026-11-29: MUSCLE 5.3 used for the alignment-tool sensitivity; verify DOI before publication}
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
  note         = {Added 2026-11-30: open-source build used to render the Figure 3
                  structural panels (conda-forge \texttt{pymol-open-source} 3.1.0,
                  build \texttt{py311hf80425b\_9}, binary dated 2026-11-09). Installed
                  in a separate environment; not part of
                  \texttt{manifests/conda-linux-64.explicit.txt}. Year is the build
                  date of the package used; confirm the upstream 3.1.0 release year
                  before publication}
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
- Raw file: `uniprot_bacterial_adk_reviewed_20261130-040612.tsv` (SHA-256: `5ad79a4b07a6e1f7b479985eb56e7039fa78c509b3dc1c9bac237c17e3a00c0d`)
- Raw FASTA: `uniprot_bacterial_adk_reviewed_20261130-040612.fasta` (SHA-256: `80f5ab20939f179cdf1a2d037f26427549251e90d340830efd023d1f2b27ff9c`)

Curated set (after the curation filters: length 150–250 aa, PF00406 domain present, standard amino acids only, exact duplicates removed keeping the first occurrence; sorted by accession):
- Count: 521 sequences
- File: `curated_adk_v2.fasta` (SHA-256 `39c36cf35fdcd447af27f80a4b4db02ee4b0d6a97df46a81612bfb834a7b0951`; DS-010; RUN-015)

Full curated pool (pre-CD-HIT sensitivity dataset): the 521-sequence curated set before any CD-HIT reduction (exact duplicates removed during curation; near-duplicates not removed). Sensitivity analysis `red_pool`; not a substitute for the primary CD-HIT-90% set.

Non-redundant set (CD-HIT 90% identity; **primary**):
- Count: **354 CD-HIT-90% cluster representatives** (one per cluster; 253 genera, 353 distinct taxonomy IDs; not assumed phylogenetically independent)
- **P69441 is not itself a CD-HIT-90% representative** (its cluster representative is A4W7F8, 95.79% identity); it is **reference-forced** (`ensure_reference.py`) → **analysis set 355**. File: `nr90_ref.fasta` (SHA-256 `d183bb65fd58c59a04099d4f38c342f470351c874831c48c9ae9ef914a9617a9`; DS-011).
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

The four structure files (`4AKE.pdb`, `4AKE.cif`, `1AKE.pdb`, `1AKE.cif`) were retrieved on 2026-11-29 from `https://files.rcsb.org/download/<PDB>.{pdb,cif}`. Their SHA-256 checksums, retrieval dates and provenance are recorded in `structures.tsv` (STR-001 for 4AKE, STR-002 for 1AKE), following the schema in `structures.schema.yml`. The P69441 UniProt snapshot is `P69441_uniprot.json` (sha256 `43e7e0ba2bf6b254752c11889687ac9a01f15e7207ad0925f595908b3f74ee82`; retrieved 2026-11-29).

State-assignment rationale: 4AKE is the apo open conformation of *E. coli* adenylate kinase; 1AKE is the Ap5A-bound closed structure, interpreted by its authors as a catalytic transition-state model. The inhibitor is Ap5A (P¹,P⁵-bis(adenosine-5′)-pentaphosphate, also written P1,P5-bis(adenosine-5′)-pentaphosphate), a bisubstrate mimic whose PDB chemical-component label is AP5. Ligands were removed for SASA and the original ligand state recorded. The AMP+AMPPNP-bound closed structure is PDB 1ANK, not 1AKE. 1AKE has two copies in the asymmetric unit, and chain A was used. Conformational assignments were confirmed against the primary literature (Ping et al. 2013; Onuk et al. 2017; Kubitzki et al. 2008) rather than from PDB titles alone.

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
| conservation_raw | The raw site rate, preserved |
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
| exclude_reason | Semicolon-separated: `no_RSA`, `unmapped`, `conservation_score_undefined`, `gap_occupancy>T` |

Missing residues/atoms in either structure are excluded with documented QC flags; no residue modelling is performed (none were missing in chain A of 4AKE or 1AKE). The primary conservation–RSA analysis uses reference-state RSA (4AKE open); `rsa_closed` and `delta_rsa` are contextual, and ΔRSA is an accessibility change, not an added metric or predictor. Buried < 0.10 / partial 0.10–0.25 / exposed > 0.25; highly conserved = top quartile.

### B4. Residue mapping table

Reference verified **P69441 == 4AKE-A == 1AKE-A (214; residues 1–214 identical)**; reference→structure map `residue_mapping_reference.tsv`.

File: `primary_mapping.tsv` (214 rows; RUN-019). Columns `column_id`, `alignment_column`, `pdb_chain` (A), `pdb_resseq`, `insertion_code`, `aa`, `reference_resnum`, `reference_aa`; reference **P69441 (1–214) ↔ 4AKE chain A** (+1AKE chain A); unmapped/missing excluded with QC; no modelling.

### B5. Functional / dynamic annotation table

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

Summary: 4AKE ρ = 0.995, class agreement 98.1%, κ = 0.968; 1AKE ρ = 0.997, 96.7%, κ = 0.948. Disagreements are borderline. AU contacts affect 21 residues in 4AKE (NMP 30–58; R88, R156, D158, R167) and 7 in 1AKE.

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

### C2. Reproducibility record

- Results compendium for the Results section: `01_sequence_dataset.md`, `02_alignments_and_gap_rule.md`, `03_conservation.md`, `04_solvent_accessibility.md`, `05_annotation.md`, `06_qc_and_reproducibility.md`, `07_hypothesis_tests.md`, `08_sensitivity_analyses.md` (01–06 generated by `compile_results.py`, 07–08 by `goal6_analysis.py`; every value is computed with source checksums)
- Environment specification: `environment.yml` (micromamba/conda, conda-forge + bioconda channels)
- Resolved package versions: `software-versions.md`; explicit lock `conda-linux-64.explicit.txt` (181 packages, including IQ-TREE 3.1.4 and MUSCLE 5.3)
- Run records: `RUN-*.log` + `runs.tsv` (the reported results come from RUN-013 and RUN-014 onward); pre-registration and decision records `gap-occupancy-rule.md`, `analysis-decisions-2026-11-29.md`, `d3-cdhit90-signoff.md`, `d9-review-2026-11-29.md`, `d9-reviewer-assignment.md`, `implementation-approvals.md`, `review-template.md`
- Per-run manifests: `runs.schema.yml` template (tool, version, command, parameters, input/output hashes, timestamps, exit codes)
- Data manifests: `datasets.tsv` (DS-009–DS-013 for the analysis data), `structures.tsv`, schema templates `datasets.schema.yml`, `structures.schema.yml`; independent-review template, reviewer assignment and approval records

All custom scripts are written in Python 3. External CLI tools (CD-HIT [@Fu2012CDHIT], MAFFT [@Katoh2013MAFFT], MUSCLE 5.3 [@Edgar2022MUSCLE5], IQ-TREE 3 [@Wong2026IQTREE3], FreeSASA [@Mitternacht2016FreeSASA], mkdssp [@Kabsch1983DSSP; @Touw2015DSSP]) are called via scripted command lines with parameters recorded in run manifests; there are no web-only primary analyses and no undocumented manual steps in the analysis pipeline.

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

## Appendix E — Supplementary figures

Both figures are produced by `goal9_figures.py` from the same frozen result
tables as the main-text figures, and neither recomputes a statistic. They are
referred to in the Results as Supplementary Figure S1 and Supplementary Figure
S2. The captions below are the authored captions generated with the figures.

![**Supplementary Figure S1. Conservation and solvent accessibility along the adenylate kinase sequence.** Per-residue conservation (upper panel) and RSA (lower panel), both as defined in Figure 1, for the 209 analysed residues of *E. coli* K-12 adenylate kinase (UniProt P69441), with bars coloured by structural domain and the domain architecture shown beneath (CORE: 1–29, 60–121, 160–185, 191–214; NMP: 30–59; LID: 122–159). The dashed line in the lower panel marks the exposed threshold (RSA > 0.25). Triangles mark the 19 conserved-and-exposed residues. The hatched band covers the five residues removed by the pre-registered gap rule (A186, E187, A188, G189, N190), which are excluded from all statistics. All estimates are associations; conservation alone is not evidence of function and no causal interpretation is implied.](S1_per_residue_track.png)

![**Supplementary Figure S2. Residues carrying functional annotation are more conserved than the remainder; residues in the mobile domains are not.** Cliff's δ comparing conservation (as defined in Figure 1) between annotated and unannotated residues, for each testable annotation family, with 95% bootstrap CIs and Benjamini–Hochberg-adjusted q values from a permutation test on δ (10,000 permutations; family of 20 tests). Positive δ indicates greater conservation among annotated residues, and the number of annotated residues is given beside each family label. Membership of the conformational-transition ("dynamics") set is identical to membership of the LID and NMP domains, so that row is a contrast of domain location rather than an independent test of dynamic behaviour, and it overlaps the per-domain analyses in Figure 2; its estimate is δ = 0.147 (−0.011 to 0.304, q = 0.0904). Annotation is drawn from UniProt and the primary literature and is independent of the conservation estimates. Five reference residues (A186, E187, A188, G189, N190) were removed by the pre-registered gap rule (alignment column gap fraction > 0.5) and are not included. All estimates are associations; conservation alone is not evidence of function and no causal interpretation is implied.](S2_annotation_effects.png)
