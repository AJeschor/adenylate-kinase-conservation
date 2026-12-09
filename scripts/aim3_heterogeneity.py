#!/usr/bin/env python3
"""Exploratory Aim 3: heterogeneity of conservation beyond solvent accessibility.

Two descriptive summaries over the 209 included residues of
conservation_rsa_combined.tsv (conservation = -posterior mean site rate; RSA =
open state, 4AKE chain A), with functional annotation from annotation_mapped.tsv
(any of goal6's FUNC_COLS = "yes"; n = 27).

1. Dispersion by RSA class (buried < 0.10, partial 0.10-0.25, exposed > 0.25):
   SD, IQR and MAD (unscaled) per class with 95% bootstrap CIs (each class
   resampled separately), Levene's test (centre = mean) and the Brown-Forsythe
   variant (centre = median). Under Q.YEAST+I+G4 the buried residues take very
   few distinct values, so the same summaries are repeated on the Q.YEAST+R6
   benchmark scores (posthoc_A_scores_per_residue.tsv, fixedtree_R6).

2. Variance partitioning on ranks. Conservation and RSA are rank-transformed
   once over all 209 residues (average ranks); three nested least-squares models:
     M1  rank(cons) ~ rank(RSA)
     M2  rank(cons) ~ rank(RSA) + functional
     M3  rank(cons) ~ rank(RSA) + functional + rank(RSA):functional
   Reported: R^2 of each, the R^2 gained over M1, and sequential partial eta^2
   (functional given RSA = (RSS1 - RSS2)/RSS1; interaction given both =
   (RSS2 - RSS3)/RSS2; functional block = (RSS1 - RSS3)/RSS1). The signed
   partial Spearman correlation of conservation with functional given RSA is
   the same quantity as a correlation. 95% percentile CIs from 10,000 residue
   bootstraps, models refitted in each resample. Descriptive only. Repeated
   with the conservation-defined motif residues (P-loop, DGFPR loop) removed
   and ranks recomputed, since those labels are partly defined by conservation.

Seeds: goal6 rng_for with keys "aim3|...". Unadjusted, outside the H1/H2 families.
Writes results/tables/aim3_heterogeneity.tsv.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from scipy.stats import levene, rankdata

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import goal6_analysis as G  # noqa: E402

V2 = ROOT / "data/processed/v2"
R6 = ROOT / "results/tables/posthoc_A_scores_per_residue.tsv"
OUT = ROOT / "results/tables/aim3_heterogeneity.tsv"
B = 10_000


def read(p):
    with open(p, newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def iqr(x):
    q1, q3 = np.percentile(x, [25, 75])
    return q3 - q1


def mad(x):
    return np.median(np.abs(x - np.median(x)))


def rss(X, y):
    beta, *_ = np.linalg.lstsq(X, y, rcond=None)
    r = y - X @ beta
    return r @ r


def partition(rc, rr, f):
    """R^2 of M1-M3, partial eta^2 terms and the partial correlation for one sample."""
    one = np.ones_like(rc)
    tss = ((rc - rc.mean()) ** 2).sum()
    r1 = rss(np.column_stack([one, rr]), rc)
    r2 = rss(np.column_stack([one, rr, f]), rc)
    r3 = rss(np.column_stack([one, rr, f, rr * f]), rc)
    # signed partial correlation: residualise both on rank(RSA)
    X = np.column_stack([one, rr])
    ec = rc - X @ np.linalg.lstsq(X, rc, rcond=None)[0]
    ef = f - X @ np.linalg.lstsq(X, f, rcond=None)[0]
    return {"R2 M1 (RSA)": 1 - r1 / tss,
            "R2 M2 (+ functional)": 1 - r2 / tss,
            "R2 M3 (+ interaction)": 1 - r3 / tss,
            "R2 gain, M3 over M1": (r1 - r3) / tss,
            "partial eta2, functional | RSA": (r1 - r2) / r1,
            "partial eta2, interaction | RSA, functional": (r2 - r3) / r2,
            "partial eta2, functional block (main + interaction) | RSA": (r1 - r3) / r1,
            "partial Spearman, conservation ~ functional | RSA": ec @ ef / np.sqrt((ec @ ec) * (ef @ ef))}


def main():
    ann = {r["reference_resnum"]: r for r in read(V2 / "annotation_mapped.tsv")}
    rows = [r for r in read(V2 / "rsa/conservation_rsa_combined.tsv") if r["included"] == "yes"]
    cons = np.array([float(r["conservation_score"]) for r in rows])
    rsa = np.array([float(r["rsa_open"]) for r in rows])
    func = np.array([any(ann[r["reference_resnum"]][c] == "yes" for c in G.FUNC_COLS) for r in rows], float)
    cls = np.where(rsa < G.BURIED, "buried", np.where(rsa > G.EXPOSED, "exposed", "partial"))
    print(f"n = {len(rows)}; functional = {int(func.sum())}")
    out = []

    # 1. dispersion by RSA class, primary scores and the Q.YEAST+R6 benchmark
    r6 = {r["resnum"]: float(r["fixedtree_R6"]) for r in read(R6)}
    scores = {"primary": cons, "R6": np.array([r6[r["reference_resnum"]] for r in rows])}
    for label, sc in scores.items():
        groups = {c: sc[cls == c] for c in ("buried", "partial", "exposed")}
        rng = G.rng_for(f"aim3|dispersion|{label}")
        for c, x in groups.items():
            stats = {"SD": lambda v: v.std(ddof=1), "IQR": iqr, "MAD": mad}
            parts = []
            for name, f in stats.items():
                boot = np.array([f(x[rng.integers(len(x), size=len(x))]) for _ in range(B)])
                lo, hi = np.percentile(boot, [2.5, 97.5])
                parts.append(f"{name} {f(x):.3f} [{lo:.3f}, {hi:.3f}]")
                out.append(dict(section=f"dispersion ({label})", quantity=f"{name}, {c} (n = {len(x)})",
                                estimate=f"{f(x):.4f}", ci_low=f"{lo:.4f}", ci_high=f"{hi:.4f}"))
            out.append(dict(section=f"dispersion ({label})", quantity=f"distinct values, {c}",
                            estimate=str(len(np.unique(x))), note=f"median {np.median(x):.4f}"))
            print(f"  {label:<7} {c:<8} n = {len(x):<3} distinct {len(np.unique(x)):<3} median {np.median(x):.3f}  " + "; ".join(parts))
        for name, centre in (("Levene (mean)", "mean"), ("Brown-Forsythe (median)", "median")):
            t = levene(*groups.values(), center=centre)
            out.append(dict(section=f"dispersion ({label})", quantity=name, estimate=f"{t.statistic:.2f}",
                            note=f"W; df = 2, {len(sc) - 3}; p = {t.pvalue:.2g}"))
            print(f"  {label:<7} {name:<24} W = {t.statistic:.2f}, p = {t.pvalue:.2g}")

    # 2. variance partitioning on ranks
    rc, rr = rankdata(cons), rankdata(rsa)
    obs = partition(rc, rr, func)
    rng = G.rng_for("aim3|partition")
    n = len(rc)
    boot = {k: np.empty(B) for k in obs}
    for i in range(B):
        idx = rng.integers(n, size=n)
        for k, v in partition(rc[idx], rr[idx], func[idx]).items():
            boot[k][i] = v
    for k, v in obs.items():
        lo, hi = np.percentile(boot[k], [2.5, 97.5])
        out.append(dict(section="rank partition", quantity=k, estimate=f"{v:.3f}", ci_low=f"{lo:.3f}", ci_high=f"{hi:.3f}"))
        print(f"  {k:<58} {v:.3f} [{lo:.3f}, {hi:.3f}]")

    # sensitivity: drop the conservation-defined motif residues (P-loop, DGFPR loop)
    motif = np.array([any(ann[r["reference_resnum"]][c] == "yes" for c in ("p_loop", "dgfpr_loop")) for r in rows])
    keep = ~motif
    rc2, rr2, f2 = rankdata(cons[keep]), rankdata(rsa[keep]), func[keep]
    obs2 = partition(rc2, rr2, f2)
    rng = G.rng_for("aim3|partition|no_motif")
    n2 = int(keep.sum())
    boot2 = {k: np.empty(B) for k in obs2}
    for i in range(B):
        idx = rng.integers(n2, size=n2)
        for k, v in partition(rc2[idx], rr2[idx], f2[idx]).items():
            boot2[k][i] = v
    print(f"  without motif-defined residues (n = {n2}; functional = {int(f2.sum())}):")
    for k, v in obs2.items():
        lo, hi = np.percentile(boot2[k], [2.5, 97.5])
        out.append(dict(section=f"rank partition, motif residues removed (n = {n2})", quantity=k,
                        estimate=f"{v:.3f}", ci_low=f"{lo:.3f}", ci_high=f"{hi:.3f}"))
        print(f"    {k:<56} {v:.3f} [{lo:.3f}, {hi:.3f}]")

    with open(OUT, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=["section", "quantity", "estimate", "ci_low", "ci_high", "note"],
                           delimiter="\t", restval="")
        w.writeheader()
        w.writerows(out)


if __name__ == "__main__":
    main()
