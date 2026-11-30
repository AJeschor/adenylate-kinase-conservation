#!/usr/bin/env python3
"""Goal 6 (pre-registered hypothesis tests) + Goal 7 sensitivity analyses — v2 data.

Implements docs/execution_steps.md Goal 6 / Goal 7 (decision D7), the gap rule
(reports/reviews/gap-occupancy-rule.md), and the decisions and implementation
choices in reports/reviews/analysis-decisions-2026-11-29.md. Committed before its
first run. Scope: association only; no causation; no predictive modelling; only
conservation, RSA and annotation are used.

  H1  Spearman rho(conservation, RSA_4AKE) overall + per domain (bootstrap CI);
      Mann-Whitney U buried (<0.10) vs exposed (>0.25), Cliff's delta + CI;
      three-class summary.
  H2  (a) annotated vs remaining conservation: permutation on Cliff's delta (+ MWU);
      (b) enrichment of annotated residues in the conserved-exposed set vs three
      backgrounds: OR + CI, enrichment factor, permutation p;
      conserved-exposed members listed with annotation and open/closed context.
  H3  descriptive only: conservation spread within RSA classes, conserved-exposed at
      annotated sites, H1 within annotation strata. No model fitting.
  BH-FDR per family (H1, H2). Sensitivity analyses: unadjusted robustness checks.

Writes results/07_hypothesis_tests.md, results/08_sensitivity_analyses.md,
results/tables/goal6_*.tsv and data/processed/v2/goal6/goal6_results.json.
"""
import csv
import json
import math
import zlib
from collections import Counter, OrderedDict
from pathlib import Path

import numpy as np
from scipy.stats import mannwhitneyu, spearmanr
from statsmodels.stats.multitest import multipletests

ROOT = Path(__file__).resolve().parent.parent
V2 = ROOT / "data/processed/v2"; CONS = V2 / "conservation"; RSA = V2 / "rsa"
OUT = ROOT / "results"; TAB = OUT / "tables"; JOUT = V2 / "goal6"
SEED, NBOOT, NPERM = 20261129, 10000, 10000
ALPHA_Q = 0.05
GAP_PRIMARY = 0.5
BURIED, EXPOSED = 0.10, 0.25
FUNC_COLS = ["nucleotide_binding", "catalytic", "p_loop", "dgfpr_loop", "lys13",
             "conserved_arg_cluster", "d_orienting", "characterised_mutation"]


# ------------------------------------------------------------------ io
def rows(p):
    with open(p, newline="") as fh:
        return list(csv.DictReader(fh, delimiter="\t"))


def fnum(x):
    try:
        v = float(x)
        return v if v == v else None
    except (TypeError, ValueError):
        return None


def load():
    ann = {int(r["reference_resnum"]): r for r in rows(V2 / "annotation_mapped.tsv")}
    rsa = {}
    for name, f in (("A", RSA / "rsa_per_state.tsv"), ("AU", RSA / "rsa_per_state_au.tsv")):
        for r in rows(f):
            n = int(r["residue_id"].split(":")[2])
            rsa.setdefault(n, {})[f"{r['pdb_id']}_{name}"] = fnum(r["rsa"])
            if name == "A" and r["pdb_id"] == "4AKE":
                rsa[n]["4AKE_A_freesasa_scale"] = fnum(r["rel_total_freesasa"])
    cons = {}
    for f in sorted(CONS.glob("*_phylo.tsv")):
        v = f.name[:-len("_phylo.tsv")]
        cons[v] = {int(r["reference_resnum"]): dict(score=fnum(r["conservation_score"]), rate=fnum(r["site_rate_raw"]),
                                                    entropy=fnum(r["conservation_entropy"]), gap=fnum(r["gap_occupancy"]))
                   for r in rows(f) if r["reference_resnum"]}
    return ann, rsa, cons


# ------------------------------------------------------------- statistics
def rng_for(key):
    return np.random.default_rng([SEED, zlib.crc32(key.encode())])


def spearman_ci(x, y, key):
    x, y = np.asarray(x, float), np.asarray(y, float); n = len(x)
    res = spearmanr(x, y); rng = rng_for(key); bs = np.empty(NBOOT)
    for i in range(NBOOT):
        idx = rng.integers(0, n, n); bs[i] = spearmanr(x[idx], y[idx]).statistic
    bs = bs[np.isfinite(bs)]
    return dict(n=n, rho=float(res.statistic), p=float(res.pvalue),
                ci_low=float(np.percentile(bs, 2.5)), ci_high=float(np.percentile(bs, 97.5)))


def cliffs_delta(a, b):
    a, b = np.asarray(a, float), np.asarray(b, float)
    if len(a) == 0 or len(b) == 0:
        return float("nan")
    u = mannwhitneyu(a, b, alternative="two-sided").statistic   # U for a (ties count 0.5)
    return 2 * u / (len(a) * len(b)) - 1


def delta_ci(a, b, key):
    a, b = np.asarray(a, float), np.asarray(b, float); rng = rng_for(key); bs = np.empty(NBOOT)
    for i in range(NBOOT):
        bs[i] = cliffs_delta(a[rng.integers(0, len(a), len(a))], b[rng.integers(0, len(b), len(b))])
    return float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))


def mwu(a, b, key):
    out = dict(n1=len(a), n2=len(b), median1=float(np.median(a)) if len(a) else None,
               median2=float(np.median(b)) if len(b) else None)
    if len(a) < 3 or len(b) < 3:
        out.update(testable=False); return out
    r = mannwhitneyu(a, b, alternative="two-sided")
    lo, hi = delta_ci(a, b, key)
    out.update(testable=True, U=float(r.statistic), p=float(r.pvalue), delta=cliffs_delta(a, b), ci_low=lo, ci_high=hi)
    return out


def perm_delta(values, labels, key):
    """Two-sided permutation p for Cliff's delta (labelled vs unlabelled), labels permuted preserving n."""
    v = np.asarray(values, float); lab = np.asarray(labels, bool); rng = rng_for(key)
    obs = cliffs_delta(v[lab], v[~lab]); k = int(lab.sum()); hits = 0
    for _ in range(NPERM):
        perm = np.zeros(len(v), bool); perm[rng.choice(len(v), k, replace=False)] = True
        if abs(cliffs_delta(v[perm], v[~perm])) >= abs(obs) - 1e-12:
            hits += 1
    return (hits + 1) / (NPERM + 1)


def enrichment(ce, fam, universe, key):
    """ce, fam: sets of residues; universe: CE ∪ background. Labels permuted within universe."""
    U = sorted(universe); bg = [r for r in U if r not in ce]; CE = [r for r in U if r in ce]
    a = sum(r in fam for r in CE); b = len(CE) - a; c = sum(r in fam for r in bg); d = len(bg) - c
    out = dict(n_ce=len(CE), n_bg=len(bg), ce_annotated=a, bg_annotated=c)
    if len(CE) == 0 or len(bg) == 0 or (a + c) == 0:
        out.update(testable=False); return out
    aa, bb, cc, dd = (x + 0.5 for x in (a, b, c, d)) if 0 in (a, b, c, d) else (a, b, c, d)
    orr = (aa * dd) / (bb * cc); se = math.sqrt(1 / aa + 1 / bb + 1 / cc + 1 / dd)
    ef = (a / len(CE)) / (c / len(bg)) if c else float("inf")
    rng = rng_for(key); lab = np.array([r in fam for r in U]); isce = np.array([r in ce for r in U])
    k = int(lab.sum()); sims = np.empty(NPERM)
    for i in range(NPERM):
        perm = np.zeros(len(U), bool); perm[rng.choice(len(U), k, replace=False)] = True
        sims[i] = (perm & isce).sum()
    e = sims.mean(); p = (np.sum(np.abs(sims - e) >= abs(a - e) - 1e-12) + 1) / (NPERM + 1)
    out.update(testable=True, odds_ratio=orr, or_ci_low=math.exp(math.log(orr) - 1.96 * se),
               or_ci_high=math.exp(math.log(orr) + 1.96 * se), enrichment_factor=ef, expected_ce_annotated=float(e), p=float(p))
    return out


# --------------------------------------------------------- analysis table
def build(ann, rsa, cons, variant="primary", score="score", rsa_key="4AKE_A", gap_thr=GAP_PRIMARY):
    tab, excluded = [], []
    for n in range(1, 215):
        a = ann[n]; c = cons[variant].get(n); r = rsa.get(n, {})
        val = None if c is None else (-c["entropy"] if score == "entropy" and c["entropy"] is not None else c.get(score))
        rec = dict(resnum=n, aa=a["aa"], domain=a["domain"], cons=val, rate=None if c is None else c["rate"],
                   gap=None if c is None else c["gap"], rsa=r.get(rsa_key), rsa_open=r.get("4AKE_A"), rsa_closed=r.get("1AKE_A"),
                   functional=any(a[k] == "yes" for k in FUNC_COLS),
                   functional_annot_tier=any(a[k] == "yes" for k in FUNC_COLS) and a["evidence_tier"] == "annotation",
                   nucleotide_binding=a["nucleotide_binding"] == "yes", catalytic=a["catalytic"] == "yes",
                   characterised_mutation=a["characterised_mutation"] == "yes",
                   dynamics=a["conformational_transition"] == "yes",
                   dynamics_evidence=a["conformational_transition"] == "yes" and a["evidence_tier"] != "none",
                   evidence_tier=a["evidence_tier"])
        reasons = [m for m, bad in (("unmapped", c is None), ("no_conservation_score", val is None),
                                    (f"gap>{gap_thr}", c is not None and c["gap"] is not None and c["gap"] > gap_thr),
                                    ("no_RSA", rec["rsa"] is None)) if bad]
        (excluded if reasons else tab).append(rec if not reasons else dict(rec, reasons=";".join(reasons)))
    return tab, excluded


def classify(v, mode):
    if mode == "three":
        return "buried" if v < BURIED else ("partial" if v <= EXPOSED else "exposed")
    return "buried" if v < mode else "exposed"


def analyse(tab, label, rsa_mode="three", hc="quartile", full=True, func_key="functional", dyn_key="dynamics", drop_functional=False):
    if drop_functional:
        tab = [t for t in tab if not t["functional"]]
    cons = np.array([t["cons"] for t in tab]); rsa = np.array([t["rsa"] for t in tab])
    cls = [classify(v, rsa_mode) for v in rsa]
    if hc == "quartile":
        thr = np.percentile(cons, 75); hcflag = cons >= thr
    elif hc == "tertile":
        thr = np.percentile(cons, 100 * 2 / 3); hcflag = cons >= thr
    else:  # invariant: rate == 0  (score == 0 under -rate)
        thr = 0.0; hcflag = np.array([t["rate"] == 0.0 for t in tab])
    for t, c, h in zip(tab, cls, hcflag):
        t["rsa_class"] = c; t["highly_conserved"] = bool(h); t["conserved_exposed"] = bool(h) and c == "exposed"
    res = OrderedDict(label=label, n_included=len(tab), hc_threshold=float(thr), n_highly_conserved=int(hcflag.sum()),
                      n_conserved_exposed=sum(t["conserved_exposed"] for t in tab),
                      ties_fraction=1 - len(set(cons.tolist())) / len(cons))
    # H1
    res["H1_spearman"] = OrderedDict()
    for dom in (["all", "CORE", "NMP", "LID"] if full else ["all"]):
        sub = [t for t in tab if dom == "all" or t["domain"] == dom]
        res["H1_spearman"][dom] = spearman_ci([t["cons"] for t in sub], [t["rsa"] for t in sub], f"{label}|rho|{dom}")
    res["H1_mwu"] = OrderedDict()
    for dom in (["all", "CORE", "NMP", "LID"] if full else ["all"]):
        sub = [t for t in tab if dom == "all" or t["domain"] == dom]
        res["H1_mwu"][dom] = mwu([t["cons"] for t in sub if t["rsa_class"] == "buried"],
                                 [t["cons"] for t in sub if t["rsa_class"] == "exposed"], f"{label}|mwu|{dom}")
    res["classes"] = {c: dict(n=sum(t["rsa_class"] == c for t in tab),
                              median=float(np.median([t["cons"] for t in tab if t["rsa_class"] == c])) if any(t["rsa_class"] == c for t in tab) else None)
                      for c in ("buried", "partial", "exposed")}
    # H2
    fams = OrderedDict([("functional", func_key), ("dynamics", dyn_key)])
    if full:
        fams.update(nucleotide_binding="nucleotide_binding", catalytic="catalytic", characterised_mutation="characterised_mutation")
    res["H2_compare"] = OrderedDict(); res["H2_enrich"] = OrderedDict()
    ce = {t["resnum"] for t in tab if t["conserved_exposed"]}
    backgrounds = OrderedDict([("all_remaining", {t["resnum"] for t in tab})])
    if full:
        backgrounds["exposed_not_conserved"] = {t["resnum"] for t in tab if t["rsa_class"] == "exposed"}
        backgrounds["buried"] = ce | {t["resnum"] for t in tab if t["rsa_class"] == "buried"}
    for fname, key in fams.items():
        lab = [t[key] for t in tab]; v = [t["cons"] for t in tab]
        m = mwu([x for x, l in zip(v, lab) if l], [x for x, l in zip(v, lab) if not l], f"{label}|h2c|{fname}")
        if m.get("testable"):
            m["perm_p"] = perm_delta(v, lab, f"{label}|h2perm|{fname}")
        res["H2_compare"][fname] = m
        fam = {t["resnum"] for t in tab if t[key]}
        for bname, uni in backgrounds.items():
            res["H2_enrich"][f"{fname}|{bname}"] = enrichment(ce, fam, uni, f"{label}|h2e|{fname}|{bname}")
    if full:
        cea = [t["cons"] for t in tab if t["conserved_exposed"] and t[func_key]]
        ceu = [t["cons"] for t in tab if t["conserved_exposed"] and not t[func_key]]
        res["H2_ce_annot_vs_unannot"] = mwu(cea, ceu, f"{label}|h2ce")
        # H3 descriptive
        def spread(c):
            x = [t["cons"] for t in tab if t["rsa_class"] == c]
            return dict(n=len(x), sd=float(np.std(x, ddof=1)) if len(x) > 1 else None,
                        iqr=float(np.percentile(x, 75) - np.percentile(x, 25)) if x else None)
        res["H3"] = OrderedDict(
            spread_buried=spread("buried"), spread_exposed=spread("exposed"),
            ce_at_annotated=dict(functional=sum(t["conserved_exposed"] and t["functional"] for t in tab),
                                 dynamics=sum(t["conserved_exposed"] and t["dynamics"] for t in tab),
                                 either=sum(t["conserved_exposed"] and (t["functional"] or t["dynamics"]) for t in tab),
                                 none=sum(t["conserved_exposed"] and not (t["functional"] or t["dynamics"]) for t in tab)),
            rho_within_functional=spearman_ci([t["cons"] for t in tab if t["functional"]], [t["rsa"] for t in tab if t["functional"]], f"{label}|h3f"),
            rho_within_unannotated=spearman_ci([t["cons"] for t in tab if not (t["functional"] or t["dynamics"])],
                                               [t["rsa"] for t in tab if not (t["functional"] or t["dynamics"])], f"{label}|h3u"))
        # robustness
        rhos = []
        for i in range(len(tab)):
            sub = tab[:i] + tab[i + 1:]
            rhos.append(spearmanr([t["cons"] for t in sub], [t["rsa"] for t in sub]).statistic)
        res["robustness"] = dict(loo_rho_min=float(min(rhos)), loo_rho_max=float(max(rhos)))
        res["conserved_exposed_members"] = [dict(resnum=t["resnum"], aa=t["aa"], domain=t["domain"], conservation=t["cons"],
                                                 rsa_open=t["rsa_open"], rsa_closed=t["rsa_closed"],
                                                 delta_rsa=(t["rsa_open"] - t["rsa_closed"]) if t["rsa_closed"] is not None else None,
                                                 functional=t["functional"], dynamics=t["dynamics"], evidence_tier=t["evidence_tier"])
                                            for t in tab if t["conserved_exposed"]]
        res["by_domain_hc"] = {d: dict(n=sum(t["domain"] == d for t in tab), highly_conserved=sum(t["domain"] == d and t["highly_conserved"] for t in tab))
                               for d in ("CORE", "NMP", "LID")}
        res["_table"] = tab
    return res


def bh(res):
    fam1 = [("H1_spearman", d) for d in res["H1_spearman"]] + [("H1_mwu", d) for d in res["H1_mwu"] if res["H1_mwu"][d].get("testable")]
    q1 = multipletests([res[a][b]["p"] for a, b in fam1], method="fdr_bh")[1]
    for (a, b), q in zip(fam1, q1):
        res[a][b]["q"] = float(q)
    fam2 = [("H2_compare", k, "perm_p") for k, v in res["H2_compare"].items() if v.get("testable")] + \
           [("H2_enrich", k, "p") for k, v in res["H2_enrich"].items() if v.get("testable")]
    q2 = multipletests([res[a][b][c] for a, b, c in fam2], method="fdr_bh")[1]
    for (a, b, c), q in zip(fam2, q2):
        res[a][b]["q"] = float(q)
    res["fdr"] = dict(H1_family_size=len(fam1), H2_family_size=len(fam2), alpha_q=ALPHA_Q)


# ------------------------------------------------------------- reporting
def f3(x, n=3):
    return "—" if x is None or (isinstance(x, float) and x != x) else (f"{x:.{n}f}" if isinstance(x, float) else str(x))


def pfmt(p):
    return "—" if p is None else ("<0.0001" if p < 1e-4 else f"{p:.4f}")


def md_table(h, r):
    return "\n".join(["| " + " | ".join(h) + " |", "|" + "|".join("---" for _ in h) + "|"] + ["| " + " | ".join(str(x) for x in row) + " |" for row in r])


def write_tsv(name, recs, cols):
    with open(TAB / name, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", extrasaction="ignore"); w.writeheader(); w.writerows(recs)
    return f"`results/tables/{name}`"


def main():
    OUT.mkdir(exist_ok=True); TAB.mkdir(exist_ok=True); JOUT.mkdir(parents=True, exist_ok=True)
    ann, rsa, cons = load()
    tab, excl = build(ann, rsa, cons)
    P = analyse(tab, "primary"); bh(P)
    best = next(l for l in open(V2 / "iqtree/primary.iqtree") if "Best-fit model according to BIC" in l).split()[-1]

    # ---------------- sensitivity analyses (Goal 7)
    S = OrderedDict()
    def sens(key, desc, **kw):
        b = {k: kw.pop(k) for k in ("variant", "score", "rsa_key", "gap_thr") if k in kw}
        t, _ = build(ann, rsa, cons, **b); S[key] = (desc, analyse(t, key, full=False, **kw))
    sens("metric_shannon", "Conservation metric: Shannon baseline (−entropy), primary alignment", score="entropy")
    sens("model_LG", "IQ-TREE model LG+I+G4 (primary tree)", variant="model_LG")
    sens("model_BLOSUM62F", "IQ-TREE model BLOSUM62+F+I+G4 (primary tree)", variant="model_BLOSUM62F")
    sens("aln_fftnsi", "Alignment: MAFFT FFT-NS-i (primary set)", variant="aln_fftnsi")
    sens("aln_muscle", "Alignment: MUSCLE 5.3 (primary set)", variant="aln_muscle")
    sens("red_nr70", "Redundancy: CD-HIT-70% + P69441", variant="red_nr70")
    sens("red_pool", "Redundancy: full curated pool (pre-CD-HIT)", variant="red_pool")
    sens("data_v1", "Dataset: v1 (truncated 500-entry retrieval) CD-HIT-90% set, L-INS-i", variant="data_v1")
    sens("rsa_closed", "RSA state: 1AKE closed (isolated chain A)", rsa_key="1AKE_A")
    sens("rsa_au", "RSA assembly: 4AKE full asymmetric unit (chain A reported)", rsa_key="4AKE_AU")
    sens("maxasa_freesasa", "MaxASA scale: FreeSASA relative (own reference) instead of Tien 2013", rsa_key="4AKE_A_freesasa_scale")
    sens("rsa_binary_020", "RSA classes: binary cut-off 0.20", rsa_mode=0.20)
    sens("rsa_binary_025", "RSA classes: binary cut-off 0.25", rsa_mode=0.25)
    sens("hc_invariant", "Highly conserved: invariant sites only (rate = 0)", hc="invariant")
    sens("hc_tertile", "Highly conserved: top tertile", hc="tertile")
    sens("gap_030", "Gap rule: exclude gap fraction > 0.3", gap_thr=0.3)
    sens("gap_020", "Gap rule: exclude gap fraction > 0.2", gap_thr=0.2)
    sens("h1_no_functional", "H1 without the 27 functionally annotated residues (active-site exclusion)", drop_functional=True)
    sens("annot_tier", "Functional set restricted to UniProt-annotation evidence tier", func_key="functional_annot_tier")
    sens("dyn_evidence", "Dynamics set restricted to evidence tier ≠ none", dyn_key="dynamics_evidence")

    # ---------------- tables
    t_res = write_tsv("goal6_residue_table.tsv", [dict(t, cons=f3(t["cons"], 5)) for t in P["_table"]],
                      ["resnum", "aa", "domain", "cons", "rate", "gap", "rsa", "rsa_class", "highly_conserved", "conserved_exposed",
                       "functional", "dynamics", "nucleotide_binding", "catalytic", "characterised_mutation", "evidence_tier", "rsa_closed"])
    t_exc = write_tsv("goal6_excluded_residues.tsv", excl, ["resnum", "aa", "domain", "reasons", "gap", "cons"])
    h1rows = [dict(test="Spearman rho", domain=d, n=v["n"], estimate=f3(v["rho"]), ci=f"[{f3(v['ci_low'])}, {f3(v['ci_high'])}]",
                   p=pfmt(v["p"]), q=pfmt(v.get("q"))) for d, v in P["H1_spearman"].items()] + \
             [dict(test="Mann-Whitney U buried vs exposed (Cliff's delta)", domain=d, n=f"{v['n1']}/{v['n2']}",
                   estimate=f3(v.get("delta")), ci=f"[{f3(v.get('ci_low'))}, {f3(v.get('ci_high'))}]" if v.get("testable") else "—",
                   p=pfmt(v.get("p")), q=pfmt(v.get("q"))) for d, v in P["H1_mwu"].items()]
    t_h1 = write_tsv("goal6_h1.tsv", h1rows, ["test", "domain", "n", "estimate", "ci", "p", "q"])
    h2c = [dict(family=k, n_annotated=v["n1"], n_remaining=v["n2"], median_annotated=f3(v["median1"], 4), median_remaining=f3(v["median2"], 4),
                cliffs_delta=f3(v.get("delta")), ci=f"[{f3(v.get('ci_low'))}, {f3(v.get('ci_high'))}]" if v.get("testable") else "—",
                mwu_p=pfmt(v.get("p")), perm_p=pfmt(v.get("perm_p")), q=pfmt(v.get("q")), testable=v["testable"]) for k, v in P["H2_compare"].items()]
    t_h2c = write_tsv("goal6_h2_comparison.tsv", h2c, list(h2c[0]))
    h2e = [dict(family=k.split("|")[0], background=k.split("|")[1], ce_annotated=f"{v['ce_annotated']}/{v['n_ce']}",
                bg_annotated=f"{v['bg_annotated']}/{v['n_bg']}", odds_ratio=f3(v.get("odds_ratio"), 2),
                or_ci=f"[{f3(v.get('or_ci_low'), 2)}, {f3(v.get('or_ci_high'), 2)}]" if v.get("testable") else "—",
                enrichment_factor=f3(v.get("enrichment_factor"), 2), perm_p=pfmt(v.get("p")), q=pfmt(v.get("q")), testable=v["testable"])
           for k, v in P["H2_enrich"].items()]
    t_h2e = write_tsv("goal6_h2_enrichment.tsv", h2e, list(h2e[0]))
    ce = [dict(m, conservation=f3(m["conservation"], 4), rsa_open=f3(m["rsa_open"]), rsa_closed=f3(m["rsa_closed"]), delta_rsa=f3(m["delta_rsa"]))
          for m in P["conserved_exposed_members"]]
    t_ce = write_tsv("goal6_conserved_exposed.tsv", ce, ["resnum", "aa", "domain", "conservation", "rsa_open", "rsa_closed", "delta_rsa", "functional", "dynamics", "evidence_tier"])
    srows = []
    for key, (desc, R) in S.items():
        s, m = R["H1_spearman"]["all"], R["H1_mwu"]["all"]; hf, hd = R["H2_compare"]["functional"], R["H2_compare"]["dynamics"]
        ef, ed = R["H2_enrich"]["functional|all_remaining"], R["H2_enrich"]["dynamics|all_remaining"]
        srows.append(dict(analysis=key, description=desc, n=R["n_included"], rho=f3(s["rho"]), rho_ci=f"[{f3(s['ci_low'])}, {f3(s['ci_high'])}]", rho_p=pfmt(s["p"]),
                          mwu_delta=f3(m.get("delta")), mwu_ci=f"[{f3(m.get('ci_low'))}, {f3(m.get('ci_high'))}]" if m.get("testable") else "—", mwu_p=pfmt(m.get("p")),
                          n_ce=R["n_conserved_exposed"], h2_func_delta=f3(hf.get("delta")), h2_func_perm_p=pfmt(hf.get("perm_p")),
                          h2_dyn_delta=f3(hd.get("delta")), h2_dyn_perm_p=pfmt(hd.get("perm_p")),
                          enrich_func_OR=f3(ef.get("odds_ratio"), 2), enrich_func_p=pfmt(ef.get("p")), enrich_dyn_OR=f3(ed.get("odds_ratio"), 2), enrich_dyn_p=pfmt(ed.get("p"))))
    t_s = write_tsv("goal8_sensitivity_summary.tsv", srows, list(srows[0]))

    # ---------------- JSON (full precision)
    def clean(o):
        if isinstance(o, dict):
            return {k: clean(v) for k, v in o.items() if not k.startswith("_")}
        if isinstance(o, list):
            return [clean(v) for v in o]
        if isinstance(o, (np.floating, np.integer)):
            return o.item()
        if isinstance(o, np.bool_):
            return bool(o)
        return o
    json.dump(clean(dict(primary=P, sensitivity={k: dict(description=d, **r) for k, (d, r) in S.items()},
                         settings=dict(seed=SEED, n_boot=NBOOT, n_perm=NPERM, alpha_q=ALPHA_Q, gap=GAP_PRIMARY,
                                       buried=BURIED, exposed=EXPOSED, best_model=best))),
              open(JOUT / "goal6_results.json", "w"), indent=2)

    # ---------------- Markdown: 07
    s_all, m_all = P["H1_spearman"]["all"], P["H1_mwu"]["all"]
    rej = lambda d: "yes" if d.get("q") is not None and d["q"] < ALPHA_Q else "no"
    excl_counts = Counter(r for e in excl for r in e["reasons"].split(";"))
    md = [f"# 07 — Pre-registered hypothesis tests (Goal 6; v2 data)\n",
          "> Generated by `scripts/goal6_analysis.py` — **do not edit by hand**. Pre-registration: `docs/execution_steps.md` Goal 6 (D7), "
          "`reports/reviews/gap-occupancy-rule.md`, `reports/reviews/analysis-decisions-2026-11-29.md` (including implementation choices fixed before the first run). "
          "Associations only; no causal claim. Status: **FINAL for v2, pending D9 independent review (Gate F).**\n",
          "## Analysis set", "",
          f"- v2 primary data: complete UniProt retrieval (695 entries) → CD-HIT-90% + P69441, MAFFT L-INS-i; conservation = −(IQ-TREE empirical-Bayes site rate) under the ModelFinder BIC model **{best}**; RSA from isolated 4AKE chain A (Tien 2013 MaxASA).",
          f"- Included residues: **{P['n_included']} / 214**; excluded: " + (", ".join(f"{k} {v}" for k, v in excl_counts.items()) or "none") + f" ({t_exc}).",
          f"- RSA classes: buried {P['classes']['buried']['n']}, partial {P['classes']['partial']['n']}, exposed {P['classes']['exposed']['n']}. "
          f"Highly conserved (top quartile, score ≥ {f3(P['hc_threshold'], 4)}): {P['n_highly_conserved']}; conserved-exposed: **{P['n_conserved_exposed']}**.",
          f"- Ties: {100*P['ties_fraction']:.1f}% of included residues share a score with another residue. BH-FDR families: H1 = {P['fdr']['H1_family_size']} tests, H2 = {P['fdr']['H2_family_size']} tests; q < {ALPHA_Q} is the conventional threshold (implementation choice 8).",
          f"- Residue-level table: {t_res}.", "",
          "## H1 — buried vs exposed conservation", "",
          "**H0₁:** no conservation–RSA relationship and buried = exposed. Two-sided tests; 95% bootstrap CIs.", "",
          md_table(["Test", "Domain", "n", "Estimate", "95% CI", "p", "BH q"], [[r["test"], r["domain"], r["n"], r["estimate"], r["ci"], r["p"], r["q"]] for r in h1rows]), "",
          f"Three-class medians (conservation score): buried {f3(P['classes']['buried']['median'], 4)}, partial {f3(P['classes']['partial']['median'], 4)}, exposed {f3(P['classes']['exposed']['median'], 4)}. "
          f"A negative ρ means more conserved residues are less exposed; a positive δ means buried residues are more conserved. Leave-one-out range of overall ρ: [{f3(P['robustness']['loo_rho_min'])}, {f3(P['robustness']['loo_rho_max'])}].", "",
          f"**Outcome (overall):** ρ = {f3(s_all['rho'])} [{f3(s_all['ci_low'])}, {f3(s_all['ci_high'])}], q = {pfmt(s_all.get('q'))}; Cliff's δ = {f3(m_all.get('delta'))} [{f3(m_all.get('ci_low'))}, {f3(m_all.get('ci_high'))}], q = {pfmt(m_all.get('q'))}. "
          f"H0₁ rejected at q < {ALPHA_Q}: Spearman {rej(s_all)}, Mann–Whitney {rej(m_all)}. Table: {t_h1}.", "",
          "## H2 — conserved exposed residues and annotated functional/dynamic positions", "",
          "**H0₂:** functional residues are not more conserved, and conserved-exposed membership is independent of annotation. `interaction_surface` (no positive calls) and `hinge` (unverified hints only) are **not testable**.", "",
          "### (a) Conservation of annotated vs remaining residues", "",
          md_table(["Family", "n annot / rest", "Median annot", "Median rest", "Cliff's δ [95% CI]", "MWU p", "Perm p", "BH q"],
                   [[r["family"], f"{r['n_annotated']}/{r['n_remaining']}", r["median_annotated"], r["median_remaining"], f"{r['cliffs_delta']} {r['ci']}", r["mwu_p"], r["perm_p"], r["q"]] for r in h2c]),
          "", f"Table: {t_h2c}. Conserved-exposed annotated vs unannotated (functional): n = {P['H2_ce_annot_vs_unannot']['n1']}/{P['H2_ce_annot_vs_unannot']['n2']}"
          + (f", δ = {f3(P['H2_ce_annot_vs_unannot']['delta'])}, p = {pfmt(P['H2_ce_annot_vs_unannot']['p'])} (descriptive; outside the FDR family)." if P['H2_ce_annot_vs_unannot'].get('testable') else " (n < 3 in a group; descriptive only)."), "",
          "### (b) Enrichment of annotated residues in the conserved-exposed set", "",
          md_table(["Family", "Background", "CE annotated", "Background annotated", "OR [95% CI]", "Enrichment factor", "Perm p", "BH q"],
                   [[r["family"], r["background"], r["ce_annotated"], r["bg_annotated"], f"{r['odds_ratio']} {r['or_ci']}", r["enrichment_factor"], r["perm_p"], r["q"]] for r in h2e]),
          "", f"Table: {t_h2e}.", "",
          "### Conserved-exposed residues (reviewed individually; context, not proof of function)", "",
          md_table(["Residue", "Domain", "Conservation", "RSA open", "RSA closed", "ΔRSA", "Functional", "Dynamics", "Tier"],
                   [[f"{m['aa']}{m['resnum']}", m["domain"], m["conservation"], m["rsa_open"], m["rsa_closed"], m["delta_rsa"], m["functional"], m["dynamics"], m["evidence_tier"]] for m in ce]),
          "", f"Table: {t_ce}. Highly conserved residues by domain: " + ", ".join(f"{d} {v['highly_conserved']}/{v['n']}" for d, v in P["by_domain_hc"].items()) + ".", "",
          "## H3 — does accessibility alone account for conservation? (descriptive; no model fitting)", "",
          md_table(["Quantity", "Value"], [
              ["Conservation spread within buried (SD / IQR, n)", f"{f3(P['H3']['spread_buried']['sd'], 4)} / {f3(P['H3']['spread_buried']['iqr'], 4)} ({P['H3']['spread_buried']['n']})"],
              ["Conservation spread within exposed (SD / IQR, n)", f"{f3(P['H3']['spread_exposed']['sd'], 4)} / {f3(P['H3']['spread_exposed']['iqr'], 4)} ({P['H3']['spread_exposed']['n']})"],
              ["Conserved-exposed residues at functional / dynamics / either / neither", " / ".join(str(P["H3"]["ce_at_annotated"][k]) for k in ("functional", "dynamics", "either", "none"))],
              ["ρ(conservation, RSA) within functional residues", f"{f3(P['H3']['rho_within_functional']['rho'])} [{f3(P['H3']['rho_within_functional']['ci_low'])}, {f3(P['H3']['rho_within_functional']['ci_high'])}] (n {P['H3']['rho_within_functional']['n']})"],
              ["ρ(conservation, RSA) within unannotated residues", f"{f3(P['H3']['rho_within_unannotated']['rho'])} [{f3(P['H3']['rho_within_unannotated']['ci_low'])}, {f3(P['H3']['rho_within_unannotated']['ci_high'])}] (n {P['H3']['rho_within_unannotated']['n']})"]]),
          "", "H3 is interpretive by design (pre-registration): these quantities describe whether conserved residues that accessibility does not explain coincide with annotated sites. They are not tests of H0₃.", "",
          "## Limitations to state with these results", "",
          "- Residues are not independent (sequence and structural neighbours), so nominal p-values are anti-conservative; effect sizes and CIs are primary.",
          "- One reference structure per state; RSA from isolated chain A; MaxASA-scale and assembly sensitivity are in 08.",
          "- Annotation sets are rule-based: the 'dynamics' set is NMP/LID domain membership; there are no interface annotations; some functional motifs were historically defined by conservation (partly circular for H2a).",
          "- The CD-HIT representative choice depends on input order (fixed, sorted); CD-HIT representatives are not phylogenetically independent; the conservation score is model-dependent (see 08).",
          ""]
    (OUT / "07_hypothesis_tests.md").write_text("\n".join(md))

    # ---------------- Markdown: 08
    md8 = ["# 08 — Sensitivity analyses (Goal 7; v2 data)\n",
           "> Generated by `scripts/goal6_analysis.py` — **do not edit by hand**. Each row repeats the core tests with one pre-registered element changed. "
           "p-values are **unadjusted** (robustness checks, not new hypotheses). Compare against the primary row.\n",
           md_table(["Analysis", "n", "ρ [95% CI]", "ρ p", "δ buried–exposed [CI]", "MWU p", "n CE", "H2a func δ (perm p)", "H2a dyn δ (perm p)", "Enrich func OR (p)", "Enrich dyn OR (p)"],
                    [["**primary**", P["n_included"], f"{f3(s_all['rho'])} [{f3(s_all['ci_low'])}, {f3(s_all['ci_high'])}]", pfmt(s_all["p"]),
                      f"{f3(m_all.get('delta'))} [{f3(m_all.get('ci_low'))}, {f3(m_all.get('ci_high'))}]", pfmt(m_all.get("p")), P["n_conserved_exposed"],
                      f"{f3(P['H2_compare']['functional'].get('delta'))} ({pfmt(P['H2_compare']['functional'].get('perm_p'))})",
                      f"{f3(P['H2_compare']['dynamics'].get('delta'))} ({pfmt(P['H2_compare']['dynamics'].get('perm_p'))})",
                      f"{f3(P['H2_enrich']['functional|all_remaining'].get('odds_ratio'), 2)} ({pfmt(P['H2_enrich']['functional|all_remaining'].get('p'))})",
                      f"{f3(P['H2_enrich']['dynamics|all_remaining'].get('odds_ratio'), 2)} ({pfmt(P['H2_enrich']['dynamics|all_remaining'].get('p'))})"]] +
                    [[f"{r['analysis']}: {r['description']}", r["n"], f"{r['rho']} {r['rho_ci']}", r["rho_p"], f"{r['mwu_delta']} {r['mwu_ci']}", r["mwu_p"], r["n_ce"],
                      f"{r['h2_func_delta']} ({r['h2_func_perm_p']})", f"{r['h2_dyn_delta']} ({r['h2_dyn_perm_p']})",
                      f"{r['enrich_func_OR']} ({r['enrich_func_p']})", f"{r['enrich_dyn_OR']} ({r['enrich_dyn_p']})"] for r in srows]),
           "", f"Enrichment columns use the 'all remaining residues' background. Full values: {t_s}; complete results (all backgrounds, CIs) in `data/processed/v2/goal6/goal6_results.json`.", "",
           "Notes: for `rsa_binary_*` the δ compares RSA < c vs ≥ c. For `hc_invariant` the conserved-exposed set is the invariant residues that are exposed. "
           "`h1_no_functional` changes H1 only; its H2 columns are computed without the functional residues and are not meaningful for H2.", ""]
    (OUT / "08_sensitivity_analyses.md").write_text("\n".join(md8))
    print(f"primary: n={P['n_included']} rho={s_all['rho']:.3f} delta={m_all.get('delta')} CE={P['n_conserved_exposed']}; {len(S)} sensitivity analyses")


if __name__ == "__main__":
    main()
