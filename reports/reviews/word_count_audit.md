# Word-count audit — 2026-12-02

Prose only; figure captions and table bodies excluded by the owner's decision
(`word-count-budget-2026-12-02.md`). Final draft sha256 `0bd5f50b9f2175d5…`.

| Section | Before | After | Change | Target | Status |
|---|---|---|---|---|---|
| Methods | 3,761 | 1,196 | -2,565 (-68%) | 800–1,200 | met |
| Results | 2,912 | 2,000 | -912 (-31%) | 1,500–2,000 | met |
| Discussion part | 2,486 | 1,667 | -819 (-33%) | ~60% of chapter | met |
| Future Research Proposal | 490 | 1,107 | +617 (+126%) | ~40% of chapter | met |

Discussion chapter total 2,774 words (target 2,000–3,000), split 60% Discussion / 40% Proposal (target 60/40).

## Where the Methods words went

Methods lost 2,565 words. None was deleted from the project: the SASA cross-check
table moved to Appendix B, and the ModelFinder BIC ranking, model-agreement
figures, CD-HIT command, residue-mapping chain, pre-registered implementation
choices, post-hoc protocol and resolved software versions moved to a new
Appendix C3. A token-level diff of every parameter, threshold, identifier and
version named in the old Methods found 36 absent from the document immediately
after the cut and 2 after the Appendix work — both decision-record filenames
that the earlier register pass had deliberately converted to prose pointers.

## Verification

- Every numeric value reported in the previous Results survives in the new document.
  Five odds-ratio confidence intervals and two enrichment factors were lost during
  compression and were restored; the thesis states that intervals are the primary
  quantities, so reporting an odds ratio without one would have contradicted it.
- LaTeX fences balanced; no cited-but-undefined BibTeX keys; markdown tables
  pipe-consistent; all seven figure files resolve; no duplicate headings; the five
  title-page placeholders are unchanged.
