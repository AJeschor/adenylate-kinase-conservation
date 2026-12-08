# Changelog — `fifth_draft.docx` → `fifth_draft_revised.docx`

Date: 2026-12-03. Source: `manuscript/fifth_draft.docx` (unmodified).
Scripts: `restructure_guide.py`, `embed_svg.py`.

Verified after the rewrite: **0 of the source document's text lines are missing**,
all 7 figures and their captions are intact, all 12 original tables survive, and
all 4 original `[TO BE COMPLETED]` placeholders are preserved. No research
content, number, citation, figure or appendix was altered.

## Structure (guide items 4, 7, 13, 14)

Structure chosen: **option (a) — three Parts**, stated here as item 13 requires.

| Part | Contains |
| --- | --- |
| Part I — Critical Literature Review | Introduction & Literature Review, with its four thematic subsections and the research gap |
| Part II — Research Proposal | Research questions, Research objectives, Hypotheses, Proposed methodology, Expected outcomes, Potential limitations, Project timeline, Future research proposal |
| Part III — Executed Study | Methods, Results, Discussion, Conclusion |

- Three `Heading 1` Part titles inserted, each with a short orienting paragraph.
- `Research questions`, `Research objectives` and `Hypotheses` moved out of the
  Introduction into Part II. `Future research proposal` (and its three horizon
  subsections) moved out of the Discussion into Part II.
- Chapters inside the Parts demoted one heading level; the contents field was
  widened from `\o "1-2"` to `\o "1-3"` so subsections still appear.
- `Discussion & Future Research Proposal` renamed to **`Discussion`**, because
  the proposal it named is now in Part II. This is the only heading reworded.
- Part II opens by stating that everything in it was fixed before any result was
  seen; Part III opens by stating that it reports executed, not proposed, work
  (items 9 and 14).

## Front matter (items 1, 2)

- **List of Figures** and **List of Tables** added as *generated* Word fields,
  not typed lists. The List of Figures reads the `Image Caption` style; the two
  table captions were restyled to a new `Table Caption` style so the List of
  Tables can read them.
  **Action required:** open in Word, select all and press F9 to populate them.
- Existing title page, Abstract, Table of Contents and List of Abbreviations
  kept unchanged.

## Part II additions (items 9, 10, 11, 12)

- **Proposed methodology** — states the design, datasets and statistical models,
  and says plainly that the methodology was pre-registered and has been executed
  in full, with no simulation study proposed or performed. References Equations
  1, 2 and 4.
- **Expected outcomes** — the predictions made of H1, H2 and H3 before any
  analysis was run, with an explicit note that Part III reports what was
  observed, which was not in every case what was expected.
- **Potential limitations** — the four limitations anticipated at design stage
  (non-independence, single-structure accessibility, partial circularity of the
  enrichment test, single-family scope), pointing to Part III for those actually
  encountered.
- **Project timeline** — 13 phases: 8 completed, dated from the run manifest,
  and 5 proposed, left undated.

## Formatting (items 17, 18, 19)

- **Four numbered displayed equations**, centred with right-aligned numbers on a
  tab stop, referenceable as `(Equation N)`:
  1. conservation = −(empirical-Bayes posterior-mean site rate)
  2. RSA = SASA ÷ MaxASA
  3. ATP + AMP ⇌ 2 ADP
  4. H2 family size = 5 + (5 × 3) = 20 tests
- **342 monospace runs** across 63 distinct tokens — software (`IQ-TREE`,
  `MAFFT`, `FreeSASA`, `CD-HIT`, `mkdssp`, `PyMOL`, `ConSurf`, …), parameters
  and model strings (`Q.YEAST+I+G4`, `L-INS-i`, `--auto`, `-seed 20261129`, …),
  identifiers (`P69441`, `4AKE`, `1AKE`, `PF00406`, …), the gene name `adk`, and
  record identifiers (`RUN-NNN`, `DS-NNN`, `STR-NNN`). Headings were skipped.
- **Vector figures:** each of the 7 figures now carries an **SVG** alongside its
  PNG, via the `svgBlip` extension. Word 2016+/365 renders the SVG; older Word
  and LibreOffice fall back to the PNG. The SVGs are conversions of the
  provenanced `figures/*.pdf`; no figure was regenerated and no analysis re-run.

## Not done, and why

1. **Item 2 — title-page values not filled.** Item 2 asks for supervisor, second
   reader, submission date and copyright year; the OUTPUT block forbids
   fabricating supervisor info and dates. The two instructions conflict. All
   four remain `[TO BE COMPLETED]`; I have no source for any of them.
2. **Item 19 — F3 cannot be vector.** `F3_structures.pdf` contains 3 embedded
   raster images because its panels are PyMOL renders. Its SVG therefore wraps
   raster content. A molecular cartoon cannot be re-rendered as true vector.
   The panels are 1800 × 1800 px, so the composite holds about 150 dpi across
   15 inches — adequate for a poster viewed at normal distance, short of print
   standard. Raising it requires re-running PyMOL at a larger ray size, which is
   a new run needing a manifest record, and whose output is not byte-reproducible.
3. **Item 17 — some listed items are not equations.** `Q.YEAST+I+G4` is a model
   name; Cliff's δ, Spearman ρ, BH-FDR and the enrichment odds ratio are named
   statistics, not displayed relations. These were monospaced under item 18
   rather than set as equations.
4. **Item 12 — timeline phases are stage codes.** The manifest files runs under
   codes `A`–`I` and defines no human-readable phase names; the repository has no
   legend mapping them. Naming the phases would have meant inventing those names,
   so each row carries the stage code with its run-id range, traceable to
   Appendix C2. The dates also cover computational execution only (2026-11-29 to
   2026-12-02) — there is no timestamped record of reading, design or writing, so
   no thesis-year schedule could be reconstructed.
5. **Items 1 and 20 — caption numbers stay literal.** A fully generated list
   would need `SEQ` fields in the captions, which would renumber the figures and
   break the in-text cross-references (`Figure 5a` and the rest). The generated
   lists read the caption *styles* instead, leaving the numbering as authored.
6. **Items 5, 6 and 7 conflict over the hypotheses.** Item 6 lists research
   questions, objectives and hypotheses under Part I; item 7 assigns the same
   sections to Part II. I followed item 7 and the GUIDE, which places research
   questions and hypotheses in Part II. `Significance of the study` was left in
   Part I, as the GUIDE's Part II list does not include it.
7. **Appendix tables are uncaptioned**, so the List of Tables covers Tables 1
   and 2 only. Adding captions to appendix tables would mean writing new content.
