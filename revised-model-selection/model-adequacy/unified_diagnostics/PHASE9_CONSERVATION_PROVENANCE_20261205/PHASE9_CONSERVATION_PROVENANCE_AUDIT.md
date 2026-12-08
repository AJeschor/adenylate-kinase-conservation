# Phase 9 — read-only conservation provenance audit + Step 2 preparation

**Observed evidence is separated from interpretation and recommendation.** `NOT DOCUMENTED` means not found in inspected records, not inferred. No file outside this new Phase 9 directory is modified; no existing file is regenerated; no checkpoints; no inference; no conservation; no statistics; no manuscript/appendix/bibliography/supplement edits. 

**Decision input (Phase 8):** retained original `Q.YEAST+I+G4`; `LG+I+R7` numerical sensitivity only; no revised model promotion; no revised conservation recalculation; no revised H1/H2/H3; no manuscript. 

## Phase 9A — inventory existing conservation provenance

### Observed exact inputs/outputs

**Original v2 conservation pipeline** `scripts/run_pipeline_v2.sh`, `scripts/goal4_conservation.py`, `scripts/goal4_iqtree_conservation.py`, `logs/RUN-019/021/023`, `scripts/run_goal4.sh` (stale v1 separate). 

| Item | Observed |
|---|---|
|Alignment filename|`data/processed/v2/msa/primary_linsi.fasta`|
|Alignment checksum|**SHA-256 `210b824acf7a0f4988d0e54441d9b2a40183fef5008f6320f5f5110d0536d07f`** (current; recorded `RUN-021`)|
|Alignment dimensions|**355 sequences × 308 amino-acid aligned columns**; 50 constant; 227 parsimony-informative; 295 distinct patterns; `n=308`,`n=355` distinct|
|Curated source|`data/processed/v2/curated/nr90_ref.fasta`; CD-HIT-90 `cdhit90.clstr`; reference-forced `P69441`; `curated_adk_v2.fasta`; untouched|
|Model used for parameter estimation|**`Q.YEAST+I+G4`**; `iqtree3 -m TEST`, ModelFinder **BIC**; `Best-fit model according to BIC`; original `k=709`,`n=308`,`n=355`; `n=59` original candidate count separate; `Q.YEAST` matrix source not taxon|
|Exact original command|`iqtree3 -s data/processed/v2/msa/primary_linsi.fasta -m TEST --rate -seed 20261129 -T 8 -pre data/processed/v2/iqtree/primary`; `scripts/run_pipeline_v2.sh` line 105; `RUN-021` `-pre v2/iqtree/primary`; no `-te`; no `--redo` recorded; no `.model.gz` use; `Q.YEAST+I+G4` actual `primary.iqtree`|
|Exact tree file used|`data/processed/v2/iqtree/primary.treefile`; ML tree inferred from same MSA; **not** `revised-model-selection/fixed_model_comparison/.../fixed_QYEAST_I_G4.treefile`; `primary.treefile` SHA-256 `d3f1c3991811324ea275fe6eaf49206d461ed4d39fa45d634562e5fa618e9d27`; `primary.iqtree` `f58dd1a38e4ad1df24714c9f35ce3ae70781a3b90e648694adc8df786546f7f4`|
|Exact site-rate file|`data/processed/v2/iqtree/primary.rate`; `Site,Rate,Cat,C_Rate`; empirical-Bayes `--rate`; SHA-256 `4732242297ea5ee6c48286fe6a20255b211c9a82e952ff7d5a6079a2c3dcc29e`; 308 sites; no `Rate=0` created by scorer; `Cat`/`C_Rate` not used|
|Conservation-rate extraction procedure|`goal4_iqtree_conservation.py parse_rate` `.rate` → `{site_1based: rate}`; mapping `alignment_column`; `rate = rates.get(col)`; output `site_rate_raw`, `conservation_raw`, `conservation_score`; no fabrication|
|Original conservation transformation|**`conservation_score = -rate`**; `conservation_raw=rate`; `site_rate_raw=rate`; higher=more conserved; rate 0→score 0; no `1/rate`; no scaling for `conservation_score`|
|Other normalization/scaling/ranking|`conservation_norm` **separate min-max** `(score-lo)/(hi-lo)`, `span=(hi-lo) or 1`, nonfinite excluded; not applied to `conservation_score`; no ranking/threshold in scorer; `conservation_entropy` separate Shannon; downstream `n=209` gap rule separate; no `Rate/Cat/C_Rate`→conservation classification|
|Mapping from alignment to reference|`data/processed/v2/conservation/primary_mapping.tsv`; `column_id`,`alignment_column`,`pdb_chain=A`,`pdb_resseq`,`insertion_code=blank`,`aa`,`reference_resnum`,`reference_aa`; `alignment_column` 1..308 ≠ `reference_resnum/pdb_resseq` 1..214; reference gaps not emitted; unmapped/missing QC excluded; no modeling|
|Mapping checksum|SHA-256 `5ddb2ec113980f538fcf1d7b99af934998cfded5eb27f63e63bb5debb8caa5ee`; recorded `RUN-019`; 214 data rows + header; `appendix/primary_mapping.tsv` copy|
|Gap/missing/ambiguous treatment|Shannon `STD=ACDEFGHIKLMNPQRSTVWY`; gaps/non-standard excluded from entropy; `gap_occupancy=(len(col)-n)/len(col)`; `gap_excluded=gap_occupancy>0.5`; excluded residues retained; reference gaps not mapped; `qc_flag` `PASS`/`NO_RATE`/`GAP`; missing rate→`NaN` empty not `Rate=0`; `.3/.2` sensitivity exists not applied v2; `A186-N190` five residues excluded downstream; `n=214`→`n=209`; NOT DOCUMENTED exhaustive downstream re-check|
|Insertions|`insertion_code` blank; reference-keyed mapping; no inserted reference residues documented; no modeling; NOT DOCUMENTED beyond fields|
|Reference sequence/accession|**P69441**, *E. coli* K-12 adenylate kinase; `data/reference/P69441_uniprot.json`; `P69441==4AKE-A==1AKE-A`; 214 residues 1-214 identical; `pdb_chain=A`; `4AKE`/`1AKE`; `data/reference/structures/4AKE.pdb`,`1AKE.pdb`; not modified|
|Number alignment columns|308|
|Number analyzed reference residues|conservation **n=214**; downstream after gap rule **n=209**; original `n=355` sequences; `n=308` alignment; `n=n`,`n=209`,`n=214`,`n=355`,`n=352`,`n=707`,`n=50`,`n=295`,`n=227`,`n=59`,`n=k` distinct; NOT `n=n`→`n=308`|
|Software versions|IQ-TREE **3.1.4** built Sep29 2026; Python **3.11.16**; MAFFT **7.526** L-INS-i; CD-HIT **4.8.1**; MUSCLE **5.3** sensitivity; `.conda/ak-conservation`; `manifests/conda-linux-64.explicit.txt`; FreeSASA 2.2.1 downstream not conservation|
|Command-line arguments recorded|`-m TEST --rate -seed 20261129 -T 8`; `-pre`; no `-st AA` original; no `-te` original; `goal4...` args; `P69441`; `.5`; `--conservation-in`; no `+ASC`; no `+LM`; no `MFP` original|
|Random seeds recorded|**20261129** IQ-TREE; MAFFT n/a deterministic single-thread; `RUN-023` random_seed empty; conservation scorer no seed; `RUN-019` empty; NOT DOCUMENTED internal SPRNG/`KMP/OMP`/`AVX+FMA`/`epsilon` original|
|Output files containing original conservation scores|`data/processed/v2/conservation/primary_phylo.tsv` (214; `conservation_score=-rate`; checksum `ec66e933a48a347233c947eee9798276e838e7623d7aa2ca19f4558ae6afa2a2`); `appendix/primary_phylo.tsv`; original `results/03_conservation.md`; `data/processed/v2/rsa/*` downstream not original conservation; `data/processed/conservation_mapped_phylo.tsv` **v1 separate**; `model_*`/`aln_*` sensitivity separate|
|Other provenance|`results/03_conservation.md`,`appendix/03_conservation.md`,`RUN-023`,`scripts/compile_results.py`,`data/README.md`,`manuscript/methods.md` read-only; `manifests` read; not edited|

### NOT DOCUMENTED / unresolved provenance details

- `RUN-023 input_files=[]`, `RUN-023 random_seed=""`, `parent_run_id=""`, `duration_seconds=""`, `RUN-019 input_files=[]`, `RUN-021 duration_seconds=""`, `RUN-023 outputs` retain historical extra `data_v1_phylo` not regenerated. 
- `NOT DOCUMENTED` internal SPRNG, `epsilon`, `KMP/OMP`, `AVX+FMA`, exact thread order, no checkpoint reuse for original `primary`, `.model.gz` separate, no bitwise reproducibility. 
- `NOT DOCUMENTED` whether original conservation input checksums at RUN-023 time match current beyond recorded `primary_phylo` output + `RUN-021` input/output + `RUN-019` output; current checksums generated read-only now. 
- **Stale conflicts not corrected:** `scripts/goal4_conservation.py` docstring says `-m TEST -> BLOSUM62+F+I+G4`; `scripts/run_goal4.sh` hard-codes `BLOSUM62+F+I+G4`, `-m BLOSUM62+I+G4 -n 0 --rate` unpreserved `/tmp`; `appendix/software-versions.md` says ModelFinder selected `Q.YEAST+I+G4` but rates on disk `-m BLOSUM62+I+G4` on unpreserved `/tmp`, outputs provisional; later says correction concerns superseded **v1** only. `docs/execution_steps.md` says model unresolved/provisional. **Actual v2 `scripts/run_pipeline_v2.sh` + `RUN-021` + `primary.log` + `primary.rate` + `primary_phylo.tsv` show v2 conservation input is `Q.YEAST+I+G4` `primary.rate`.** No silent repair. 
- `results/03_conservation.md`: ModelFinder screening table `Q.YEAST+I+G4 logL=-81129.221 BIC=166321.082 Δ0` **not final `primary`**; final `primary.log logL=-80772.1166 BIC=165606.8739`, `k=709`,`n=308`, `tree_length=171.2964`, `p_invar=.0562`, `alpha=1.0961`. `results` model-used `Q.YEAST+I+G4`. No correction. 
- `Q.YEAST+I+G4` original `primary` `tree_length=171.2964`,`logL=-80772.1166` vs `revised fixed_model_comparison` `-m Q.YEAST+I+G4` `tree_length=170.3746`,`logL=-80764.1671`,`BIC=165590.975`,`k=709`,`n=308`; **different run; not conservation input; no promotion**. 
- Revised `LG+I+R7` `k=720`,`n=308`,`BIC=165036.5371`; `LG+I+R8`,`Q.YEAST+I+R8`,`LG+I+R9`,`LG+I+G4`,`MFP`,`+F/+FU` separate sensitivity; not original conservation. 
- **No model adequacy proven; `K>=n`,`n-k-1<0`,`61/355`,no bitwise; no provenance correction; no `AICc`; no `n=n`.**

## Phase 9B — reconcile with Phase 8

**Distinguish:** (1) model for parameter estimation `Q.YEAST+I+G4`; (2) tree `primary.treefile` inferred under it; (3) site rates `primary.rate` on that tree; (4) alignment `primary_linsi.fasta` + `primary_mapping.tsv` transfer to P69441; (5) conservation score `-rate`. **Observed: for v2 `primary_phylo.tsv`, all four share `scripts/run_pipeline_v2.sh` `Q.YEAST+I+G4` `RUN-021` + `primary` + `P69441`; not inferred; not assumed same for stale v1/sensitivity.** `model_LG`,`model_BLOSUM62F` sensitivity on fixed primary tree separate; `aln_*`,`red_*` own tree separate; `data_v1` separate. 

**Consistent with Phase 8?** **Yes for existing v2 conservation using retained original `Q.YEAST+I+G4`; no revised `LG+I+R7`/`LG+I+R8` conservation.** **But provenance is incomplete/legacy-conflicting**, so "traceable for v2 with unresolved NOT DOCUMENTED", not perfectly clean; no silent correction; no model-adequacy/superior claim. 

## Phase 9C — is recalculation necessary?

1. **Do existing conservation scores already correspond to retained original model and documented pipeline?** Observed **yes for `data/processed/v2/conservation/primary_phylo.tsv`** under v2 `Q.YEAST+I+G4` `primary.rate` + `primary_mapping` + `-rate`; not for stale v1 `goal4`/`BLOSUM62` outputs; not for revised `LG+I+R7`. 
2. **Specific demonstrated reason to recalculate?** **No.** Phase8 no-go + retained original + no revised model + no conservation authorization + no demonstrated downstream effect. Extra models tested do **not** justify recalc. 
3. **Would recalculation change scientific analysis or merely reproduce existing results?** **Not assessed; cannot assert change; not reproduced in Phase9.** If later authorized, separately test reproducibility before claiming; currently not necessary. 
4. **Unresolved provenance/mapping problems before any recalculation?** **Yes** NOT DOCUMENTED/stale conflicts listed; require explicit audit before Step2; no repair in Phase9. 
5. **Can thesis proceed using existing conservation results without representing them as results from a newly validated or superior model?** **Proceed with existing results + caveats; not as newly validated/superior; `Q.YEAST+I+G4` retained; no revised H1/H2/H3; no manuscript edit in Phase9.** 

**Recommendation: not recalculation-necessary; not optional recalculation; retain existing conservation results.** Step2 not justified. 

## Phase 9D — prepare, do not execute, Step 2 proposal

See `PHASE9_STEP2_EXECUTION_PROPOSAL.md`. **Not warranted; no execution.** No revised model, tree, site-rate, transformation, mapping, output changes. 

**Final no-action confirmation:** no conservation calculations, phylogenetic inference, statistical analyses, conservation output generation, `conservation_score` recomputation, `Rate/Cat/C_Rate`→conservation, H1/H2/H3, `n=209` output, manuscript/appendix/bibliography/supplement edits, originals modified, checkpoints reused/created, `LG+I+R7` promotion. **Stop.** 
