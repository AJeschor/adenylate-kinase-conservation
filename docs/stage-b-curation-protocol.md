# Stage B — Dataset Curation Protocol (bacterial ADK)

**Decisions applied (2026-11-29):**
- **D2:** Bacteria only; reviewed-only primary (Swiss-Prot); family defined by verified Pfam/InterPro ADK domain signatures; TrEMBL excluded from primary (no TrEMBL sensitivity).
- **D3:** Redundancy reduction with CD-HIT; **primary = 90% sequence identity (CD-HIT-90%; objective 1; ~277 representatives from 389 in pilot; one per cluster)**; sensitivity **CD-HIT-70% + full curated pre-CD-HIT pool (389)**; CD-HIT-80% pilot recorded; human sign-off obtained (approval given; `reports/reviews/d3-cdhit90-signoff.md`; approver name TBD). CD-HIT-90% reduces redundancy but not taxonomic spread / phylogenetic independence.
- **D4:** Single representative open/closed PDB pair first; same organism preferred; remove ligands for SASA (report original ligand state); exclude missing residues/atoms, no modeling unless separately approved.

## B1 — Sequence retrieval (UniProt)

**Source:** UniProtKB (Swiss-Prot reviewed), Bacteria only.

**Query (proposed, to be confirmed before execution):**
```
(taxonomy_id:2) AND (reviewed:true) AND (protein_name:"adenylate kinase" OR gene:adk)
```

**Fields to retrieve:**
`accession,id,protein_name,gene_names,organism_name,organism_id,length,sequence,cc_function,ft_domain,xref_pfam,xref_interpro`

**Inclusion rules (to apply after retrieval):**
1. Bacteria (taxonomy_id:2) — enforced by query.
2. Reviewed (Swiss-Prot) — enforced by query.
3. Length within canonical bacterial ADK range (to be determined from pilot length distribution; exclude obvious fragments).
4. Adenylate kinase function/domain evidence (UniProt annotation / Pfam ADK signature).
5. No excessive ambiguous residues (X) beyond a prespecified threshold.
6. Deduplicate exact duplicate sequences.

**Exclusion rules:**
- Archaeal / eukaryotic entries (outside Bacteria).
- Unreviewed TrEMBL entries in primary set.
- Fragments / partial sequences failing length rule.
- Entries without ADK family/domain annotation.
- Sequences failing quality filter.

## B2 — Redundancy reduction (CD-HIT)

- Cluster at identity thresholds; **primary = 90% (CD-HIT-90%; objective 1; value finalised + human sign-off, D3)**; not a pending threshold choice.
- **Full curated pool = pre-CD-HIT sensitivity dataset:** 389-sequence curated set after D2 filters, before CD-HIT; near-duplicates not removed; distinct from cluster output.
- Sensitivity thresholds: **CD-HIT-70% + full curated pre-CD-HIT pool (389)**; CD-HIT-80% pilot recorded (D3).
- Record cluster representatives and members in manifest; record full curated pre-CD-HIT pool separately.

## B3 — Structure selection (PDB)

- Single representative open/closed pair first (D4).
- Same organism preferred (D4).
- Experimentally determined structures (prefer X-ray).
- Open/closed state assigned by ligand state + domain orientation + literature (not PDB title alone).
- Remove ligands for SASA; report original ligand state (D4).
- Exclude missing residues/atoms; no modeling unless separately approved (D4/D10).

## Deliverables
- `data/raw/` — UniProt accession list + download manifest (SHA-256, date, source URL).
- `data/processed/` — curated FASTA (after B1 filters), CD-HIT cluster output, redundancy report.
- `manifests/` — dataset + structure manifest rows per schema.
- Curation log in `logs/`.

## Acceptance criteria
- Every included/excluded sequence has rule-based justification.
- Redundancy threshold documented and justified.
- Open/closed pair has defensible state assignment.
- All accessions/dates/checksums recorded.
