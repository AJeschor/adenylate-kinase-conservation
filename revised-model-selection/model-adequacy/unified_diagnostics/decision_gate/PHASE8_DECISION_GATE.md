# Phase 8 — decision gate

**Read-only; no inference; no conservation; no originals/manuscript/provenance changes.** 

## GO/NO-GO

**GO for retained original `Q.YEAST+I+G4`.** **NO-GO for revised-model conservation recalculation.** `LG+I+R7` numerical sensitivity only; no promotion; `LG+I+R8`,`Q.YEAST+I+R8`,`LG+I+R9`,`LG+I+G4`,`MFP`,`+F/+FU` separate sensitivity; no approved revised model. Original retained. 

## Decision table

|Dimension|Evidence|Decision|
|---|---|---|
|**Model selection**|Canonical six `n=308,k,BIC,n-k-1`; `LG+I+R7` `k=720`,`BIC=165036.5371`,Δ0,#1; `Q.YEAST+I+R8` +37.3724; `LG+I+R9` +62.9035; `LG+I+R8` +70.0697; `Q.YEAST+I+G4 k=709` +554.4379; `LG+I+G4 k=709` +614.6552. `Q.YEAST+I+G4` vs `LG+I+G4`; `Q.YEAST+I+R8` vs `LG+I+R8`. `MFP` separate. `AICc` not used.|`Q.YEAST+I+G4` retained; `LG+I+R7` sensitivity; no promotion.|
|**Parameter estimation**|`k=#branches+model`,`K>=n`,`n=308`,`n-k-1<0`; k `-402/-413/-415/-417`; no per-param SE/Hessian/CI/boundary; p_invar/FreeRate/freq vary; `+F`k+19/`+FU`; `n=n`.|not reliable enough; `K` not ignored; no `AICc`.|
|**Site-rate stability**|`Rate`/`Cat`/`C_Rate` distinct; canonical `.rate`; Batch1 no `.rate`; `MFP` `Rate` Pearson .993711/Spearman .998294/MAE .038722/RMSE .086626/max .75539; `Cat`41; `C_Rate` Pearson .965322/Spearman .980748/MAE .055986/RMSE .142664/max .95194/287; `MFP` scf/site rates not conservation.|not stable enough; no conservation; `Rate=0` no; `n=209` no.|
|**Tree stability**|`n=352`,`n=355`,`n=n`; RF canonical `MFP=134 .19034`, Batch2 phase3 `.1733-.267`,`scf` not topology; near-zero `<0.0032`; no root; no `+ASC`; no `n=n`.|no stable proof.|
|**Branch support**|`-B1000 --alrt1000 -bnni`; `scfl` recommended; counts in Phase2; `UFBoot≥95+SH-aLRT≥80`,`n=352`; `scf~47`,`scfl~53`,sDF1/sDF2/sN; `gcf` not run; support≠adequacy/proof.|screening only; no `gcf`.|
|**Site/gene concordance**|`scf`/`scfl` `scf≠scfl≠gcf≠bootstrap`; no independent gene trees; no `gcf`.|no `gcf`.|
|**Model adequacy**|`61/355`,`df=19`,`p<.05`,`32.4%`,unexplained; `Q.YEAST/LG`,`+I`,`+G4`,`+Rn`,`+F`,`+FU`,symtest/support/sCF don't remove; symmetry `SymPval=.415496`,`Mar/Int=nan`,nan not pass/fail; no `+ASC/+LM/MIX/NONREV/UNREST/STRSYM/NQ/+PoMo/partitions/reduced-K/AliSim/ModelTest-NG/PhyloNeutral/+FO/+FQ`; no adequacy.|no adequacy.|
|**Statistical limitations**|`n=308`,`n=355`,non-independent sites,no effective n,`K>=n`,`n-k-1<0`,`AICc=AIC+2k(k+1)/max(n-k-1,1)`,`max(...,1)`,huge,invalid; `BIC=-2logL+k ln308`,`AIC=-2logL+2k`,`ΔBIC`,k,n; distinct `n`s.|not proof.|
|**Reproducibility**|same seed/version/options/input/fresh no ckp; `Q.YEAST+I+G4/LG+I+G4` exact; other repeats numeric drift; `MFP LG+I+R8` same selection not bitwise; `RF=134`; `Rate/Cat/C_Rate` differ; `SPRNG`,`-T8`,`AVX+FMA`,`KMP/OMP`,`epsilon`,n,k,hardware.|not bitwise.|

## Original as sensitivity?

**Original retained as primary frozen baseline.** If revised model ever approved later, original `Q.YEAST+I+G4` must remain **sensitivity comparator**; extended results reported as sensitivity; original outputs/conservation unchanged. Currently no revised primary. 

## Additional analyses necessary first

**Step1 still not fully proven:** `nan` cause; per-param uncertainty; no `+FO/+FQ/+ASC/+LM/MIX/NONREV/UNREST/STRSYM/NQ/+PoMo/partitions/reduced-K/AliSim/ModelTest-NG/PhyloNeutral`; no repeated-seed reduction beyond existing; no independent gene trees; no `gcf`; no `RF` full matrix optional; no effective `n`; no `+ASC`. 

**Step2 conservation no-go** until step1 verdict + **separate explicit authorization naming approved model, tree, site-rate output, revision dir, `conservation_score=-rate`, gap/missing/insertion/reference mapping, complete unique 209-residue mapping, original convention, no silent method change, scope, provenance**. Preserve originals; independent verification; no `n=209` output; no `Rate/Cat/C_Rate`→conservation; no H1/H2/H3; no domain/structural/moving-block. 

## Methodological language justified

“Original `Q.YEAST+I+G4` retained; `LG+I+R7` numerical BIC sensitivity in restricted six, not adequacy/promotion; `n=308`,`n=355`,`k`,`K>=n`,`n-k-1<0`, no `AICc`; `BIC` not adequacy; composition `61/355`, no removal; symmetry `nan` not pass/fail; branch/sCF screening not proof; `MFP` not bitwise; no conservation recalculation; no `gcf`; no `+ASC/+LM`; no manuscript.” 

**Stop. Phases7–8 reported. No conservation. No-go.** 
