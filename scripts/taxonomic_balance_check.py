#!/usr/bin/env python3
"""Taxonomic-balance sensitivity check for the conservation-RSA correlation.

The 355 primary sequences span 253 genera (at most 8 per genus). Genus is the
first word of the organism field in each FASTA header. Three checks, each
correlated (Spearman) with open-state RSA over the 209 included residues:

  1. Shannon baseline (-entropy over the 20 standard residues; gaps ignored, as
     in goal4_conservation.py), unweighted and genus-weighted (each sequence
     weighted 1 / number of sequences in its genus).
  2. Shannon on 1,000 random one-per-genus subsamples (n = 253; Escherichia is
     always represented by P69441).
  3. Phylogenetic score (-posterior mean site rate) re-estimated by IQ-TREE on
     the first K of those subsamples (default 10): primary alignment rows
     subset, primary tree pruned to the subsample and held fixed, model fixed
     to Q.YEAST+I+G4 (branch lengths and model parameters re-optimised).

Seed 20261129. Writes results/tables/taxonomic_balance_check.tsv; IQ-TREE
working files go to a temporary directory and are discarded.
"""
import argparse
import csv
import math
import shutil
import subprocess
import tempfile
from collections import Counter, defaultdict
from pathlib import Path

import numpy as np
from Bio import Phylo, SeqIO
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parent.parent
V2 = ROOT / "data/processed/v2"
MSA = V2 / "msa/primary_linsi.fasta"
TREE = V2 / "iqtree/primary.treefile"
MAPPING = V2 / "conservation/primary_mapping.tsv"
COMBINED = V2 / "rsa/conservation_rsa_combined.tsv"
OUT = ROOT / "results/tables/taxonomic_balance_check.tsv"
SEED, NSUB, REF = 20261129, 1000, "P69441"
STD = set("ACDEFGHIKLMNPQRSTVWY")


def read_tsv(p):
    with open(p, newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def entropy_scores(seqs, cols, weights=None):
    """-Shannon entropy per alignment column (0-based), gaps/non-standard ignored."""
    weights = np.ones(len(seqs)) if weights is None else weights
    out = []
    for c in cols:
        f = defaultdict(float)
        for s, w in zip(seqs, weights):
            if s[c] in STD:
                f[s[c]] += w
        tot = sum(f.values())
        out.append(sum((v / tot) * math.log2(v / tot) for v in f.values()) if tot else float("nan"))
    return np.array(out)


def iqtree_scores(recs, ids, tree, cols, workdir, rep):
    fa, nwk, pre = workdir / f"s{rep}.fasta", workdir / f"s{rep}.nwk", workdir / f"s{rep}"
    with open(fa, "w") as fh:
        for i in ids:
            fh.write(f">{i}\n{recs[i]}\n")
    t = Phylo.read(TREE, "newick")
    for leaf in t.get_terminals():
        leaf.name = leaf.name.split("|")[0]
    keep = set(ids)
    for leaf in [l for l in t.get_terminals() if l.name not in keep]:
        t.prune(leaf)
    Phylo.write(t, nwk, "newick")
    subprocess.run(["iqtree3", "-s", fa, "-te", nwk, "-m", "Q.YEAST+I+G4", "--rate", "-seed", str(SEED),
                    "-T", "4", "-pre", pre, "-quiet", "-redo"], check=True)
    rate = {}
    for line in open(f"{pre}.rate"):
        p = line.split()
        if p and p[0].isdigit():
            rate[int(p[0])] = float(p[1])
    return -np.array([rate[c + 1] for c in cols])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--iqtree-reps", type=int, default=10)
    args = ap.parse_args()

    recs, genus = {}, {}
    for r in SeqIO.parse(MSA, "fasta"):
        acc = r.description.split("|")[0]
        recs[acc] = str(r.seq).upper()
        genus[acc] = r.description.split("|")[2].split()[0]
    ids = list(recs)
    gcount = Counter(genus.values())
    print(f"{len(ids)} sequences, {len(gcount)} genera, max {max(gcount.values())} per genus; "
          f"Escherichia n = {gcount[genus[REF]]}")

    colmap = {int(r["reference_resnum"]): int(r["alignment_column"]) - 1 for r in read_tsv(MAPPING)}
    rows = [r for r in read_tsv(COMBINED) if r["included"] == "yes"]
    cols = [colmap[int(r["reference_resnum"])] for r in rows]
    rsa = np.array([float(r["rsa_open"]) for r in rows])
    primary = np.array([float(r["conservation_score"]) for r in rows])

    results = []
    def report(label, score, n_seq, extra=""):
        rho = spearmanr(score, rsa).statistic
        agree = spearmanr(score, primary).statistic
        results.append(dict(check=label, n_sequences=n_seq, rho=rho, rho_vs_primary_score=agree))
        print(f"  {label:<42} n_seq={n_seq:<4} rho = {rho:.4f}  (agreement with primary score {agree:.3f}){extra}")

    report("primary phylogenetic score (-rate)", primary, len(ids))
    seqs = [recs[i] for i in ids]
    report("Shannon, unweighted", entropy_scores(seqs, cols), len(ids))
    w = np.array([1 / gcount[genus[i]] for i in ids])
    report("Shannon, genus-weighted", entropy_scores(seqs, cols, w), len(ids))

    # one-per-genus subsamples
    by_genus = defaultdict(list)
    for i in ids:
        by_genus[genus[i]].append(i)
    rng = np.random.default_rng(SEED)
    subs = [[REF if g == genus[REF] else members[rng.integers(len(members))] for g, members in sorted(by_genus.items())]
            for _ in range(NSUB)]
    rhos = np.array([spearmanr(entropy_scores([recs[i] for i in s], cols), rsa).statistic for s in subs])
    lo, hi = np.percentile(rhos, [2.5, 97.5])
    results.append({"check": f"Shannon, one per genus ({NSUB} subsamples)", "n_sequences": len(subs[0]),
                    "rho": float(np.median(rhos)), "rho_p2.5": lo, "rho_p97.5": hi})
    print(f"  {'Shannon, one per genus (' + str(NSUB) + ' subsamples)':<42} n_seq={len(subs[0]):<4} "
          f"median rho = {np.median(rhos):.4f}  [2.5-97.5%: {lo:.4f}, {hi:.4f}]")

    # phylogenetic score on the first K subsamples
    if args.iqtree_reps and shutil.which("iqtree3"):
        work = Path(tempfile.mkdtemp(prefix="taxbal_"))
        try:
            prho, pagree = [], []
            for k in range(args.iqtree_reps):
                sc = iqtree_scores(recs, subs[k], TREE, cols, work, k)
                prho.append(spearmanr(sc, rsa).statistic); pagree.append(spearmanr(sc, primary).statistic)
                print(f"    IQ-TREE subsample {k + 1}: rho = {prho[-1]:.4f} (agreement {pagree[-1]:.3f})")
        finally:
            shutil.rmtree(work, ignore_errors=True)
        results.append({"check": f"-rate, one per genus ({args.iqtree_reps} subsamples, fixed pruned tree)",
                        "n_sequences": len(subs[0]), "rho": float(np.median(prho)),
                        "rho_min": min(prho), "rho_max": max(prho), "rho_vs_primary_score": float(np.median(pagree))})
        print(f"  -rate, one per genus: median rho = {np.median(prho):.4f} (range {min(prho):.4f} to {max(prho):.4f})")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    fields = list(dict.fromkeys(k for r in results for k in r))
    with open(OUT, "w", newline="") as fh:
        wr = csv.DictWriter(fh, fieldnames=fields, delimiter="\t", restval="")
        wr.writeheader()
        for r in results:
            wr.writerow({k: (f"{v:.4g}" if isinstance(v, float) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
