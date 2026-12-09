#!/usr/bin/env python3
"""Conformational burial shift of functional residues (open 4AKE vs closed 1AKE).

(a) Median [IQR] of open RSA, closed RSA and delta RSA (open - closed) for the
    27 functional residues, the 12 open-state conserved-exposed functional
    residues and the 182 non-functional residues; Wilcoxon signed-rank test of
    open vs closed RSA within each group; Mann-Whitney U and Cliff's delta
    comparing delta RSA between functional and non-functional residues.
(b) Exposure-cutoff sweep {0.10, 0.15, 0.20, 0.25}: number of highly conserved
    residues (score >= 75th percentile, n = 57) above the cutoff in each state,
    the functional residues among them, and functional enrichment against all
    remaining residues (Woolf OR with 95% CI, Haldane +0.5 if any cell is zero;
    enrichment factor; Fisher exact two-sided p).

Writes results/tables/h2_closure_burial_summary.tsv and
results/tables/h2_closure_burial_sweep.tsv.
"""
import csv
import math
from pathlib import Path

import numpy as np
from scipy.stats import fisher_exact, mannwhitneyu, wilcoxon

ROOT = Path(__file__).resolve().parent.parent
V2 = ROOT / "data/processed/v2"
TAB = ROOT / "results/tables"
FUNC = ["nucleotide_binding", "catalytic", "p_loop", "dgfpr_loop", "lys13",
        "conserved_arg_cluster", "d_orienting", "characterised_mutation"]
CUTOFFS = [0.10, 0.15, 0.20, 0.25]


def read(p):
    with open(p, newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def med_iqr(x):
    q1, m, q3 = np.percentile(x, [25, 50, 75])
    return m, q1, q3


def enrichment(in_set, is_hit):
    a = int((in_set & is_hit).sum()); b = int((~in_set & is_hit).sum())
    c = int((in_set & ~is_hit).sum()); d = int((~in_set & ~is_hit).sum())
    cells = [x + 0.5 for x in (a, b, c, d)] if 0 in (a, b, c, d) else [a, b, c, d]
    orr = cells[0] * cells[3] / (cells[1] * cells[2])
    se = math.sqrt(sum(1 / x for x in cells))
    ef = (a / (a + b)) / (c / (c + d)) if a + b and c else float("nan")
    return dict(n_hit=a + b, func_hit=a, func_rest=c, n_rest=c + d, odds_ratio=orr,
                or_lo=math.exp(math.log(orr) - 1.96 * se), or_hi=math.exp(math.log(orr) + 1.96 * se),
                enrichment_factor=ef, fisher_p=fisher_exact([[a, b], [c, d]])[1], haldane=0 in (a, b, c, d))


def main():
    ann = {r["reference_resnum"]: r for r in read(V2 / "annotation_mapped.tsv")}
    tab = [r for r in read(V2 / "rsa/conservation_rsa_combined.tsv") if r["included"] == "yes"]
    name = np.array([f"{r['aa']}{r['reference_resnum']}" for r in tab])
    cons = np.array([float(r["conservation_score"]) for r in tab])
    ro = np.array([float(r["rsa_open"]) for r in tab])
    rc = np.array([float(r["rsa_closed"]) for r in tab])
    dr = ro - rc
    func = np.array([any(ann[r["reference_resnum"]][c] == "yes" for c in FUNC) for r in tab])
    hc = cons >= np.percentile(cons, 75)
    ce_func = hc & (ro > 0.25) & func
    print(f"n = {len(tab)}; functional = {func.sum()}; highly conserved = {hc.sum()}; "
          f"open conserved-exposed functional = {ce_func.sum()}: {', '.join(name[ce_func])}")

    # (a) burial shift by group
    rows = []
    print("\n(a) RSA, median [IQR]          open                   closed                 delta (open - closed)   Wilcoxon p")
    for label, g in (("functional", func), ("open_CE_functional", ce_func), ("non_functional", ~func)):
        w = wilcoxon(ro[g], rc[g])
        row = dict(group=label, n=int(g.sum()))
        for k, v in (("open", ro), ("closed", rc), ("delta", dr)):
            m, q1, q3 = med_iqr(v[g]); row.update({f"{k}_median": m, f"{k}_q1": q1, f"{k}_q3": q3})
        row.update(n_buried_on_closure=int((dr[g] > 0).sum()), wilcoxon_W=float(w.statistic), wilcoxon_p=float(w.pvalue))
        rows.append(row)
        f = lambda k: f"{row[k + '_median']:.3f} [{row[k + '_q1']:.3f}, {row[k + '_q3']:.3f}]"
        print(f"  {label:<22} n={row['n']:<4} {f('open'):<22} {f('closed'):<22} {f('delta'):<23} {row['wilcoxon_p']:.2g}"
              f"   ({row['n_buried_on_closure']}/{row['n']} lose accessibility)")

    u = mannwhitneyu(dr[func], dr[~func], alternative="two-sided")
    cd = 2 * u.statistic / (func.sum() * (~func).sum()) - 1
    print(f"  delta RSA, functional vs non-functional: Cliff's delta = {cd:.3f}, Mann-Whitney p = {u.pvalue:.2g}")
    rows.append(dict(group="delta_functional_vs_non_functional", n=int(len(tab)), cliffs_delta=cd, mwu_p=float(u.pvalue)))

    print("\n  open conserved-exposed functional residues, open -> closed RSA:")
    for i in np.where(ce_func)[0]:
        print(f"    {name[i]:<5} {ro[i]:.3f} -> {rc[i]:.3f}  ({'exposed' if rc[i] > 0.25 else 'partial' if rc[i] >= 0.10 else 'buried'})")

    # (b) cutoff sweep, both states
    sweep = []
    print("\n(b) cutoff  state   conserved>cut  functional  OR [95% CI]              EF      Fisher p")
    for t in CUTOFFS:
        for state, r in (("open", ro), ("closed", rc)):
            e = enrichment(func, hc & (r > t))
            sweep.append(dict(cutoff=t, state=state, **e))
            print(f"    {t:.2f}    {state:<7} {e['n_hit']:<14} {e['func_hit']:<11} "
                  f"{e['odds_ratio']:6.2f} [{e['or_lo']:.2f}, {e['or_hi']:.2f}]{'*' if e['haldane'] else ' ':<6} "
                  f"{e['enrichment_factor']:5.2f}   {e['fisher_p']:.2g}")
    print("    * Haldane +0.5 applied")

    TAB.mkdir(parents=True, exist_ok=True)
    for fn, data in (("h2_closure_burial_summary.tsv", rows), ("h2_closure_burial_sweep.tsv", sweep)):
        cols = list(dict.fromkeys(k for d in data for k in d))
        with open(TAB / fn, "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", restval="")
            w.writeheader()
            for d in data:
                w.writerow({k: (f"{v:.4g}" if isinstance(v, float) else v) for k, v in d.items()})


if __name__ == "__main__":
    main()
