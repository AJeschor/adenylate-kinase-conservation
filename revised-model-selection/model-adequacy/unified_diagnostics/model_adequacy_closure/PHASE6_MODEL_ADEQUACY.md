# Phase 6 — model-adequacy closure

**Read-only; no new inference in Phase 6; optional checks not executed without scope; no silent removal; no originals/manuscript/provenance changes; no conservation.**

## Already done (not repeated)

- Batch1 `symtest`,`symtest_only`,`+F`,`+FU`,`base` six models (`61/355`,`SymPval=.415496`,`Mar/Int=nan`,`k`,no `NaN`,no `Rate=0`,`K>=n`,near-zero).
- Batch2 `-B1000 --alrt1000 -bnni` 4-model.
- Phase3 topology; Phase4 `scf`/`scfl`; **`scfl` recommended**; `scf` `--scf`; no `gcf`.
- Canonical six; `MFP` original+reproduction; **no bitwise**; no provenance correction.

## Not proven / not run

**No model adequacy.** `Q.YEAST+I+G4`,`LG+I+R7`,`LG+I+R8`,`Q.YEAST+I+R8`,`LG+I+R9`,`LG+I+G4`,`+F/+FU`,`+I`,`+G4`,`+Rn`, symmetry, sCF, bootstrap do **not** prove adequacy. `61/355`,`df=19`,`32.4%` unexplained; `Mar/Int nan`; no cluster/taxon asserted. 

`K>=n`,`n=308`,`n=355`,`n=352`,`n-k-1<0`, non-independent sites, no effective `n`; `n=n`,`n=209`,`n=707`,`n=50`,`n=295`,`n=227` distinct; `k=#branches+model`,`+F`k+19/`+FU`,`K`; `BIC`/`AIC` arithmetic≠adequacy; `AICc=AIC+2k(k+1)/max(n-k-1,1)`,`max(...,1)`, huge, invalid; no `AICc`; no per-param SE/Hessian/CI/boundary. 

**Not run optional Phase6:** `+FO`,`+FQ`,`+FU` extra matrix provenance beyond done,`+ASC` if applicable,`+LM`,`MIX/FMIX`,`NONREV`,`UNREST`,`STRSYM`,`NQ.*`,`+PoMo`, partitions `-p/-q/-Q/--merge*`, reduced-`K`, `AliSim` posterior-predictive, `ModelTest-NG`,`PhyloNeutral`, external `scfl`, no silent removal; `+ASC` not added; `+LM` not added; `Q.YEAST/LG` unchanged. 

**Branch/support/sCF not adequacy:** `K>=n`,`n=308`,near-zero `<0.0032`,no root,no proof,`scf≠gcf≠bootstrap`,`sCF~47/53`,`gcf` not run. 

## Verdict

**Original `Q.YEAST+I+G4` retained; `LG+I+R7` numerical sensitivity only; no promotion; no model adequacy; no conservation; no-go.** Phase7 repeated-seed/fresh-`MFP` + env not run; **Phase8 final decision gate not replaced**; no `n=209`, no `conservation_score=-rate`, no H1/H2/H3/domain/structural/moving-block, no manuscript. 

**Stop.** 
