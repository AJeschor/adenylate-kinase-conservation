# Extended sensitivity grid (#4) — read-only

#4 extended sensitivity grid; read-only; reproducible; NOT a multiplicity addition; cells unadjusted across the sweep; no timing statements.

Reuses `scripts/goal6_analysis.py` (read-only import; does NOT run `main`, does NOT write in place).
NOTHING modifies `manuscript/fifth_draft_v1.tex`, `appendix_f_audit_source.tex`, `*.bib`, `cseny.bst`,
`doi.sty`, `set.sty`, any `.docx`, any frozen table, run record, or `goal6_results.json`. Current PDF
is not rebuilt. No `.docx`. No timing/ordering/date statements.

## Reproduce
```
.tools/bin/micromamba run -p .conda/ak-conservation python scripts/sensitivity_grid_extended.py
```
Inputs (sha256 in `provenance.json`), seed `20261129`, n_boot `10000`, n_perm `10000`.

## Grid
- **A** gap-occupancy `T` (`exclude if gap_occupancy > T`); base `T=0.5`; sweep [1.0, 0.5, 0.4, 0.3, 0.25, 0.2, 0.1, 0.0]; P=75.
- **B** highly-conserved percentile `P` (`score >= Pth pct`, ties included base); base `P=75`; sweep [50.0, 60.0, 66.66666666666667, 70.0, 75.0, 80.0, 85.0, 90.0, 95.0];
  tie handling (included / excluded / tie-free-rank); invariant + top-tertile cross-checks; T=0.5.
- other dimensions at current primary; ρ + CI + no-zero; n + excluded; hc size; conserved-exposed size;
  dynamics-limb contrast; conserved-exposed OR **and** EF + both proportions + CI + p + q; OR+EF never OR-only.

## Baseline (STOP if not reproduced)
`baseline_reproduction.json` — baseline cell (T=0.5;P=75;ties incl;n=209;buried<0.10;exposed>0.25;current
MaxASA; primary model) reproduces frozen `goal6_results.json` exactly (n=209; n_hc=57; n_ce=19;
ρ=-0.515 [-0.613,-0.404]; no CI includes zero; OR 20.00 EF 8.00; dynamics OR≈2.00 EF≈1.53; q...).

## Outputs
`sensitivity_grid.csv`, `sensitivity_grid.json`, `baseline_reproduction.json`, `verdict.json`,
`discrepancy_log.json`, `provenance.json`, `checksums.json`.

**Verdict source:** `verdict.json`. Cells unadjusted; q is per-cell BH (descriptive); NOT a global
multiplicity addition; NOT independent review; NOT a new claim; no timing statements.
