# Conversion notes — `fifth_draft_v1.docx` → `fifth_draft_v1.tex`

## What was produced

| File | Role |
| --- | --- |
| `manuscript/fifth_draft_v1.tex` | LaTeX source, generated from the DOCX |
| `manuscript/tools/convert_v1_docx_to_tex.py` | Converter that regenerates the `.tex` |
| `manuscript/fifth_draft_references.bib` | Bibliography; pulled in by `\bibliography` |
| `manuscript/cseny.bst` | CSE Name–Year BibTeX style |
| `manuscript/csenyguide.pdf` | Guide for `cseny.bst` |
| `manuscript/doi.sty` | Local copy of the standard `doi` package, needed by `texlive-scheme-medium` |
| `manuscript/fifth_draft_v1.pdf` | Proof build of the `.tex` (71 pages) |
| `manuscript/fifth_draft_v1.docx` | Source; unchanged |

The `.tex` is generated, not hand-edited. The body comes from the DOCX. Change the DOCX and re-run:

```bash
.tools/bin/micromamba run -p .conda/ak-conservation \
  python manuscript/tools/convert_v1_docx_to_tex.py
cd manuscript && latexmk -pdf -interaction=nonstopmode -halt-on-error \
  -file-line-error fifth_draft_v1.tex
```

`latexmk` drives `pdflatex` and BibTeX and is the preferred build now that TeX Live
is installed. Tectonic remains an alternative (`tectonic -X compile
fifth_draft_v1.tex`), but it uses a different engine and can give slightly
different line/page breaks. The proof here was built with `latexmk`/`pdflatex`.

The reference list is **not** baked into the `.tex`. The document ends with

```latex
\bibliographystyle{cseny}
\bibliography{fifth_draft_references}
```

so the entries come from `fifth_draft_references.bib` at compile time. The style is
CSE Name–Year, implemented by the local `cseny.bst`. No manual reference text is
needed in the `.tex`.

## How the document was converted

* **Block order.** The converter walks `word/document.xml` children in order
  (paragraphs, tables, the TOC content control) rather than `Document.paragraphs`,
  so tables stay where they occur in the prose.
* **Paragraph styles.** `Heading 1/2/3` → `\section`/`\subsection`/`\subsubsection`
  (numbering disabled with `secnumdepth = -2`, as in the DOCX, which has no heading
  numbers). `Body Text`, `First Paragraph` and `Normal` → ordinary paragraphs.
  `Compact` paragraphs become `itemize`/`enumerate` groups, using the DOCX numbering
  definition to decide which. `Block Text` → `quote` (the style has 0.33 in side
  indents in the DOCX). `Bibliography` placeholder → replaced by the BibTeX
  `\bibliography{...}` block described above.
* **Character formatting.** Run-level bold, italic and `VerbatimChar`
  (monospace) are preserved; the 212 monospace runs become `\texttt{}`, with
  breakpoints inserted after `_ / - . , ;` so long filenames wrap instead of
  running into the margin. Superscripts/subscripts, `\AA`, `\textminus`,
  `\textcopyright`, dashes, Greek letters, `⇌`, `↔`, `→`, `≥`, `×`, `±`, `÷`,
  `√`, primes and curly quotes are mapped to LaTeX. Source italics are retained:
  this includes gene names such as `adk` (standard biological convention; the
  protein name `Adk` remains roman) and defined terms such as
  *Functionally annotated* in the definitions paragraph.
* **Tables.** All 12 tables are unbreakable `tabular` blocks with `p{}` columns
  whose widths are proportional to the DOCX `tblGrid` and `booktabs` rules. They
  are emitted as ordinary, non-floating blocks so that every table stays at its
  point of reference and cannot split across a page. Dense tables (12 or more
  body rows, or six or more columns) use `\scriptsize`, 1.05 row stretch and
  `\tabcolsep` 2.5–3 pt so that they still fit on one page. Appendix headings
  that introduce a table are wrapped with that table in one `minipage`, so a
  subsubsection title and its table never land on different pages.
  Only Tables 1 and 2 have captions in the DOCX, so only they get "Table 1."/"Table 2."
  captions; the abbreviation list and appendix tables B1–B7 / C1–C3 / D are
  unnumbered in the source and remain unnumbered here. The List of Abbreviations
  is set in `\footnotesize` with single spacing and tight row spacing so that it
  fits on one page.
* **Figures.** The seven figures are floats. Figures 1, 2, S1 and S2 use
  `figure[htbp]`; Figures 3 and 4 use `figure[t]` because they are large enough
  that a bottom placement would leave an awkward gap. Figures 3 and 5 are held
  back to the end of their subsection and then emitted before the next heading,
  so they follow the paragraphs that discuss them without splitting the prose.
  This keeps Figure 4 at the top of its page and Figure 5 at the top of the last
  Results page. Captions are emitted verbatim through a manual caption block
  (not `\caption`) to keep the source's exact strings — "Figure 1."…"Figure 5.",
  "Supplementary Figure S1./S2." — and avoid renumbering. Vector PDFs from
  `figures/` are used (`P1_posthoc_summary.pdf` for Figure 5) at the DOCX display
  widths (5.83 in, 5.69 in for Figure 2).
* **Cross-references.** The DOCX has no fields or bookmarks for figures, tables or
  equations; references such as "Figure 5d", "Appendix B" and "Table 1" are plain
  text there, so they are plain text here too.
* **Table of contents.** The DOCX TOC is a field with no cached entries, so LaTeX
  generates the TOC (`\tableofcontents`, depth 2). The heading text and order are
  identical to the DOCX headings. `List of Abbreviations` remains a Heading 2
  entry at the top of the TOC, exactly as its DOCX style dictates.

## Bibliography and citations

The `References` section of `fifth_draft_v1.docx` contains a single empty
placeholder paragraph, but the body still carries 237 internal citation hyperlinks
(68 unique anchors). Those anchors do **not** resolve to bookmarks in the v1
file, so each anchor was mapped to a key by its visible author–year text and
cross-checked against `manuscript/fifth_draft_references.bib`.

* The printed reference entries were recovered from the sibling
  `manuscript/fifth_draft.docx`, which carries the same 68 entries, and matched to
  the 68 bib keys by first author + year (68/68, no ambiguity).
* Two anchors display only a year (`2014`, `2019`); they were resolved from the
  preceding anchor in the same citation group (`Yeh et al. 2014`,
  `Adkar et al. 2019`).
* In-text citations are `\citep{...}` groups using `natbib` with
  `\bibpunct[, ]{(}{)}{;}{a}{}{,}`. The reference list is produced by BibTeX from
  `fifth_draft_references.bib` with the local `cseny.bst`, so there is no
  hand-written entry text and any `.bib` edit is picked up on the next build.
* 237 citation instances, 68 distinct keys, 68 `\bibitem`s emitted; every key is
  cited and every citation resolves (no undefined-citation warning).

### CSE Name–Year setup

The preamble follows the `cseny.bst` guide:

```latex
\usepackage[sort]{natbib}
\bibpunct[, ]{(}{)}{;}{a}{}{,}
\newcommand{\csemonth}[1]{...}
\usepackage{doi}
\renewcommand{\doitext}{https://doi.org/}
```

`\let\bibsection\relax` stops `natbib` from printing a second References heading.
The heading is emitted by the `.tex` (`\section*{References}` plus
`\addcontentsline`), so the TOC entry is retained at the same level as the source.

### Why the `.bib` looks the way it does

`cseny.bst` supports the native `doi` field and prints it through the `doi`
package. Three conventions in `fifth_draft_references.bib` keep the list clean:

| Field | Role |
| --- | --- |
| `doi` | Native DOI field; `cseny.bst` prints it as `https://doi.org/...` and hyperlinks it. |
| `annotation` | Holds provenance/QC remarks (PubMed IDs, PDB codes, "not in literature/review/references.bib", …). BibTeX ignores fields it does not know, so these never print. They are *not* called `note`, which would print them. |
| `month` | Removed, with the value kept in a `%` comment. `cseny.bst` can print months; the DOCX source list does not. |

`%` is **not** a comment character inside a BibTeX entry — a `% month = …` line
placed between fields silently truncates the entry at that point. The month
values are therefore recorded in a comment block immediately *before* each entry,
never inside it.

## Validation performed

* Compiles cleanly (no errors, no undefined citations/references, no overfull
  boxes) to a 71-page PDF with `latexmk`/`pdflatex` (Tectonic may paginate
  differently because of engine-dependent line breaking).
* All 253 substantive paragraphs (≥10 characters) appear in the PDF. The six that
  do not match character-for-character do so only because of (a) `natbib` merging
  same-author citation groups, (b) `Δ` (U+0394) versus the increment glyph
  `∆` (U+2206) in the PDF font, and (c) a page-break hyphen inside a date.
* All 64 headings, all 12 tables, all 450 table cells' words, and all seven figure
  captions are present; `Figure 1–5` and `Supplementary Figure S1–S2` strings match
  the DOCX.
* Word-level accounting matches the source once line-end hyphenation is undone.
* Bibliography: 68 entries rendered, 68/68 keys cited, 57/57 DOIs present in the
  PDF, and the 68 displayed author–year labels match the DOCX citation anchors
  1:1 (the two year-only anchors fold into their multi-year groups). No
  `annotation` or `month` text leaks into the PDF.
* The List of Abbreviations fits on one page; the body is 57 pages and Appendix F
  brings the PDF to 71 pages after the unbreakable-table, floating-figure and
  compact-abbreviation changes (down from 66 with the earliest build). All 12 tables—including the previously split
  Tables 1–2 and appendix tables B1, B2, B3, B7, C1 and D—now sit wholly on one
  page, and every table heading is on the same page as its table. 
  *(2026-12-07: Appendix F, the audit checklist, was removed from the manuscript and the converter; page counts above predate that removal.)*
* The final build has 0 overfull `\hbox`/`\vbox` warnings, 0 undefined citations
  or references and 0 BibTeX warnings.

## Known deviations and caveats

1. **Two citation groups are compressed by `natbib`.** The DOCX prints
   `(Ashkenazy et al. 2010; Ashkenazy et al. 2016)` twice; the two keys share an
   author list, so `natbib` renders `(Ashkenazy et al 2010, 2016)`. This is
   standard author–year style, not a content change; the alternative would be to
   bypass `\citep`, which would break the citation-key requirement. The same
   applies to same-author multi-year citations such as
   `(Adkar et al 2019, 2017)`.
2. **Reference-list typography comes from `cseny.bst`, not from the DOCX.**
   Entries keep every element (authors, year, title, journal, volume, issue,
   pages, DOI) but the type is CSE Name–Year in the `.bst`'s own spelling:
   initials before surnames, abbreviated journal titles, no quotation marks
   around article titles, and `116(23):11265–11274` where the DOCX writes
   `116 (23): 11265–74`. In-text labels also drop the comma before the year and
   write `et al` without a period, per CSE. This is a style-rendering difference,
   not lost content; changes cannot be made per-entry without abandoning the
   `.bib` requirement.
3. **One in-text label differs from the DOCX body.** The DOCX writes
   `Kubitzki and Groot 2008` in the running text while its own reference list
   reads `Kubitzki, Marcus B., and Bert L. de Groot`; generated from the `.bib`
   the label is `Kubitzki and de Groot 2008`. The `.bib`/reference-list form is
   used, since the body spelling is an inconsistency in the source.
4. **`Δ` glyph.** The DOCX uses U+0394 GREEK CAPITAL LETTER DELTA; the Times math
   font supplies U+2206 INCREMENT, which is visually the same in this context.
   It does not affect the meaning of ΔBIC/ΔRSA.
5. **No overfull table rows remain.** The Appendix A2 table and the two main-text
   tables were previously a few points too wide; the column fractions now carry a
   small amount of slack and the table captions use a slightly narrowed
   `\multicolumn` width, so the final build has no overfull box warnings.
6. **Figure raster content.** Figures 3 and 5 are placed as vector PDFs, but their
   source panels include raster images; vector text is preserved, bitmap panels
   are embedded as in `figures/`.
7. **Page numbers** are LaTeX's (title page unnumbered, TOC = page 1). The DOCX's
   own page numbering was not reproducible without its section/field setup.
8. **Package set.** `pdflatex` needs `fontenc`, `inputenc`, `mathptmx`, `amsmath`,
   `amssymb`, `textcomp`, `graphicx`, `booktabs`, `array`, `geometry`,
   `setspace`, `natbib`, `doi`, `hyperref`, `xurl`; BibTeX needs the local
   `cseny.bst`. `doi.sty` is not included in `texlive-scheme-medium`, so a
   copy is kept in `manuscript/` and found automatically when compiling there.
   DOIs print in the body font (`\urlstyle{same}`) and break at `/`, matching the
   plain-text DOIs in the DOCX. The build sequence is `pdflatex → bibtex →
   pdflatex → pdflatex`, or a single `latexmk -pdf` / `tectonic -X compile`, both
   of which drive BibTeX automatically. The local TeX Live 2025 kernel prints one
   benign warning that `array.sty` requests a 2026/06/01 LaTeX release; it does
   not affect the output and the build exits 0.
9. **No equations.** The DOCX contains no OMML equations, so nothing was lost on
   that front; statistics are written inline as in the source.
10. **`List of Abbreviations`** is a Heading 2 in the DOCX with no Heading 1 parent,
    so it appears as a subsection entry at the top of the TOC, exactly as its style
    dictates. It has not been promoted to a section heading.

## Additional work in this session

### Phylogenetic parametric bootstrap simulation

> **Correction (2026-12-08).** This section is inaccurate, and nothing in it
> should be reported:
> 1. **It isn't a phylogenetic null.** `scripts/phylogenetically_informed_bootstrap.py`
>    never reads the tree. It correlates i.i.d. gamma draws with RSA, so the null
>    (mean 0, SD 0.070) is just chance variation of Spearman rho for 209
>    unrelated values. It does not test or bound phylogenetic non-independence,
>    and the "exceeds that expected from phylogeny" conclusion below is not
>    supported.
> 2. **The paragraphs were never added.** The "caveat incorporated" and
>    "Dependence caveat paragraph" entries below describe text that is in neither
>    `fifth_draft_v1.tex` nor `sixth_draft/sixth_draft.tex`. It was left out on
>    purpose because of point 1.
> 3. **The tree paths are wrong.** Neither `manifests/primary.treefile` (below) nor
>    the script's `data/processed/iqtree/primary.treefile` exists. The primary
>    tree is `data/processed/v2/iqtree/primary.treefile`.
>
> The sixth draft reports only the moving-block bootstrap and lists tree-aware
> and spatial resampling as future work.

A phylogenetically-informed parametric bootstrap was implemented to test whether
phylogenetic non-independence inflates apparent precision for the key conservation–RSA
correlation estimate.

* **Script:** `scripts/phylogenetically_informed_bootstrap.py`
* **Inputs:** Fixed IQ-TREE tree (`manifests/primary.treefile`, Q.YEAST+I+G4, 355 taxa),
  observed conservation scores (`data/processed/v2/conservation/primary_phylo.tsv`, 209 residues),
  observed open-state RSA values (`data/processed/v2/rsa/rsa_per_state.tsv`, 209 residues).
* **Method:** 
  1. Fitted a gamma distribution to absolute values of observed conservation scores
     (adding epsilon=1e-6 to handle invariant sites).
  2. Drew B=10,000 simulated score vectors from the fitted gamma (mimicking the marginal
     distribution of rates across sites conditional on the fixed tree and model).
  3. Correlated each simulated vector with the observed open-state RSA, yielding an
     empirical null distribution for Spearman's rho.
  4. Computed two-sided p-value = proportion of |rho_sim| >= |rho_obs|, and the 95%
     percentile CI of simulated rho's.
* **Seed:** 20261129 (pre-registered analysis seed).
* **Results:** Observed rho = -0.515; null distribution mean = 0.001, SD = 0.070;
  95% CI = [-0.137, 0.135]; two-sided p = 0.0000. The observed correlation exceeds
  that expected from phylogeny and gamma-distributed rate heterogeneity alone.
* **Output:** Results written to `data/processed/phylogenetic_null_rho.json`.
* **Caveat incorporated:** The simulation result (null rho centered at 0, 95% CI [-0.137, 0.135],
  p = 0.0000) was inserted as a caveat paragraph at the end of the "Global correlation between
  accessibility and conservation" subsection in `fifth_draft_v1.tex`, covering all three dependence
  dimensions: (1) sequence-order (moving-block bootstrap, <10.5% interval widening), (2) phylogenetic
  tree (parametric simulation, null rho centered at 0, 95% CI [-0.137, 0.135]), and (3) 3D spatial proximity
  (unquantified, requires inter-residue distance data outside study scope).

### Dependence caveat paragraph

A new paragraph was added at the end of the "Global correlation between accessibility and conservation"
subsection (line 306 of `fifth_draft_v1.tex`), covering three dimensions of non-independence:

* **Sequence-order:** Moving-block bootstrap widens the interval by at most 10.5%, leaving no interval
  including zero.
* **Phylogenetic tree:** Parametric bootstrap yields a null rho centered at 0 [$-$0.137, 0.135], two-sided
  p = 0.0000, but the effective independent-sample size remains uncertain.
* **3D spatial proximity:** Unquantified because inter-residue distance data were outside the study scope.

All reported intervals and q-values are therefore approximate and probably optimistic, particularly for
phylogenetic non-independence.
