# Batch 1 audit + consolidated fixed-model comparison

**Read-only audit. No new inference. No conservation. No manuscript/provenance changes.** Sources: `provenance/batch1_manifest.tsv`, raw `iqtree/*`, `logs/*`, `reports/batch1_summary.tsv`, `reports/batch1_symtest_summary.tsv`, canonical `revised-model-selection/fixed_model_comparison/`, `DOCUMENTATION.md`. Consolidated table: `reports/final_bic_ranking.tsv`.

## 1. Batch 1 integrity

- **30 runs, all `exit_code=0`.** `manifest_rows=30`, all `exit_code=0`. Six models × {`base`,`symtest`,`symtest_only`,`plusF`,`plusFU`}.
- IQ-TREE **3.1.4**, `-st AA`, `-m <exact-model>[+F|+FU]`, `-seed 20261129`, `-T 8`, `--redo`, `epsilon=0.01`, `SPRNG`, no checkpoint reuse (`*.ckp` removed), unique `-pre`, fresh logs.
- Input `data/processed/v2/msa/primary_linsi.fasta`, **355×308**, sha256 `210b824acf7a0f4988d0e54441d9b2a40183fef5008f6320f5f5110d0536d07f`. `n=308`,`n=355`.
- `checksums/model-adequacy_outputs.sha256` (**200 files**, `sha256sum -c` OK). Originals untouched.
- **No `NaN` in read `logL`; no `Rate=0`.** Only `K>=n` + near-zero `<0.0032` warnings. No conservation output.

## 2. Final BIC ranking (canonical, fair six-model final reconstructed-tree BIC)

`n=308`; `k=#branches+model`; `BIC=-2logL+k ln(308)`; `AIC=-2logL+2k`; `ΔBIC=BIC_model-BIC_best`; `n-k-1=308-k-1`. `+F/+FU`, `symtest`, `MFP`, original `TEST`, `+F` (k+19), and `MFP` screening **not** mixed into this six. `n=355` total sequences; `n=n` no; `n=209` no. Full table `final_bic_ranking.tsv`:

| # | model | logL | k | n | AIC | BIC | ΔBIC | len | n-k-1 | near-zero |
|---|---|---|---|---|---|---|---|---|---|---|
|1|**LG+I+R7**|-80455.4327|720|308|162350.8653|165036.5371|0|172.2005|-413|2|
|2|Q.YEAST+I+R8|-80468.3887|722|308|162380.7775|165073.9095|37.3724|184.2382|-415|2|
|3|LG+I+R9|-80475.4242|724|308|162398.8483|165099.4406|62.9035|174.4419|-417|1|
|4|LG+I+R8|-80484.7374|722|308|162413.4747|165106.6068|70.0697|172.8888|-415|1|
|5|Q.YEAST+I+G4|-80764.1671|709|308|162946.3342|165590.9750|554.4379|170.3746|-402|3|
|6|LG+I+G4|-80794.2758|709|308|163006.5516|165651.1923|614.6552|150.1443|-402|2|

**Numerical winner `LG+I+R7` (BIC 165036.5371).** `Q.YEAST+I+G4 k=709` +554.4379; `Q.YEAST+I+G4` not numerically competitive in this restricted six but not scientifically invalid. `Q.YEAST+I+G4` vs `LG+I+G4` same k=709,n=308,+I+G4 ΔBIC +60.2173; `Q.YEAST+I+R8` vs `LG+I+R8` same k=722 ΔBIC -32.6973 (Q.YEAST better) but `LG+I+R7` overall. **Winner != adequacy; not model promotion; original retained; no-go.**

## 3. Batch 1 `base` re-run vs canonical (consolidation + reproducibility)

Same version/seed/options/input/fresh-no-checkpoint in new dir. `reports/batch1_summary.tsv`. `base` k,n,`n=308`,`n-k-1` match canonical. Slight numeric differences; ranking caveats:

| model | canonical logL / BIC | Batch1 base logL / BIC | note |
|---|---|---|---|
|Q.YEAST+I+G4|-80764.1671 / 165590.9750|-80764.1671 / 165590.9750|exact|
|LG+I+G4|-80794.2758 / 165651.1923|-80794.2758 / 165651.1923|exact|
|LG+I+R7|-80455.4327 / 165036.5371|-80459.4792 / 165044.6302|small drift; canonical #1|
|Q.YEAST+I+R8|-80468.3887 / 165073.9095|-80468.3991 / 165073.9302|small drift|
|LG+I+R8|-80484.7374 / 165106.6068|-80469.0675 / 165075.2671|small drift|
|LG+I+R9|-80475.4242 / 165099.4406|-80444.8072 / 165038.2066|small drift; canonical #3 not reproduced by base re-run; `LG+I+R9+FU`=-80475.4241/165099.4404 ~ canonical|

Batch1 `base` order differs slightly (`LG+I+R9` ahead in that re-run); **canonical six remains final**; reinforces `MFP` non-bitwise reproducibility. Original `Q.YEAST+I+G4`/`LG+I+G4` exact. No originals changed. `MFP LG+I+R8` separate `k=722,n=308`, screening 165807.368 vs final 165106.6068; reproduction 165807.378/165104.1806; not mixed.

## 4. Batch1 diagnostic additions (not in final six)

- `+F` k+19, empirical; `+FU` same k; both change logL/BIC/length; **neither removes `61/355`**; no silent removal; no model adequacy proven. `+FO/+FQ/+ASC/+LM/MIX/NONREV/UNREST/STRSYM/NQ/+PoMo` not run.
- `K>=n` all; `n-k-1<0`; `AICc` printed huge ~1.17e6-1.27e6, invalid usual form, not used.
- near-zero `<0.0032` counts vary; not proof; no support; unrooted; no `+ASC`.

---

## What exactly `--symtest` measures

IQ-TREE `--symtest` "three tests of symmetry" on a **partition** (here `Noname`, whole alignment; **model-independent; identical across six models**; runs without removing sites; **not conservation; does not test/substitute for per-sequence composition**). `.symtest.csv` columns (from IQ-TREE header):

- `SymSig`/`SymNon` = number of **significant/non-significant sequence pairs** by **test of symmetry**; `SymPval` = p-value for **maximum test of symmetry**.
- `MarSig`/`MarNon` = number significant/non-significant sequence pairs by **test of marginal symmetry**; `MarPval` = p-value for **maximum test of marginal symmetry**.
- `IntSig`/`IntNon` = number significant/non-significant sequence pairs by **test of internal symmetry**; `IntPval` = p-value for **maximum test of internal symmetry**.

Observed `Noname`: `SymSig=2439,SymNon=60396,SymPval=0.415496`; `MarSig=8883,MarNon=14780,MarPval=nan`; `IntSig=43,IntNon=23620,IntPval=nan`. **Symmetry not rejected at 0.05 by `SymPval`.** **`nan` p-values are not passes; not counted.** Symmetry testing is distinct from composition; `--symtest-remove-bad/good` (`--symtest-type MAR|INT`,`--symtest-keep-zero`) **not used; no silent removal**. **Does not establish reversible-model adequacy or remove `61/355`.** `symtest` vs `symtest-only` produce same CSV; `symtest` also fits tree; `symtest-only` stops after symtest (IQ-TREE help typo "then exist"). 

## What exactly composition testing measures

IQ-TREE per-sequence **composition chi-square** printed in `symtest`/`symtest-only` logs. For each of `n=355` sequences, residue counts across amino-acid states are compared with the **alignment-wide mean composition**; **df=19** (`20 states - 1`); **`p-value<5%` => `failed`, else `passed`**; `Gap/Ambiguity %` printed separately; `TOTAL 32.40%`. **`61/355` (`32.4%`) failed**; reconfirmed in `symtest`,`symtest_only`, and `symtest` vs `symtest-only`; **independent of `Q.YEAST`/`LG`,`+I`,`+G4`,`+Rn`,`+F`,`+FU`,`symtest`**; **not** the same as symmetry/marginal/internal tests; **not** `+ASC`, not `+LM`, not model adequacy, not evidence a particular taxon/cluster causes it, not `n=308` independent-site test; `n=355`,`n=308` distinct; no silent removal.

**Original `Q.YEAST+I+G4` composition `61/355` unchanged; conservation no-go; step-1 Batch1 audit done; nothing else run.**
