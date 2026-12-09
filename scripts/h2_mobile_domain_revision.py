#!/usr/bin/env python3
"""H2 revision: mobile-domain membership (NMP + LID) and its annotated subset.

The 68-residue set formerly called "dynamics" is every residue in the NMP
(30-59) and LID (122-159) domains. It is renamed ``mobile_domain`` and tested
as a domain-membership contrast (NMP + LID vs CORE). The 11 of those residues
whose annotation row carries an evidence tier other than "none" are analysed
separately as ``mobile_domain_annotated`` (exploratory). All 11 also belong
to the H2 functional set (9 nucleotide-binding, 2 D-orienting): their evidence
tier comes from those annotations, not from residue-level dynamics data. The
script therefore also compares the subset with the other 16 functional
residues, which is the comparison that could separate the two.

For each set:
  * Cliff's delta, set vs all other analysed residues, on the conservation
    score; two-sided permutation p (10,000 label permutations); 95% percentile
    bootstrap CI (10,000 resamples, each group resampled independently).
  * Enrichment in the conserved-exposed set (conservation >= 75th percentile,
    i.e. >= -0.16498, n = 57; open-state RSA > 0.25) against three
    backgrounds: all remaining residues, exposed-not-conserved, buried
    (RSA < 0.10). Woolf odds ratio and 95% CI, with Haldane +0.5 added to every
    cell when any cell is zero; enrichment factor; two-sided permutation p
    (10,000 permutations of set labels within the CE + background universe).

Statistic definitions and the per-test seeding scheme are those of
goal6_analysis.py. Seeds are [20261129, crc32(key)]. Keys follow goal6 so
that values already reported reproduce exactly: the mobile-domain tests use the
primary H2 keys ("primary|...|dynamics"), the annotated subset uses the
"dyn_evidence" sensitivity keys. The two extra backgrounds for the subset and
the within-functional comparison are new.

Inputs : data/processed/v2/rsa/conservation_rsa_combined.tsv
         data/processed/v2/annotation_mapped.tsv
Outputs: results/tables/h2_mobile_domain_revision.tsv (one row per test)
         results/tables/h2_mobile_domain_residues.tsv (set membership)
"""
import csv
import math
import zlib
from pathlib import Path

import numpy as np
from scipy.stats import mannwhitneyu

ROOT = Path(__file__).resolve().parent.parent
V2 = ROOT / "data/processed/v2"
COMBINED = V2 / "rsa/conservation_rsa_combined.tsv"
ANNOT = V2 / "annotation_mapped.tsv"
TAB = ROOT / "results/tables"

SEED, NBOOT, NPERM = 20261129, 10000, 10000
BURIED, EXPOSED = 0.10, 0.25
FUNC_COLS = ["nucleotide_binding", "catalytic", "p_loop", "dgfpr_loop", "lys13",
             "conserved_arg_cluster", "d_orienting", "characterised_mutation"]

# name -> seed-key stem (goal6 keys; see module docstring)
SETS = {"mobile_domain": "primary|{test}|dynamics",
        "mobile_domain_annotated": "dyn_evidence|{test}|dynamics"}


def read_tsv(path):
    with open(path, newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def rng_for(key):
    return np.random.default_rng([SEED, zlib.crc32(key.encode())])


# ----------------------------------------------------------------- data
def load_table():
    ann = {int(r["reference_resnum"]): r for r in read_tsv(ANNOT)}
    tab = []
    for r in read_tsv(COMBINED):
        if r["included"] != "yes":
            continue
        n = int(r["reference_resnum"]); a = ann[n]
        in_mobile = a["conformational_transition"] == "yes"
        tab.append(dict(
            resnum=n, aa=r["aa"], domain=r["domain"],
            cons=float(r["conservation_score"]), rsa=float(r["rsa_open"]),
            mobile_domain=in_mobile,
            mobile_domain_annotated=in_mobile and a["evidence_tier"] != "none",
            evidence_tier=a["evidence_tier"],
            functional=any(a[c] == "yes" for c in FUNC_COLS),
            annotations=";".join(c for c in FUNC_COLS if a[c] == "yes"),
        ))
    tab.sort(key=lambda t: t["resnum"])
    return tab


def classify(tab):
    cons = np.array([t["cons"] for t in tab])
    thr = float(np.percentile(cons, 75))
    for t in tab:
        t["rsa_class"] = "buried" if t["rsa"] < BURIED else ("exposed" if t["rsa"] > EXPOSED else "partial")
        t["highly_conserved"] = t["cons"] >= thr
        t["conserved_exposed"] = t["highly_conserved"] and t["rsa_class"] == "exposed"
    return thr


# ----------------------------------------------------------- statistics
def cliffs_delta(a, b):
    u = mannwhitneyu(a, b, alternative="two-sided").statistic  # ties count 0.5
    return 2 * u / (len(a) * len(b)) - 1


def delta_test(values, labels, key_stem):
    v = np.asarray(values, float); lab = np.asarray(labels, bool)
    a, b = v[lab], v[~lab]
    obs = cliffs_delta(a, b)

    rng = rng_for(key_stem.format(test="h2c"))
    boot = np.array([cliffs_delta(a[rng.integers(0, len(a), len(a))], b[rng.integers(0, len(b), len(b))])
                     for _ in range(NBOOT)])

    rng = rng_for(key_stem.format(test="h2perm")); k = len(a); hits = 0
    for _ in range(NPERM):
        perm = np.zeros(len(v), bool); perm[rng.choice(len(v), k, replace=False)] = True
        hits += abs(cliffs_delta(v[perm], v[~perm])) >= abs(obs) - 1e-12
    return dict(n_set=len(a), n_rest=len(b), median_set=float(np.median(a)), median_rest=float(np.median(b)),
                delta=obs, delta_ci_low=float(np.percentile(boot, 2.5)), delta_ci_high=float(np.percentile(boot, 97.5)),
                mwu_p=float(mannwhitneyu(a, b, alternative="two-sided").pvalue), perm_p=(hits + 1) / (NPERM + 1))


def enrichment(ce, fam, universe, key):
    U = sorted(universe); CE = [r for r in U if r in ce]; bg = [r for r in U if r not in ce]
    a = sum(r in fam for r in CE); b = len(CE) - a; c = sum(r in fam for r in bg); d = len(bg) - c
    haldane = 0 in (a, b, c, d)
    aa, bb, cc, dd = (x + 0.5 for x in (a, b, c, d)) if haldane else (a, b, c, d)
    orr = (aa * dd) / (bb * cc); se = math.sqrt(1 / aa + 1 / bb + 1 / cc + 1 / dd)
    ef = (a / len(CE)) / (c / len(bg)) if c else float("inf")

    rng = rng_for(key); lab_ce = np.array([r in ce for r in U]); k = sum(r in fam for r in U)
    sims = np.empty(NPERM)
    for i in range(NPERM):
        perm = np.zeros(len(U), bool); perm[rng.choice(len(U), k, replace=False)] = True
        sims[i] = (perm & lab_ce).sum()
    e = sims.mean(); p = (np.sum(np.abs(sims - e) >= abs(a - e) - 1e-12) + 1) / (NPERM + 1)
    return dict(n_ce=len(CE), n_bg=len(bg), ce_in_set=a, bg_in_set=c, haldane=haldane,
                odds_ratio=orr, or_ci_low=math.exp(math.log(orr) - 1.96 * se),
                or_ci_high=math.exp(math.log(orr) + 1.96 * se),
                enrichment_factor=ef, expected_ce_in_set=float(e), perm_p=float(p))


# ----------------------------------------------------------------- main
def fmt(x, nd=4):
    if isinstance(x, bool):
        return "yes" if x else "no"
    if isinstance(x, float):
        return "inf" if math.isinf(x) else f"{x:.{nd}g}"
    return str(x)


def main():
    tab = load_table()
    thr = classify(tab)
    ce = {t["resnum"] for t in tab if t["conserved_exposed"]}
    backgrounds = {
        "all_remaining": {t["resnum"] for t in tab},
        "exposed_not_conserved": {t["resnum"] for t in tab if t["rsa_class"] == "exposed"},
        "buried": ce | {t["resnum"] for t in tab if t["rsa_class"] == "buried"},
    }
    n_hc = sum(t["highly_conserved"] for t in tab)
    print(f"n = {len(tab)}; highly conserved >= {thr:.5f} (n = {n_hc}); conserved-exposed n = {len(ce)}")

    out = []
    for name, stem in SETS.items():
        fam = {t["resnum"] for t in tab if t[name]}
        d = delta_test([t["cons"] for t in tab], [t[name] for t in tab], stem)
        out.append(dict(set=name, test="cliffs_delta", background="all_remaining", **d))
        for bname, uni in backgrounds.items():
            e = enrichment(ce, fam, uni, stem.format(test="h2e") + f"|{bname}")
            out.append(dict(set=name, test="enrichment", background=bname, **e))
        overlap = sum(t[name] and t["functional"] for t in tab)
        print(f"\n{name}: n = {len(fam)}, of which {overlap} are in the H2 functional set")
        print(f"  Cliff's delta = {d['delta']:.3f} [{d['delta_ci_low']:.3f}, {d['delta_ci_high']:.3f}], "
              f"perm p = {d['perm_p']:.4f}")
        for r in out[-3:]:
            print(f"  {r['background']:<22} CE {r['ce_in_set']}/{r['n_ce']} vs bg {r['bg_in_set']}/{r['n_bg']}; "
                  f"OR {r['odds_ratio']:.2f} [{r['or_ci_low']:.2f}, {r['or_ci_high']:.2f}]"
                  f"{' (Haldane)' if r['haldane'] else ''}; EF {fmt(r['enrichment_factor'], 3)}; perm p = {r['perm_p']:.4f}")

    # Curated subset vs the other functional residues: does the subset carry
    # anything beyond its functional annotation?
    func = [t for t in tab if t["functional"]]
    w = delta_test([t["cons"] for t in func], [t["mobile_domain_annotated"] for t in func],
                   "revision|{test}|curated_within_functional")  # key kept from first run
    out.append(dict(set="mobile_domain_annotated", test="cliffs_delta", background="other_functional", **w))
    print(f"\nmobile_domain_annotated vs other functional residues (n = {w['n_set']} vs {w['n_rest']}): "
          f"Cliff's delta = {w['delta']:.3f} [{w['delta_ci_low']:.3f}, {w['delta_ci_high']:.3f}], perm p = {w['perm_p']:.4f}")

    TAB.mkdir(parents=True, exist_ok=True)
    cols = ["set", "test", "background", "n_set", "n_rest", "median_set", "median_rest", "delta", "delta_ci_low",
            "delta_ci_high", "mwu_p", "n_ce", "n_bg", "ce_in_set", "bg_in_set", "expected_ce_in_set", "haldane",
            "odds_ratio", "or_ci_low", "or_ci_high", "enrichment_factor", "perm_p"]
    with open(TAB / "h2_mobile_domain_revision.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t"); w.writerow(cols)
        for r in out:
            w.writerow([fmt(r[c]) if c in r else "" for c in cols])
    rcols = ["resnum", "aa", "domain", "cons", "rsa", "rsa_class", "highly_conserved", "conserved_exposed",
             "mobile_domain", "mobile_domain_annotated", "evidence_tier", "functional", "annotations"]
    with open(TAB / "h2_mobile_domain_residues.tsv", "w", newline="") as fh:
        w = csv.writer(fh, delimiter="\t"); w.writerow(rcols)
        for t in tab:
            w.writerow([fmt(t[c], 5) for c in rcols])


if __name__ == "__main__":
    main()
