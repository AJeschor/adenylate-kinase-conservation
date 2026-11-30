# Pre-registration record — gap/occupancy exclusion rule (Goal 4 step 5; Goal 6; Goal 7)

**Decision:** approved by the project owner, 2026-11-29. The owner chose "> 0.5 primary" from the options presented in the agent conversation. Recorded by the AI agent; the approval is not independently verifiable beyond that record.
**Approver:** Alex  **Date:** 2026-11-29
**Timing:** set before any statistical test was run. Gap fraction is an alignment property, not an outcome variable. The only information shown when choosing was the number of reference residues each candidate cut-off would exclude (table below); no conservation–RSA association had been computed.

## Rule

- **Gap fraction** of an alignment column = (number of sequences with a gap or a non-standard character at that column) / (number of aligned sequences). This is the `gap_occupancy` column of `data/processed/conservation_mapped.tsv`, computed by `scripts/goal4_conservation.py`.
- **Primary analysis:** a P69441 reference residue is **excluded from all Goal 6 statistical tests** when its column's gap fraction is **> 0.5**.
- **Pre-registered sensitivity analyses (Goal 7):** cut-offs **> 0.3** and **> 0.2**.
- Excluded residues **stay in all tables**, flagged with `gap_excluded=yes` and `exclude_reason=gap_occupancy>T`. Gap fraction is reported for every residue.
- For the alignment-tool and redundancy-threshold sensitivity alignments (MUSCLE, CD-HIT-70%, full pool), the same cut-off is applied to **each alignment's own** gap fractions.

## Effect on the primary MAFFT alignment (278 × 316; 214 reference residues)

| Cut-off | Excluded | Residues |
|---|---|---|
| **> 0.5 (primary)** | **5** | A188, G189, N190, T191, K192 |
| > 0.3 (sensitivity) | 16 | V135–P140, K145–T149, A188–K192 |
| > 0.2 (sensitivity) | 35 | V125–P140, V142–T155, A188–K192 (almost the whole LID insertion) |

**Interpretive caveat (must be reported):** in the LID insertion (about residues 125–155), 10–50% of sequences have gaps, because short-LID Adk variants lack the insertion. Under the primary rule these residues are retained, but their conservation is estimated from long-LID sequences only. LID conclusions should be read with this in mind and checked against the 0.3 and 0.2 sensitivity analyses.

## Implementation

- `scripts/goal4_iqtree_conservation.py`: `GAP_EXCLUSION_THRESHOLD = 0.5`, `GAP_SENSITIVITY_THRESHOLDS = (0.3, 0.2)`. Adds `gap_occupancy` and `gap_excluded` columns. Option `--gap-threshold`.
- `scripts/goal5_rsa.py`: imports the same constant. In `conservation_rsa_combined.tsv`, `included` and `exclude_reason` now combine four reasons: no RSA, unmapped, `conservation_score_undefined`, and gap exclusion. Rows without a conservation score are no longer marked `included=yes`; they are flagged so the open invariant-site scoring decision cannot be hidden.
- Tested 2026-11-29 on scratch copies, with outputs on disk unchanged: 195 / 184 / 165 residues included at > 0.5 / > 0.3 / > 0.2, plus 14 flagged `conservation_score_undefined` in each. The provisional outputs in `data/processed/` gain these columns the next time the pipeline is re-run.
