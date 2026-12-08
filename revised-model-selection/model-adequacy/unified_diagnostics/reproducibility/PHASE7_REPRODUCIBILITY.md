# Phase 7 — reproducibility

**Read-only; no new Phase 7 inference; no duplicate Batch1/2/`MFP`; no conservation; no originals/manuscript/provenance changes.** Existing repeated-seed/fresh-no-checkpoint outputs analyzed. 

**Settings:** same `primary_linsi.fasta` sha256 `210b824a…d07f`, **355×308**, IQ-TREE **3.1.4**, `-st AA`, exact model, `-seed20261129`, `-T8`, `--redo`, `epsilon=0.01`, no `.ckp`, unique `-pre`, `SPRNG`, no `.model.gz`, no checkpoint reuse, `n=308`,`n=355`,`k`,`K>=n`,`n-k-1<0`. Record `n`,`k`,`n-k-1`, no `AICc`, no `n=n`,`n=209`,`n=352`,`n=707`,`n=50`,`n=295`,`n=227`. `AVX+FMA`,`KMP/OMP`, OpenMP order, hardware recorded where output; not forced; `nproc=12`; user hardware Framework/Ryzen5 7640U 6C/12T/32GiB/Radeon760M/eGPU P40 unused. Host `Linux Hal9000 ... x86_64`. 

## Repeated-seed/fresh repeats analyzed

### Fixed six canonical vs Batch1 `base` (same seed; fresh; no ckp)

`Q.YEAST+I+G4`,`LG+I+G4` **exact**; `LG+I+R7`,`Q.YEAST+I+R8`,`LG+I+R8`,`LG+I+R9` **numeric drift**; k,n match; p_invar/near-zero/tree len vary; `LG+I+R9+FU`~canonical not base. Canonical retained. Batch1 lacks `--rate`; canonical `.rate`; no `.rate` compare. 

### `MFP` `LG+I+R8` original vs independent reproduction (separate `MFP`)

`MFP` original `iqtree/extended_MFP_BIC_primary`, reproduction `independent_reproduction/...reproduced_MFP_BIC_primary`; same seed/version/options/input; fresh no ckp; `--merit BIC --cmin2 --cmax10`,`Q.YEAST+I+G4` not in `MFP`. **Same `LG+I+R8`, not bitwise.** `k=722,n=308`. Original `logL=-80835.11802`, screening `165807.368`, final `165106.6068`, `treeLen=173.914`, `p_invar=.0465`, `Category*`,`Cat=21,14,37,39,32,92,36,37,0`,`Rate=.00969-2.87317`,`Category0==p_invar`,`Cat8=0`, no `Rate=0`, no `nan/inf`; reproduction screening `165807.378`, final `165104.1806`, `p_invar=.0551`,`Category1=.0444`, etc. 
**Site rates:** `Rate` Pearson `.993711`, Spearman `.998294`, MAE `.038722`, RMSE `.086626`, max `.75539`; `Cat` `267/308`,`41/308`; `C_Rate` Pearson `.965322`, Spearman `.980748`, MAE `.055986`, RMSE `.142664`, max `.95194`, exact `21`,`287/308`; `Rate/Cat/C_Rate` byte-different; not conservation. 
**Tree:** `RF=134`, norm `.19034`, `n=352`, shared `285`, `67+67`, not byte-identical; near-zero original `1`/repro `2`; no support. **Candidate counts original `MFP` `176`+header vs reproduction `177`+`RTREV+F+I+R9`; `run_record 177`; original `TEST 59`; `1232` not emitted; not corrected; `MFP` `k=n`,`n=308`,`n=355`,`K>=n`,`n-k-1<0`,`AICc` huge.** `MFP` screening vs final `k=722`,`n=308`,`Q.YEAST+I+G4`,`n=n`. 

### Batch2 support + Phase4 separate

Batch2 same model fresh no ckp + `-bnni` `-B1000 --alrt1000` numeric/topology differences vs canonical; support not bitwise. `scf/scfl` separate, reference canonical; `scfl` not `scf`; no `gcf`. 

## Compare (selected-model != bitwise)

logL,k,n,n-k-1,BIC,AIC,`AICc` invalid,tree len,`p_invar`,FreeRate params,matrix/freq,`.rate`,`Cat`,`C_Rate`,`RF`,near-zero,warnings,runtime; `n=n`. **Same seed not guarantee; `SPRNG`,`-T8`,`AVX+FMA`,`KMP/OMP`,`epsilon`,version,order,hardware; not conservation.** No original provenance correction. **Stop; no conservation; no-go.** 
