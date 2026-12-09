#!/usr/bin/env python3
"""3D spatial block bootstrap for the conservation-RSA Spearman correlation.

Residue positions are side-chain centroids from 4AKE chain A (C-alpha for Gly;
highest-occupancy altloc, as parsed by Bio.PDB), for the 209 included residues.
Each resample draws seed residues uniformly at random and adds every residue
whose centroid lies within R of the seed (the seed included), with
replacement, until at least 209 residues are drawn; the last neighbourhood is
taken in random order and the sample is truncated to 209. Spearman's rho is
computed on the resampled (conservation, open RSA) pairs.

Two seed schemes. "uniform" draws seeds with equal probability, as specified;
because buried residues have many more neighbours than exposed ones, they are
then over-represented in every resample and rho is attenuated. "balanced" draws
seeds with probabilities p (non-negative least squares, A p ~ 1, A the
neighbourhood indicator matrix) so that every residue has close to the same
expected inclusion; it is the less biased of the two.

10,000 resamples per radius R in {8, 10, 12, 15} A and scheme, plus the i.i.d.
residue bootstrap (R = 0) for reference; generators seeded [20261129, R, s]
(s = 0 uniform, 1 balanced). Reports the bootstrap mean, the 95% percentile CI
and its width relative to the i.i.d. interval.

Writes results/tables/nonindependence_3d_bootstrap.tsv.
"""
import csv
from pathlib import Path

import numpy as np
from Bio.PDB import PDBParser
from scipy.optimize import nnls
from scipy.stats import rankdata

ROOT = Path(__file__).resolve().parent.parent
PDB = ROOT / "data/reference/structures/4AKE.pdb"
COMBINED = ROOT / "data/processed/v2/rsa/conservation_rsa_combined.tsv"
OUT = ROOT / "results/tables/nonindependence_3d_bootstrap.tsv"
SEED, B, RADII = 20261129, 10000, [8.0, 10.0, 12.0, 15.0]
BACKBONE = {"N", "CA", "C", "O", "OXT"}


def spearman(x, y):
    rx, ry = rankdata(x), rankdata(y)
    return np.corrcoef(rx, ry)[0, 1]


def centroids(resnums):
    chain = PDBParser(QUIET=True).get_structure("4AKE", PDB)[0]["A"]
    xyz = []
    for n in resnums:
        res = chain[n]
        side = [a.coord for a in res if a.get_id() not in BACKBONE and a.element != "H"]
        xyz.append(np.mean(side, axis=0) if side else res["CA"].coord)   # Gly -> CA
    return np.array(xyz)


def resample(neigh, n, rng, p=None):
    idx = []
    while len(idx) < n:
        ball = neigh[rng.choice(n, p=p)]
        idx.extend(rng.permutation(ball))
    return np.array(idx[:n])


def main():
    with open(COMBINED, newline="") as fh:
        rows = [r for r in csv.DictReader(fh, delimiter="\t") if r["included"] == "yes"]
    resnums = [int(r["reference_resnum"]) for r in rows]
    cons = np.array([float(r["conservation_score"]) for r in rows])
    rsa = np.array([float(r["rsa_open"]) for r in rows])
    n = len(rows)
    obs = spearman(cons, rsa)

    xyz = centroids(resnums)
    dist = np.linalg.norm(xyz[:, None, :] - xyz[None, :, :], axis=-1)
    print(f"n = {n}; observed rho = {obs:.4f}")

    out, iid_width = [], None
    runs = [(0.0, "iid")] + [(R, s) for R in RADII for s in ("uniform", "balanced")]
    for R, scheme in runs:
        A = (dist <= R) if R else np.eye(n, dtype=bool)
        neigh = [np.where(A[i])[0] for i in range(n)]
        p = None
        if scheme == "balanced":
            p = nnls(A.astype(float), np.ones(n))[0]; p /= p.sum()
        inc = A.astype(float) @ (p if p is not None else np.full(n, 1 / n))
        rng = np.random.default_rng([SEED, int(R), int(scheme == "balanced")])
        boot = np.empty(B)
        for b in range(B):
            idx = resample(neigh, n, rng, p)
            boot[b] = spearman(cons[idx], rsa[idx])
        lo, hi = np.percentile(boot, [2.5, 97.5])
        width = hi - lo
        iid_width = iid_width or width
        sizes = np.array([len(x) for x in neigh])
        row = dict(radius_A=R, scheme=scheme, inclusion_cv=inc.std() / inc.mean(), mean_neighbourhood=sizes.mean(), median_neighbourhood=float(np.median(sizes)),
                   boot_mean=boot.mean(), boot_sd=boot.std(ddof=1), ci_low=lo, ci_high=hi, ci_width=width,
                   width_vs_iid_pct=100 * (width / iid_width - 1))
        out.append(row)
        label = "i.i.d." if not R else f"R={R:.0f} {scheme}"
        print(f"  {label:<14} inclusion CV {row['inclusion_cv']:.2f}  neighbourhood {row['mean_neighbourhood']:5.1f} (median {row['median_neighbourhood']:.0f})  "
              f"mean {boot.mean():.3f}  95% CI [{lo:.3f}, {hi:.3f}]  width {width:.3f} ({row['width_vs_iid_pct']:+.1f}% vs i.i.d.)")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    with open(OUT, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(out[0]), delimiter="\t")
        w.writeheader()
        for r in out:
            w.writerow({k: (f"{v:.4g}" if isinstance(v, float) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
