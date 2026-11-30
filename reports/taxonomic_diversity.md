# Taxonomic diversity — CD-HIT-90% analysis set (objective 1, finding 8)

**Date:** 2026-11-29. Computed from `data/processed/curated_adk_v1_nr90_ref.fasta`
(analysis set) + raw UniProt TSV `data/raw/uniprot_bacterial_adk_reviewed_20261129-075011.tsv`.
**Reproducible** (organism name + `Organism (ID)` from UniProt; no lineage table).

## Counts
- **Analysis set n = 278**: CD-HIT-90% reps (277) + reference-forced **P69441**.
- **Distinct organism names = 278.**
- **Distinct organism IDs (taxid) = 278.**
- **Distinct genera = 207.**
- **No single-clade dominance:** most common genus *Clostridium* = 8 (~2.9%);
  next *Prochlorococcus* = 6; *Corynebacterium* = 6. Bacteria-wide spread.
- P69441 (E. coli K12, taxid 83333) present; reference-forced.

## Underlying CD-HIT-90% set
- **CD-HIT-90% → 277 representatives** from 389 curated (pilot 90→277/80→224/70→167).
- **P69441 is NOT itself a CD-HIT-90% cluster representative**; it is a member
  of **Cluster 138** (representative **A4W7F8**, E. coli; P69441 at **95.79%**
  identity). It is in the **curated 389** pool. Reference-forcing appends it
  (scripted, documented; `scripts/ensure_reference.py`) → **278**.
- Pre-CD-HIT sensitivity pool = curated **389**; CD-HIT-70% sensitivity
  (167 cluster reps; +P69441 → 168) **generated 2026-11-29**
  (`data/processed/sensitivity/`, DS-005/006, RUN-010); its taxonomic diversity has not been tabulated.

## Caveats (honest)
- "Taxonomically diverse" **verified at organism + genus level**; **full clade/
  phylogenetic tree not built**; taxonomy strings from UniProt.
- **CD-HIT-90% reduces sequence redundancy but does NOT guarantee taxonomic
  spread or phylogenetic independence.** Representatives are **not assumed
  phylogenetic independence**; conservation scoring is **phylogeny-aware**;
  sensitivity = CD-HIT-70% + full pre-CD-HIT pool; phylogenetic non-independence
  is a stated limitation.
- Objective ~30–50 not re-imposed; **CD-HIT-90% + reference-forcing (277→278)**
  per revised objective 1.
