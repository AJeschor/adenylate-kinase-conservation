#!/usr/bin/env python3
"""H2 circularity check: motif-defined vs non-motif functional residues.

The P-loop (9-15) and DGFPR loop (84-88) were historically delimited partly by
sequence conservation, so their inclusion makes the H2 functional enrichment
partly circular. This splits the 27 functional residues into
  motif_defined         p_loop or dgfpr_loop
  non_motif_functional  any other functional annotation, outside both motifs
and tests each against the 182 non-functional residues only (the other subset is
left out of both the comparison and the permutation universe):
  * Cliff's delta on the conservation score, 95% percentile bootstrap CI and
    two-sided permutation p;
  * conserved-exposed enrichment (score >= 75th percentile, open RSA > 0.25):
    Woolf OR and 95% CI (Haldane +0.5 if any cell is zero), enrichment factor,
    two-sided permutation p.
10,000 resamples/permutations; seeds [20261129, crc32(test key)], as in goal6.

Writes results/tables/h2_motif_circularity.tsv.
"""
import csv
import math
import zlib
from pathlib import Path

import numpy as np
from scipy.stats import mannwhitneyu

ROOT = Path(__file__).resolve().parent.parent
V2 = ROOT / "data/processed/v2"
SEED, N = 20261129, 10000
MOTIF = ["p_loop", "dgfpr_loop"]
OTHER = ["nucleotide_binding", "catalytic", "lys13", "conserved_arg_cluster",
         "d_orienting", "characterised_mutation"]


def read(p):
    with open(p, newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def rng(key):
    return np.random.default_rng([SEED, zlib.crc32(key.encode())])


def cliffs(a, b):
    return 2 * mannwhitneyu(a, b, alternative="two-sided").statistic / (len(a) * len(b)) - 1


def delta_test(a, b, key):
    a, b = np.asarray(a), np.asarray(b); obs = cliffs(a, b)
    r = rng(key + "|boot")
    boot = [cliffs(a[r.integers(0, len(a), len(a))], b[r.integers(0, len(b), len(b))]) for _ in range(N)]
    v = np.concatenate([a, b]); r = rng(key + "|perm"); hits = 0
    for _ in range(N):
        idx = r.permutation(len(v))
        hits += abs(cliffs(v[idx[:len(a)]], v[idx[len(a):]])) >= abs(obs) - 1e-12
    return obs, np.percentile(boot, 2.5), np.percentile(boot, 97.5), (hits + 1) / (N + 1)


def enrichment(in_set, is_ce, key):
    in_set, is_ce = np.asarray(in_set), np.asarray(is_ce)
    a = int((in_set & is_ce).sum()); b = int((~in_set & is_ce).sum())
    c = int((in_set & ~is_ce).sum()); d = int((~in_set & ~is_ce).sum())
    cells = [x + 0.5 for x in (a, b, c, d)] if 0 in (a, b, c, d) else [a, b, c, d]
    orr = cells[0] * cells[3] / (cells[1] * cells[2])
    se = math.sqrt(sum(1 / x for x in cells))
    # enrichment factor: share of CE residues in the set / share of non-CE residues in the set
    ef = (a / (a + b)) / (c / (c + d))
    r = rng(key); k = int(in_set.sum())
    sims = np.array([is_ce[r.choice(len(is_ce), k, replace=False)].sum() for _ in range(N)])
    e = sims.mean(); p = (np.sum(np.abs(sims - e) >= abs(a - e) - 1e-12) + 1) / (N + 1)
    return dict(ce_in=a, ce_total=a + b, bg_in=c, bg_total=c + d, odds_ratio=orr,
                or_lo=math.exp(math.log(orr) - 1.96 * se), or_hi=math.exp(math.log(orr) + 1.96 * se),
                enrichment_factor=ef, expected_ce_in=e, enrich_p=p, haldane=0 in (a, b, c, d))


def main():
    ann = {r["reference_resnum"]: r for r in read(V2 / "annotation_mapped.tsv")}
    tab = [r for r in read(V2 / "rsa/conservation_rsa_combined.tsv") if r["included"] == "yes"]
    cons = np.array([float(r["conservation_score"]) for r in tab])
    rsa = np.array([float(r["rsa_open"]) for r in tab])
    ce = (cons >= np.percentile(cons, 75)) & (rsa > 0.25)

    yes = lambda r, cols: any(ann[r["reference_resnum"]][c] == "yes" for c in cols)
    motif = np.array([yes(r, MOTIF) for r in tab])
    other = np.array([yes(r, OTHER) for r in tab]) & ~motif
    nonfunc = ~motif & ~other
    print(f"n = {len(tab)}; conserved-exposed = {ce.sum()}; motif_defined = {motif.sum()}; "
          f"non_motif_functional = {other.sum()}; non-functional = {nonfunc.sum()}")

    rows = []
    for name, sub in (("motif_defined", motif), ("non_motif_functional", other)):
        keep = sub | nonfunc                       # subset + non-functional background
        d, lo, hi, p = delta_test(cons[sub], cons[nonfunc], f"circ|delta|{name}")
        e = enrichment(sub[keep], ce[keep], f"circ|enrich|{name}")
        members = ", ".join(f"{r['aa']}{r['reference_resnum']}" for r, s in zip(tab, sub) if s)
        rows.append(dict(set=name, n=int(sub.sum()), members=members, delta=d, delta_lo=lo, delta_hi=hi,
                         delta_p=p, **e))
        print(f"\n{name} (n = {sub.sum()}): {members}")
        print(f"  Cliff's delta vs non-functional = {d:.3f} [{lo:.3f}, {hi:.3f}], perm p = {p:.4f}")
        print(f"  CE {e['ce_in']}/{e['ce_total']} vs non-CE {e['bg_in']}/{e['bg_total']}: OR {e['odds_ratio']:.2f} "
              f"[{e['or_lo']:.2f}, {e['or_hi']:.2f}]{' (Haldane)' if e['haldane'] else ''}, "
              f"EF {e['enrichment_factor']:.2f}, perm p = {e['enrich_p']:.4f}")

    out = ROOT / "results/tables/h2_motif_circularity.tsv"
    with open(out, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]), delimiter="\t")
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{v:.4g}" if isinstance(v, float) else v) for k, v in r.items()})


if __name__ == "__main__":
    main()
