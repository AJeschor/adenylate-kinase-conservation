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
