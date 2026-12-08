# Phase 9D — Step 2 execution proposal (not executed)

## Recommendation

**Step 2 is not warranted.** Existing original `Q.YEAST+I+G4` v2 conservation outputs remain; no recalculation; no revised H1/H2/H3; no manuscript. `PHASE9_CONSERVATION_PROVENANCE_AUDIT.md`. 

**Retain existing conservation results** with caveats: model-conditional, `K>=n`, no model adequacy, incomplete/legacy provenance, no bitwise, no silent correction; not newly validated/superior. 

## Conditional Step 2 specification if separately authorized later

**Do not start without explicit authorization naming exact approved inputs, transformation, mapping procedure, output directory.** No approved revised model now. If original retained model recalculation were authorized, exact required spec:

### Exact approved model

`Q.YEAST+I+G4` **original retained**, `iqtree3 -m TEST` original vs explicit `-m Q.YEAST+I+G4` **must not be silently swapped**; Phase8 original conservation uses original `-m TEST` output. No `LG+I+R7`,`LG+I+R8`,`Q.YEAST+I+R8`,`LG+I+R9`,`LG+I+G4`,`MFP`,`+F/+FU`. If explicit `-m Q.YEAST+I+G4` re-run used, it's a **different numeric run**, not original `primary`. 

### Exact tree + checksum

Path e.g. `data/processed/v2/iqtree/primary.treefile`, SHA-256 **`d3f1c3991811324ea275fe6eaf49206d461ed4d39fa45d634562e5fa618e9d27`** (current; `RUN-021`), unrooted original; no new inference in Step2 unless separately authorized; no Batch1/2/`fixed_model_comparison` tree substitution; no `-te` unless authorized. 

### Exact site-rate + checksum

`data/processed/v2/iqtree/primary.rate`, SHA-256 **`4732242297ea5ee6c48286fe6a20255b211c9a82e952ff7d5a6079a2c3dcc29e`**; `Site,Rate,Cat,C_Rate`; only `Rate`; no `Cat/C_Rate`; no `MFP`; no new `.rate` unless separately authorized; no checkpoint. 

### Exact alignment + checksum

`data/processed/v2/msa/primary_linsi.fasta`, SHA-256 **`210b824acf7a0f4988d0e54441d9b2a40183fef5008f6320f5f5110d0536d07f`**; **355×308**. 

### Exact conservation transformation

**`conservation_score = -rate`**; preserve `site_rate_raw`,`conservation_raw`,`conservation_score`,`conservation_norm`,`conservation_entropy`,`gap_occupancy`,`gap_excluded`,`qc_flag`; no `1/rate`; no `Rate=0` creation; no normalization for score; `conservation_norm` separate min-max over reference residues; no ranking; no silent method change; original pipeline `scripts/goal4_iqtree_conservation.py`. 

### Exact residue-mapping procedure

`data/processed/v2/conservation/primary_mapping.tsv` checksum **`5ddb2ec113980f538fcf1d7b99af934998cfded5eb27f63e63bb5debb8caa5ee`**; P69441 **1-214**; `column_id`,`alignment_column`,`pdb_chain=A`,`pdb_resseq`,`insertion_code`,`aa`,`reference_resnum`,`reference_aa`; `P69441==4AKE-A==1AKE-A`; alignment-site≠reference numbering; no unmapped modeling; verify complete unique mapping before any recalculation. 

### Gaps/missing positions

Shannon STD; gaps/non-standard excluded entropy; reference gaps not mapped; `gap_occupancy>0.5` `gap_excluded`; excluded retained; `n=214` conservation, `n=209` downstream after `A186-N190`, no silent removal; missing rate `NaN`/empty `NO_RATE`, no fabrication; `Rate=0`→score0; `.3/.2` sensitivity not silently apply. 

### New unique output directory

**Not created.** Required e.g. `revised-model-selection/model-adequacy/unified_diagnostics/PHASE9_.../STEP2_...` **new unique**; no overwrite; no original `data/processed/v2`, `revised-model-selection`, `appendix`, `manuscript`, `results`, `manifests`, `logs` writes. 

### Manifests/checksums

input manifest + SHA-256 for alignment,tree,rate,mapping,shannon,scripts,reference; output manifest + SHA-256; `sha256sum -c`; exact commands/script; versions; seeds; threads; `epsilon`; `KMP/OMP`; no ckp; logs; runtime; exit; warnings; `n=308,n=355,k,K>=n,n-k-1,n=n,n=214,n=209,n=14`; no `AICc`. 

### Validation against original outputs

Re-read-only compare new vs original `primary_phylo.tsv` `conservation_score`,`Rate`,mapping,order,`conservation_norm`,`gap`,`qc`; check no missing/duplicate/nonfinite/unexplained; no conservation computed in Phase9; no H1/H2/H3; no structural/moving-block; no originals changed. **No silently corrected historical discrepancies.** 

### Explicit unchanged files

All originals `data/processed/v2`, `data/reference`, `scripts`, `results`, `appendix`, `manuscript`, `manifests`, `logs`, `revised-model-selection`, `fixed_model_comparison`, Batch1/2, Phase5-8/9; no rename/move/delete/overwrite; no manuscript. 

**Stop. Step2 not executed; no explicit authorization received.** 
