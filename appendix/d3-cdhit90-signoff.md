# D3 sign-off record — CD-HIT-90% primary redundancy reduction

**Decision:** D3 (CD-HIT primary threshold), per revised objective 1.
**Status:** VALUE FINALISED; **human sign-off obtained** (approval given);
applicable checklist items checked. Approver recorded as Alex.
**Approval given:** user instruction **"Step 1: approval given"** + **"you have
my permission to check off Sign-off checklist where applicable"** (recorded;
date 2026-11-29).
**Date (record created):** 2026-11-29
**Date (approval recorded):** 2026-11-29
**Recorded by:** AI agent, on instruction of project owner
**Approver (human):** Alex
**Approval evidence / reference:** user message "Step 1: approval given" +
"permission to check off Sign-off checklist where applicable" (this
conversation; 2026-11-29). Not externally verifiable by the agent; recorded
faithfully.

## Decision content (value finalised + approved)

- **Primary:** CD-HIT v4.8.1 at **90% sequence identity (CD-HIT-90%)**;
  objective 1; one cluster representative per cluster; exact count recorded per
  run.
- **Pilot (389 curated seqs):** 90% → 277 clusters; 80% → 224; 70% → 167.
- **Current pilot result:** ~277 representatives (see `manuscript/methods.md`;
  `data/processed/curated_adk_v1_nr90.fasta`; `*_cdhit90.clstr`).
- **Reference organism** E. coli K12 / P69441 used for explicit structure mapping; **NOTE: P69441 is NOT itself a CD-HIT-90% representative** (cluster 138 member; rep A4W7F8; 95.79%); it is in curated 389; reference-forced → analysis set 278 (`scripts/ensure_reference.py`).
- **Sensitivity (prespecified; approved):**
  - **CD-HIT-70%** output; and
  - **full curated pool = pre-CD-HIT sensitivity dataset** (389-sequence
    curated set after D2 filters, before CD-HIT; exact-sequence duplicates
    removed in D2; near-duplicates NOT removed); distinct dataset; recorded
    separately.
  - **CD-HIT-80%** pilot recorded.
- **Caveat (acknowledged):** CD-HIT-90% reduces sequence redundancy but does
  **not** guarantee taxonomic spread or phylogenetic independence; taxonomic
  diversity verified and reported (`reports/taxonomic_diversity.md`); conservation scoring phylogeny-aware; no
  separate ~30–50 subset.
- **Scope unchanged:** conservation + accessibility + interpretation; no
  additional structural metrics; no docking; no predictive modelling.

## Sign-off checklist (human)

- [x] Primary = CD-HIT-90% (objective 1) approved.
- [x] Sensitivity = CD-HIT-70% + full pre-CD-HIT pool (389) approved; 80%
      pilot noted.
- [x] Full curated pool definition (pre-CD-HIT; 389; D2-only) confirmed.
- [x] Caveat acknowledged.
- Approver: Alex  Date: 2026-11-29   Notes: approval given per user
  instruction; applicable items checked.

> Not asserted by the AI agent independently; recorded faithfully from the
> explicit human approval. Approver name can be added without changing the
> decision.
