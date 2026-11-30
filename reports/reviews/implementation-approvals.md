# Implementation approvals (recorded 2026-11-29)

Per user instruction: **"Proceed with the prespecified defaults above (no added
complexity). approved D4 + finish D5 + approved D6/D7 + name annotation sources
+ assign D9, then run Goal 3."** Recorded faithfully; not independently
verifiable by the agent.

**Prespecified defaults applied; no added methodological complexity.**

## D3 (recap; signed off previously)
CD-HIT-90% primary; sensitivity CD-HIT-70% + full pre-CD-HIT pool (389);
CD-HIT-80% pilot; full pool pre-CD-HIT; sign-off `d3-cdhit90-signoff.md`.

## D4 — APPROVED (+ reference)
- Pair **4AKE (open, apo) + 1AKE (closed, AP5A)**, E. coli K12, **chain A**.
- **Reference structure = 4AKE open apo chain A** (primary reference-state RSA).
- Ligands removed for SASA; original ligand state recorded; missing excluded;
  **no modeling**; **altloc** policy (1AKE R167 altloc A selected; documented;
  primary reference 4AKE has none); 1AKE = AP5A (PDB component AP5); AMP+AMPPNP
  closed = 1ANK not 1AKE.
- **4AKE resolution 2.20 Å; 1AKE 2.00 Å**; chains 1-214 complete; no missing
  residues/atoms; 1AKE two copies in AU, chain A used.
- Structures downloaded + SHA-256 + provenance: `data/reference/structures/`
  (4AKE/1AKE .pdb + .cif); manifest `manifests/structures.tsv` STR-001/STR-002;
  schema `manifests/structures.schema.yml`. **Goal 3 executed.**

## D5 — metric resolved + FINISHED (params + mapping locked)
- Metric **phylogeny-aware primary + Shannon baseline** (already resolved).
- **Alignment tool + params locked:** **MAFFT v7.526**, **`--auto`**,
  deterministic, single-threaded, raw MSA preserved, version + params recorded;
  sensitivity MAFFT vs MUSCLE.
- **Residue-mapping rule locked:** explicit `column_id → pdb_chain(A) →
  pdb_resseq → insertion_code → aa`; reference **P69441 (1-214)** ↔ **4AKE
  chain A** (+1AKE chain A second state); unmapped/missing excluded + QC;
  mapping confidence; gap/occupancy pre-registered; no modeling. Output table
  `data/processed/residue_mapping.tsv` (to be produced in Goal 4).

## D6 — APPROVED
SASA **FreeSASA v2.2.1 + mkdssp/DSSP v4.6.1 cross-check**; fixed probe
radius/algorithm; **Tien MaxASA**; RSA=SASA/MaxASA [0,1]; primary **reference-
state RSA (4AKE)**; second-state 1AKE + **ΔRSA=RSA_open−RSA_closed** contextual-
only; buried <0.10 / partial 0.10–0.25 / exposed >0.25; highly-conserved top
quartile; sensitivity (thresholds, MaxASA, state, reference); no extra metric.

## D7 — APPROVED (+ pre-registration)
H1 Spearman + Mann–Whitney U (effect size + CI); H2 permutation/non-parametric
annotated-vs-remaining + enrichment; H3 accessibility-sufficiency (no predictive
models); **BH-FDR**; confounder policy (domain + gap occupancy + annotation
strata only); prespecified thresholds; **no additional structural metrics; no
docking; no predictive modelling**; record every test; assumption checks.

## Annotation sources — NAMED (evidence-tiered; no computed inference)
See execution_steps Goal 4 + methods + Appendices. **UniProtKB P69441**
(snapshot `data/reference/P69441_uniprot.json`; verified 2026-11-29):
**Binding site** (ATP 10-15,119,123,132-133,200; AMP 31,36,57-59,85-88,92,156,167;
ChEBI 30616/456215); keyword ATP-binding/Nucleotide-binding; PROSITE PS00113;
Pfam PF00406(+PF05191); FUNCTION + CATALYTIC ACTIVITY EC 2.7.4.3; **NOTE: no
ACT_SITE feature on P69441** (catalytic from FUNCTION + literature);
**Mutagenesis** (P9G no loss; G10V no loss; K13Q drastic; PubMed
2223776/2844237/8451239; **no UniProt Variant set**); **Modified residue**
K192 N6-acetyllysine (PubMed 18723842); **Region NMP 30-59 / LID 122-159 +
CORE**; **INTERACTION** P0A8T7(rpoC)/P77806(ybdL) + BioGRID/IntAct/DIP/STRING/
FunCoup; domain comment PubMed 8805521; **PDB 1AKE/4AKE/1ANK** contacts (as
annotation only); **conserved motifs + characterised mutations + conformational
hinges/transitions literature** (named keys); **evidence tiers**; **cross-
species mapping**; `not_assessed` fallback; **no computed-contact/dynamics
inference**.

## D9 — ASSIGNED
Independent reviewer requirement + `reports/reviews/review-template.md` +
`reports/reviews/d9-reviewer-assignment.md`; **first independent review recorded** `reports/reviews/d9-review-2026-11-29.md` (**conditional sign-off**); human name recorded by owner; before Stage F; gate F.

## D10
No missing-residue modeling; exclude unmapped/missing with QC (confirmed; none
present in 4AKE/1AKE chain A).
