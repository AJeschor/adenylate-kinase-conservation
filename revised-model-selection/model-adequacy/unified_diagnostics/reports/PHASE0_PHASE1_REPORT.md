# Phases 0–1 complete (read-only verification; no inference)

**No originals/manuscript/provenance changed; no conservation; no `+ASC`; no scf/gcf; no model promotion; no-go.** Machine-readable: `phase0_verification.json`, `phase1_batch1_verified.json`, `canonical_six_bic.json`, `canonical_vs_batch1_base.json`, `phase2_batch2_verified.json`, `checksums/phase0_inputs_outputs.sha256`. Script `scripts/phase0_phase1.py`. 

## Phase 0

- New `revised-model-selection/model-adequacy/unified_diagnostics/{iqtree,logs,provenance,reports,checksums,scripts}`. No snapshot; no overwrite/delete; no ckp reuse. 
- Input `data/processed/v2/msa/primary_linsi.fasta`, sha256 `210b824acf7a0f4988d0e54441d9b2a40183fef5008f6320f5f5110d0536d07f`, **355 sequences, 308 aligned columns**, ids `ACCESSION|GENE|ORGANISM|len=N`, no `KAD_YEAST`/`Saccharomyces`, **`Q.YEAST` matrix source not taxon**, no `+ASC`.
- IQ-TREE **3.1.4** `.conda/ak-conservation/bin/iqtree3`; `-st AA`, `-seed 20261129`, `-T8`, `--redo`, `epsilon=0.01`, `SPRNG`, unique `-pre`, no ckp, no `MFP/TEST` in Batch1/2 fixed; commands/scripts recorded; `uname`,`nproc`, user hardware recorded; no GPU used; no manuscript; no conservation. 
- Hardware recorded: Framework Laptop 13 AMD Ryzen 7040 Rev A5; Ryzen 5 7640U 6C/12T Zen4; Radeon 760M; 32 GiB DDR5; eGPU Tesla P40 24GB unused. 
- **No silent provenance correction:** original `MFP` **176** + header vs `run_record 177`; original `TEST` **59**; reproduction **177** + `RTREV+F+I+R9`; `1232` not emitted; `MFP` non-bitwise; `K>=n`; no `AICc`; `n=308`,`n=355`,`n=352`,`n=707`,`n=50`,`n=295`,`n=227`,`n=209` distinct; `n=n` no. 

## Phase 1 verified

### Batch1 completeness

- `provenance/batch1_manifest.tsv`: **30 rows, all `exit_code=0`.** `Q.YEAST+I+G4`,`LG+I+G4`,`LG+I+R7`,`LG+I+R8`,`LG+I+R9`,`Q.YEAST+I+R8`; `base`,`symtest`,`symtest_only`,`plusF`,`plusFU`. Requested `-m`, `+F/+FU`, `Q.YEAST/LG`, no `+ASC`. 
- **24 tree `.iqtree`**; `symtest_only` no tree; `.iqtree/.treefile` present; `.symtest.csv`; raw outputs + logs preserved; checksums `model-adequacy_outputs.sha256`; new checksum. 
- **24/24 `K>=n`**, `n=308`,`n-k-1<0`; no `NaN/inf`, no `Rate=0`; only `K>=n`+near-zero `<0.0032`. 
- `Rate`,`Cat`,`C_Rate` distinct; no `Rate→conservation`. 

### Composition vs symmetry (different)

- **Composition χ²:** per sequence vs alignment mean; `n=355`; `df=19`; `p<0.05`→failed; `61/355`,`32.4%`; `TOTAL`; gap/ambiguity separate; not symmetry; not `+ASC/+LM`; not model adequacy; no cluster/taxon claim; no silent removal. 
- **Symmetry `.symtest.csv`:** `--symtest` three tests; `--symtest-only` stops after symtest (help typo “then exist”); `Noname`; `SymSig/SymNon + SymPval` (max test symmetry); `MarSig/MarNon + MarPval` (max marginal symmetry); `IntSig/IntNon + IntPval` (max internal symmetry); matched pairs; model-independent; same alignment→**identical `SymPval=0.415496`**. 
- `SymSig=2439`,`SymNon=60396`; `MarSig=8883`,`MarNon=14780`; `IntSig=43`,`IntNon=23620`. **Symmetry not rejected at 0.05 by `SymPval`.** **`MarPval=nan`,`IntPval=nan`.** **`nan` undefined, not non-significant/pass/fail; exact mechanism not proven from outputs; no source/docs checked; no removal; not composition; not adequacy/reversibility.** `--symtest-remove-*`,`symtest-type`,`symtest-keep-zero`,`scfl` not used. 

### `+F` / `+FU`

`+F` **k+19** empirical; `+FU` **same k**; `logL`,`BIC`,tree length change; `+FO`/`+FQ` not run; `+FU` provenance; `Q.YEAST/LG` unchanged; **no adequacy**; no silent removal. 

### Canonical six (final reconstructed-tree BIC; verified `.iqtree`)

`n=308`; `k=#branches+model`; `BIC=-2logL+k ln308`; `AIC=-2logL+2k`; `ΔBIC=BIC-BIC_best`; `n-k-1=308-k-1`. Canonical source `fixed_model_comparison`. 

|#|model|logL|k|n|n-k-1|AIC|BIC|ΔBIC|len|p_inv|nz|
|1|LG+I+R7|-80455.4327|720|308|-413|162350.8653|165036.5371|0|172.2005|.0551|2|
|2|Q.YEAST+I+R8|-80468.3887|722|308|-415|162380.7775|165073.9095|37.3724|184.2382|.0553|2|
|3|LG+I+R9|-80475.4242|724|308|-417|162398.8483|165099.4406|62.9035|174.4419|.0469|1|
|4|LG+I+R8|-80484.7374|722|308|-415|162413.4747|165106.6068|70.0697|172.8888|.0465|1|
|5|Q.YEAST+I+G4|-80764.1671|709|308|-402|162946.3342|165590.9750|554.4379|170.3746|.0561|3|
|6|LG+I+G4|-80794.2758|709|308|-402|163006.5516|165651.1923|614.6552|150.1443|.0560|2|

`n=355`,`n=n`,`n=209` distinct; `K>=n`. `+F`k+19 not in six; `+FU` separate. **Canonical `--rate` → `.rate` `Site,Rate,Cat,C_Rate`.** **Final vs `MFP` screening:** `LG+I+R8` `MFP k=722 n=308` original `165807.368` final `165106.6068`; reproduction `165807.378`/`165104.1806`; `Q.YEAST+I+G4 TEST k=709 n=308` `166321.082`/`165606.8739` original vs fixed `165590.975`; `.model.gz` not mixed. **`AICc=AIC+2k(k+1)/max(n-k-1,1)`, `max(...,1)`, `n-k-1<0`, huge, invalid usual, not used.** 

### Canonical vs Batch1 `base` re-run (no site-rate claim)

|model|ΔlogL|ΔBIC|Δlen|Δk|p_inv can→b1|nz can→b1|canonical `.rate`|Batch1 `.rate`|
|---|---|---|---|---|---|---|---|---|
|Q.YEAST+I+G4|0|0|0|0|.0561→.0561|3→3|yes|no|
|LG+I+G4|0|0|0|0|.0560→.0560|2→2|yes|no|
|LG+I+R7|-4.0465|+8.0931|-0.0407|0|.0551→.0551|2→1|yes|no|
|LG+I+R8|+15.6699|-31.3397|-0.5281|0|.0465→.0550|1→1|yes|no|
|LG+I+R9|+30.6170|-61.2340|-1.7589|0|.0469→.0549|1→1|yes|no|
|Q.YEAST+I+R8|-0.0104|+0.0207|-0.0014|0|.0553→.0553|2→2|yes|no|

Δ = Batch1−canonical. `Q.YEAST+I+G4` exact; other five numeric drift; k,n match; `n-k-1`; tree length; `p_invar`; near-zero; `LG+I+R8/R9` drift; **`LG+I+R9+FU≈canonical LG+I+R9`**; **`LG+I+R9` canonical≈`+FU`, not base**. **Full 190-rate + frequency matrices not exhaustively diffed; no silent method change; no provenance fix.** **Batch1 base omits `--rate`; no `.rate`; cannot compare `.rate/Cat/C_Rate`; canonical has `.rate`.** Canonical retained; no bitwise. 

**`MFP LG+I+R8` `Cat`/`C_Rate`/`Rate` separate `MFP` reproduction audit not mixed; `Cat8=0`,`Category0==p_invar`, no `Rate=0`, no `nan/inf`, `n=308`,`k=722`,`K>=n`.** 

### Batch2 verified (not re-run)

4/4 `exit_code=0`; `-B1000 --alrt1000 -bnni --boot-trees`; `Q.YEAST+I+G4`,`LG+I+R7`,`Q.YEAST+I+R8`,`LG+I+R8`; `.iqtree/.treefile/.contree/.ufboot/.splits.nex/.mldist/.bionj`; `K>=n`; no `NaN`; near-zero; no ckp; logs/versions/checksums; support counts; **BIC in Batch2 != canonical**; no scf/gcf. 

## Unresolved

no model adequacy; `61/355`; `Q.YEAST/LG`,`+I`,`+G4`,`+Rn`,`+F`,`+FU` don't remove; `MarPval/IntPval nan` cause not proven; symmetry≠composition; `+FO/+FQ/+ASC/+LM`; `MIX/NONREV/UNREST/STRSYM/NQ`; `+PoMo`; per-param SE; boundary; `K>=n`; `n=308` non-independent; no effective `n`; `n=n`,`n=209`,`n=355`,`n=352`,`n=707`,`n=50`,`n=295`,`n=227`; `AICc` invalid; no `AICc`; no `.rate` batch1; no bitwise; **no conservation**; `Rate/Cat/C_Rate` not conservation; no scf/gcf; no RF new; no branch support→conservation. 

## Next computational batch (not executed; await approval)

Phase3 topology read-only first + external RF; Phase4 `scf/scfl` separate 4-model fixed-tree; `scfl` recommended; no `gcf` unless independent gene trees; no Batch2 duplicate; Phase6 adequacy separate; Phase7 repeated-seed; **no scf/gcf/conservation/manuscript under Phases0–1; no silent removal; no provenance correction; original retained; no-go.** 

**Stop. Phases0–1 complete.** 
