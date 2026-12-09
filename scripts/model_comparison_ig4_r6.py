#!/usr/bin/env python3
"""Every primary H1/H2 metric under Q.YEAST+I+G4 and Q.YEAST+R6, side by side.

Scores (-posterior mean site rate) come from results/tables/
posthoc_A_scores_per_residue.tsv:
  primary_IG4_pre  Q.YEAST+I+G4, ModelFinder tree search (the primary scores)
  fixedtree_IG4    Q.YEAST+I+G4 refitted on the fixed primary tree (like-for-like baseline)
  fixedtree_R6     Q.YEAST+R6 on the fixed primary tree
RSA (open, 4AKE chain A), domains and annotation come from
conservation_rsa_combined.tsv and annotation_mapped.tsv.

Estimators are imported from goal6_analysis.py. Seed keys reuse goal6's for
the primary scores and posthoc_analysis.py's for the R6 rho and functional
enrichment, so values already reported reproduce exactly; other keys are new.

Writes results/tables/model_comparison_ig4_r6.tsv (one row per metric).
"""
import csv
import sys
from collections import Counter
from pathlib import Path

import numpy as np
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import goal6_analysis as G  # noqa: E402

V2 = ROOT / "data/processed/v2"
SCORES = ROOT / "results/tables/posthoc_A_scores_per_residue.tsv"
OUT = ROOT / "results/tables/model_comparison_ig4_r6.tsv"
VARIANTS = {"primary_IG4_pre": "Q.YEAST+I+G4 (primary)",
            "fixedtree_IG4": "Q.YEAST+I+G4 (fixed tree)",
            "fixedtree_R6": "Q.YEAST+R6 (fixed tree)"}


def read(p):
    with open(p, newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def key(variant, goal6_key, posthoc_key=None):
    """Seed key: goal6's for the primary scores, posthoc A's where it exists for the others."""
    if variant == "primary_IG4_pre":
        return f"primary|{goal6_key}"
    if posthoc_key:
        return f"posthocA_{variant}_{posthoc_key}"
    return f"{variant}|{goal6_key}"


def metrics(variant, cons, rsa, dom, func, mobile):
    m = {}
    ties = Counter(cons.tolist())
    thr = float(np.percentile(cons, 75)); hc = cons >= thr
    ce = hc & (rsa > G.EXPOSED)
    m["distinct scores"] = len(ties)
    m["tied residues (%)"] = 100 * sum(v for v in ties.values() if v > 1) / len(cons)
    m["highly conserved threshold"] = thr
    m["residues at threshold"] = int((cons == thr).sum())
    m["highly conserved (n)"] = int(hc.sum())
    m["conserved-exposed (n)"] = int(ce.sum())

    # H1: Spearman and buried-vs-exposed Cliff's delta, overall and per domain
    for d in ("all", "CORE", "NMP", "LID"):
        sel = np.ones(len(cons), bool) if d == "all" else dom == d
        s = G.spearman_ci(cons[sel], rsa[sel], key(variant, f"rho|{d}", "rho" if d == "all" else None))
        m[f"rho {d}"] = (s["rho"], s["ci_low"], s["ci_high"])
        w = G.mwu(cons[sel & (rsa < G.BURIED)], cons[sel & (rsa > G.EXPOSED)], key(variant, f"mwu|{d}"))
        m[f"delta buried vs exposed {d}"] = (w["delta"], w["ci_low"], w["ci_high"]) if w.get("testable") else None

    # H2a: annotated vs remaining, Cliff's delta with permutation p
    for name, lab, g6 in (("functional", func, "functional"), ("mobile domain", mobile, "dynamics")):
        w = G.mwu(cons[lab], cons[~lab], key(variant, f"h2c|{g6}"))
        p = G.perm_delta(cons, lab, key(variant, f"h2perm|{g6}"))
        m[f"delta {name} vs rest"] = (w["delta"], w["ci_low"], w["ci_high"], p)

    # H2b: functional enrichment among conserved-exposed residues, all remaining residues as background
    ids = np.arange(len(cons))
    e = G.enrichment(set(ids[ce]), set(ids[func]), set(ids), key(variant, "h2e|functional|all_remaining", "func"))
    m["functional enrichment"] = e
    return m


def fmt(v):
    if v is None:
        return "not testable"
    if isinstance(v, dict):
        return (f"{v['ce_annotated']}/{v['n_ce']} vs {v['bg_annotated']}/{v['n_bg']}; OR {v['odds_ratio']:.2f} "
                f"[{v['or_ci_low']:.2f}, {v['or_ci_high']:.2f}]; EF {v['enrichment_factor']:.2f}; p = {v['p']:.4f}")
    if isinstance(v, tuple):
        s = f"{v[0]:.3f} [{v[1]:.3f}, {v[2]:.3f}]"
        return s + (f"; p = {v[3]:.4f}" if len(v) == 4 else "")
    if isinstance(v, float):
        return f"{v:.4g}" if abs(v) < 1 else f"{v:.1f}"
    return str(v)


def main():
    ann = {r["reference_resnum"]: r for r in read(V2 / "annotation_mapped.tsv")}
    base = {r["reference_resnum"]: r for r in read(V2 / "rsa/conservation_rsa_combined.tsv") if r["included"] == "yes"}
    sc = [r for r in read(SCORES) if r["resnum"] in base]
    rsa = np.array([float(base[r["resnum"]]["rsa_open"]) for r in sc])
    dom = np.array([base[r["resnum"]]["domain"] for r in sc])
    func = np.array([any(ann[r["resnum"]][c] == "yes" for c in G.FUNC_COLS) for r in sc])
    mobile = np.array([ann[r["resnum"]]["conformational_transition"] == "yes" for r in sc])

    cons = {v: np.array([float(r[v]) for r in sc]) for v in VARIANTS}
    res = {v: metrics(v, cons[v], rsa, dom, func, mobile) for v in VARIANTS}
    agree = {v: spearmanr(cons[v], cons["primary_IG4_pre"]).statistic for v in VARIANTS}

    rows = [["metric"] + list(VARIANTS.values()), ["Spearman rho with primary scores"] + [f"{agree[v]:.3f}" for v in VARIANTS]]
    for metric in res["primary_IG4_pre"]:
        rows.append([metric] + [fmt(res[v][metric]) for v in VARIANTS])
    widths = [max(len(r[i]) for r in rows) for i in range(len(rows[0]))]
    for r in rows:
        print("  ".join(c.ljust(w) for c, w in zip(r, widths)))
    with open(OUT, "w", newline="") as fh:
        csv.writer(fh, delimiter="\t").writerows(rows)


if __name__ == "__main__":
    main()
