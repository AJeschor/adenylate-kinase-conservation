# Phase 4 — site concordance `scf` + `scfl`

No originals/manuscript/provenance changes; no conservation; no `gcf`; no Batch2 reuse. 4-model: `Q.YEAST+I+G4`,`LG+I+R7`,`Q.YEAST+I+R8`,`LG+I+R8`. Fixed canonical `-t` `.treefile`, frozen `primary_linsi.fasta`, `-st AA`,`-m M`,`-seed20261129`,`-T8`,`--redo`, no ckp, unique `-pre`, IQ-TREE3.1.4. 

**`scfl` (recommended likelihood sCF): 4/4 `exit_code=0`.** **`scf`: corrected `--scf 1000` 4/4 `exit_code=0`; initial `-scf 1000` 4/4 `exit_code=2` `Invalid "-scf" option.`** Help lists `-scf`, binary rejects; use `--scf`. Failed attempts preserved; `PHASE4_COMPLETE` != overall success. `scfl` outputs `.cf.stat/.cf.branch/.cf.tree/.cf.tree.nex/.iqtree/.treefile`; `scf` `.cf.stat/.cf.branch/.cf.tree/.cf.tree.nex`; logs; no `gcf`. `scf1000` quartets; `scfl1000`. Not bootstrap; not branch support; not probability/proof; not `Rate/Cat/C_Rate`; not conservation; no `k` assumption; no scf reuse Batch2. 

Outputs `scf/P__scf.*`, `scfl/P__scfl.*`, `provenance/phase4_manifest.tsv`, `phase4_scf_longopt_manifest.tsv`, `checksums/phase4_outputs.sha256`, `logs/`. 

**Mean over 352 internal branches** (`sCF`,`sDF1`,`sDF2`,`sN`; `_N` counts): 

|model|scf sCF|scf sDF1|scf sDF2|scf sN|scfl sCF|scfl sDF1|scfl sDF2|scfl sN|
|---|---|---|---|---|---|---|---|---|
|Q.YEAST+I+G4|46.88|27.48|25.57|10.341|53.39|23.71|22.89|11.548|
|LG+I+R7|46.92|27.66|25.34|10.380|52.99|23.98|23.02|11.749|
|Q.YEAST+I+R8|47.05|27.40|25.46|10.356|53.18|23.76|23.05|11.603|
|LG+I+R8|46.59|27.61|25.71|10.353|52.97|23.90|23.12|11.734|

`scfl` sCF ~53 vs `scf` ~47; not same; no adequacy; `n=308`,`n=355`,`n=352`,`K>=n`,`n-k-1<0`. **No `gcf`.** Original retained; no-go; **stop**. 
