#!/usr/bin/env python3
"""Post-hoc analyses for the Adk conservation vs RSA study.

NOT PRE-REGISTERED.  Authorised by the project owner on 2026-12-02 (decision
record reports/reviews/posthoc-tests-decision-2026-12-02.md).  Every result
produced here is reported ALONGSIDE, and never in place of, the pre-registered
results in results/07 and results/08.

Four analyses, all confined to conservation, RSA and existing annotation; no
new structural metric, no docking, no predictive model, no molecular dynamics.

  A  Free-rate heterogeneity (Q.YEAST+R4, +R6) as the conservation metric.
     Motivation: ModelFinder's `-m TEST` candidate set contained 59 models and
     no free-rate model, so +R was never evaluated.  With only four gamma
     categories the 209 analysed residues take 64 distinct scores and 43 tie
     exactly at the top-quartile cut-off.
  B  Moving-block bootstrap over residue order, for the non-independence the
     pre-registered analysis acknowledges but does not quantify.  Blocks are
     defined on SEQUENCE position only.  A spatial block bootstrap would need
     inter-residue distances, which the project scope rules exclude.
  C  McNemar exact test on conserved-exposed membership, open (4AKE) versus
     closed (1AKE), the paired comparison of dependent proportions that the
     thesis currently replaces with two separate descriptions.
  D  Alternative MaxASA normalisation scales (Miller 1987, Sander & Rost 1994,
     Ahmad 2003) against the pre-registered Tien 2013 theoretical scale.

Estimator definitions (Spearman CI, Cliff's delta, permutation enrichment,
seeding) are IMPORTED from scripts/goal6_analysis.py so that they are identical
to the pre-registered ones by construction rather than by inspection.
"""
from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

AA3TO1 = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q",
    "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K",
    "MET": "M", "PHE": "F", "PRO": "P", "SER": "S", "THR": "T", "TRP": "W",
    "TYR": "Y", "VAL": "V",
}
BURIED, EXPOSED = 0.10, 0.25


def parse_rate(path: Path) -> dict[int, float]:
    """IQ-TREE .rate -> {1-based alignment site: posterior mean rate}.

    Column 1 (`Rate`) is taken, matching scripts/goal4_iqtree_conservation.py.
    """
    rates: dict[int, float] = {}
    for line in Path(path).read_text().splitlines():
        line = line.strip()
        if not line or line.startswith("#") or line.startswith("Site"):
            continue
        parts = line.split("\t")
        rates[int(parts[0])] = float(parts[1])
    if not rates:
        raise SystemExit(f"ERROR: no site rates parsed from {path}; refusing")
    return rates


def iqtree_scalar(path: Path, label: str) -> float | None:
    """Pull a named scalar out of an IQ-TREE .iqtree report."""
    if not Path(path).exists():
        return None
    for line in Path(path).read_text().splitlines():
        if label in line and ":" in line:
            tail = line.split(":")[-1].strip().split()
            if not tail:
                continue
            try:
                return float(tail[0])
            except ValueError:
                continue
    return None


def iqtree_bic(path: Path) -> tuple[float | None, float | None, int | None]:
    """(BIC, logL, k) for a run.  BIC is recomputed when IQ-TREE omits it.

    With a fixed tree (`-te`) IQ-TREE reports no AIC/BIC line, so BIC is
    computed as -2*logL + k*ln(n_sites), the convention IQ-TREE itself uses.
    That convention was verified against the ModelFinder run: logL -81129.221
    with k = 709 over n = 308 sites gives 166321.08, matching the 166321.082
    reported in modelfinder_bic_ranking.tsv.
    """
    if not Path(path).exists():
        return None, None, None
    logl = iqtree_scalar(path, "Log-likelihood of the tree")
    k = iqtree_scalar(path, "Number of free parameters")
    nsites = None
    for line in Path(path).read_text().splitlines():
        if "amino-acid sites" in line:
            for tok in line.replace("sequences", " ").split():
                if tok.isdigit():
                    nsites = int(tok)
    if logl is None or k is None or not nsites:
        return iqtree_scalar(path, "BIC score"), logl, int(k) if k else None
    return -2.0 * logl + k * math.log(nsites), logl, int(k)


def tie_profile(values: np.ndarray) -> dict:
    vals, counts = np.unique(values, return_counts=True)
    return dict(
        n=int(len(values)),
        n_distinct=int(len(vals)),
        tie_fraction=float(counts[counts > 1].sum() / len(values)),
        largest_tie_group=int(counts.max()),
    )


def hc_set(cons: np.ndarray) -> tuple[np.ndarray, float, int]:
    """Pre-registered 'highly conserved': score >= 75th percentile, ties included."""
    thr = float(np.percentile(cons, 75))
    flag = cons >= thr
    return flag, thr, int((cons == thr).sum())


# ----------------------------------------------------------------- A
def analysis_a(G, repo: Path, work: Path, base: pd.DataFrame) -> tuple[list[dict], pd.DataFrame]:
    mapping = pd.read_csv(repo / "data/processed/v2/conservation/primary_mapping.tsv", sep="\t")
    col_of = dict(zip(mapping.reference_resnum, mapping.alignment_column))

    variants = {
        "primary_IG4_pre": repo / "data/processed/v2/iqtree/primary.rate",
        "fixedtree_IG4": work / "iqtree/posthoc_IG4.rate",
        "fixedtree_R4": work / "iqtree/posthoc_R4.rate",
        "fixedtree_R6": work / "iqtree/posthoc_R6.rate",
    }
    rows, scores = [], base[["resnum"]].copy()
    for name, rate_path in variants.items():
        if not Path(rate_path).exists():
            print(f"  SKIP {name}: {rate_path} missing")
            continue
        rates = parse_rate(rate_path)
        cons = np.array([-rates[col_of[r]] for r in base.resnum], float)
        scores[name] = cons

        tp = tie_profile(cons)
        flag, thr, n_at_thr = hc_set(cons)
        ce = flag & (base.rsa.values > EXPOSED)
        ce_res = set(base.resnum.values[ce])
        fam = set(base.resnum.values[base.functional.values])
        universe = set(base.resnum.values)
        enr = G.enrichment(ce_res, fam, universe, f"posthocA_{name}_func")
        sp = G.spearman_ci(cons, base.rsa.values, f"posthocA_{name}_rho")
        a = cons[base.rsa.values < BURIED]
        b = cons[base.rsa.values > EXPOSED]
        bic, logl, k = iqtree_bic(Path(str(rate_path).replace(".rate", ".iqtree")))
        rows.append(dict(
            variant=name,
            model=("Q.YEAST+I+G4" if "IG4" in name else "Q.YEAST+R4" if "R4" in name else "Q.YEAST+R6"),
            tree=("ModelFinder search" if name == "primary_IG4_pre" else "fixed primary tree"),
            bic=bic, logL=logl, n_free_params=k,
            **tp,
            hc_threshold=thr, n_at_threshold=n_at_thr, n_highly_conserved=int(flag.sum()),
            n_conserved_exposed=int(ce.sum()),
            rho=sp["rho"], rho_ci=f"[{sp['ci_low']:.3f}, {sp['ci_high']:.3f}]",
            delta_buried_exposed=G.cliffs_delta(a, b),
            func_or=enr.get("odds_ratio"), func_ef=enr.get("enrichment_factor"), func_p=enr.get("p"),
            func_or_ci=(f"[{enr['or_ci_low']:.2f}, {enr['or_ci_high']:.2f}]"
                        if enr.get("or_ci_low") is not None else "—"),
            func_haldane=bool(enr.get("haldane_corrected")),
            ce_annotated=f"{enr.get('ce_annotated')}/{enr.get('n_ce')}",
            bg_annotated=f"{enr.get('bg_annotated')}/{enr.get('n_bg')}",
            ce_proportion=G.f3(enr.get("ce_proportion"), 4),
            bg_proportion=G.f3(enr.get("bg_proportion"), 4),
        ))
    ref = scores["primary_IG4_pre"].values
    for r in rows:
        r["spearman_vs_primary"] = float(spearmanr(scores[r["variant"]].values, ref).statistic)
    return rows, scores


# ----------------------------------------------------------------- B
def moving_block_rho(x, y, order, L, nboot, rng):
    """Moving-block bootstrap of Spearman rho over a 1-D ordering."""
    n = len(order)
    starts_max = n - L
    nblocks = int(math.ceil(n / L))
    out = np.empty(nboot)
    for i in range(nboot):
        s = rng.integers(0, starts_max + 1, nblocks)
        idx = np.concatenate([order[k:k + L] for k in s])[:n]
        out[i] = spearmanr(x[idx], y[idx]).statistic
    return out[np.isfinite(out)]


def acf_first_cross(v: np.ndarray, maxlag: int = 40) -> int:
    v = v - v.mean()
    denom = (v * v).sum()
    bound = 2.0 / math.sqrt(len(v))
    for lag in range(1, maxlag + 1):
        r = float((v[:-lag] * v[lag:]).sum() / denom)
        if abs(r) < bound:
            return lag
    return maxlag


def analysis_b(G, base: pd.DataFrame) -> tuple[list[dict], dict]:
    cons = base.cons.values.astype(float)
    rsa = base.rsa.values.astype(float)
    order = np.arange(len(base))
    lag_c, lag_r = acf_first_cross(cons), acf_first_cross(rsa)
    chosen = max(lag_c, lag_r)

    iid = G.spearman_ci(cons, rsa, "posthocB_iid")
    rows = [dict(block_length="iid (pre-registered)", rho=iid["rho"],
                 ci_low=iid["ci_low"], ci_high=iid["ci_high"],
                 ci_width=iid["ci_high"] - iid["ci_low"], includes_zero=False)]
    rng = G.rng_for("posthocB_block")
    for L in sorted({1, 2, 3, 5, chosen, 10, 15, 20, 30}):
        if L < 1 or L >= len(base):
            continue
        bs = moving_block_rho(cons, rsa, order, L, G.NBOOT, rng)
        lo, hi = float(np.percentile(bs, 2.5)), float(np.percentile(bs, 97.5))
        rows.append(dict(block_length=str(L), rho=iid["rho"], ci_low=lo, ci_high=hi,
                         ci_width=hi - lo, includes_zero=bool(lo <= 0 <= hi)))
    meta = dict(acf_first_cross_conservation=lag_c, acf_first_cross_rsa=lag_r,
                chosen_block_length=chosen, iid_ci_width=rows[0]["ci_width"])
    return rows, meta


# ----------------------------------------------------------------- C
def mcnemar_exact(b: int, c: int) -> float:
    """Two-sided exact (binomial) McNemar p for discordant counts b, c."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    tail = sum(math.comb(n, i) for i in range(0, k + 1)) * (0.5 ** n)
    return float(min(1.0, 2 * tail))


def analysis_c(G, base: pd.DataFrame) -> dict:
    hc = base.highly_conserved.values.astype(bool)
    ce_open = hc & (base.rsa.values > EXPOSED)
    ce_closed = hc & (base.rsa_closed.values > EXPOSED)
    b = int((ce_open & ~ce_closed).sum())
    c = int((~ce_open & ce_closed).sum())
    both = int((ce_open & ce_closed).sum())
    neither = int((~ce_open & ~ce_closed).sum())

    fam = set(base.resnum.values[base.functional.values])
    universe = set(base.resnum.values)
    e_open = G.enrichment(set(base.resnum.values[ce_open]), fam, universe, "posthocC_open")
    e_closed = G.enrichment(set(base.resnum.values[ce_closed]), fam, universe, "posthocC_closed")

    # paired bootstrap over residues for the difference in log odds ratio
    rng = G.rng_for("posthocC_dor")
    n = len(base)
    func = base.functional.values.astype(bool)
    diffs = []
    for _ in range(G.NBOOT):
        idx = rng.integers(0, n, n)
        d = _log_or_diff(ce_open[idx], ce_closed[idx], func[idx])
        if d is not None:
            diffs.append(d)
    diffs = np.asarray(diffs)
    return dict(
        table=dict(both=both, open_only=b, closed_only=c, neither=neither),
        n_ce_open=int(ce_open.sum()), n_ce_closed=int(ce_closed.sum()),
        mcnemar_b=b, mcnemar_c=c, mcnemar_exact_p=mcnemar_exact(b, c),
        or_open=e_open.get("odds_ratio"), or_closed=e_closed.get("odds_ratio"),
        or_open_ci=([e_open["or_ci_low"], e_open["or_ci_high"]] if e_open.get("or_ci_low") is not None else None),
        or_closed_ci=([e_closed["or_ci_low"], e_closed["or_ci_high"]] if e_closed.get("or_ci_low") is not None else None),
        ef_open=e_open.get("enrichment_factor"), ef_closed=e_closed.get("enrichment_factor"),
        annotated_open=f"{e_open.get('ce_annotated')}/{e_open.get('n_ce')}",
        annotated_closed=f"{e_closed.get('ce_annotated')}/{e_closed.get('n_ce')}",
        bg_annotated_open=f"{e_open.get('bg_annotated')}/{e_open.get('n_bg')}",
        bg_annotated_closed=f"{e_closed.get('bg_annotated')}/{e_closed.get('n_bg')}",
        log_or_difference=float(np.log(e_open["odds_ratio"]) - np.log(e_closed["odds_ratio"])),
        log_or_diff_ci=[float(np.percentile(diffs, 2.5)), float(np.percentile(diffs, 97.5))],
        n_bootstrap_usable=int(len(diffs)),
    )


def _log_or_diff(ce_o, ce_c, func):
    def lor(ce):
        a = int((ce & func).sum()); bb = int((ce & ~func).sum())
        cc = int((~ce & func).sum()); dd = int((~ce & ~func).sum())
        if min(a, bb, cc, dd) == 0:
            a, bb, cc, dd = a + 0.5, bb + 0.5, cc + 0.5, dd + 0.5
        if bb == 0 or cc == 0:
            return None
        return math.log((a * dd) / (bb * cc))
    lo, lc = lor(ce_o), lor(ce_c)
    return None if lo is None or lc is None else lo - lc


# ----------------------------------------------------------------- D
def analysis_d(G, repo: Path, base: pd.DataFrame) -> list[dict]:
    from Bio.PDB.DSSP import residue_max_acc

    sasa = pd.read_csv(repo / "data/processed/v2/rsa/rsa_per_state.tsv", sep="\t")
    sasa["resnum"] = sasa.residue_id.str.split(":").str[-1].astype(int)
    open_sasa = sasa[sasa.pdb_id == "4AKE"].set_index("resnum")
    cons = base.cons.values.astype(float)
    fam = set(base.resnum.values[base.functional.values])
    universe = set(base.resnum.values)
    hc = base.highly_conserved.values.astype(bool)

    rows = []
    for scale in ["Wilke", "Miller", "Sander", "Ahmad"]:
        tbl = {AA3TO1[k]: v for k, v in residue_max_acc[scale].items() if k in AA3TO1}
        rsa = np.array([open_sasa.loc[r, "sasa"] / tbl[open_sasa.loc[r, "aa"]]
                        for r in base.resnum], float)
        sp = G.spearman_ci(cons, rsa, f"posthocD_{scale}")
        a, b = cons[rsa < BURIED], cons[rsa > EXPOSED]
        ce = hc & (rsa > EXPOSED)
        enr = G.enrichment(set(base.resnum.values[ce]), fam, universe, f"posthocD_{scale}_func")
        rows.append(dict(
            maxasa_scale=scale,
            source=("Tien et al. 2013 theoretical (pre-registered reference)" if scale == "Wilke"
                    else {"Miller": "Miller et al. 1987", "Sander": "Sander & Rost 1994",
                          "Ahmad": "Ahmad et al. 2003"}[scale]),
            n_buried=int((rsa < BURIED).sum()),
            n_partial=int(((rsa >= BURIED) & (rsa <= EXPOSED)).sum()),
            n_exposed=int((rsa > EXPOSED).sum()),
            rho=sp["rho"], rho_ci=f"[{sp['ci_low']:.3f}, {sp['ci_high']:.3f}]",
            delta_buried_exposed=G.cliffs_delta(a, b),
            n_conserved_exposed=int(ce.sum()),
            func_or=enr.get("odds_ratio"), func_ef=enr.get("enrichment_factor"), func_p=enr.get("p"),
            func_or_ci=(f"[{enr['or_ci_low']:.2f}, {enr['or_ci_high']:.2f}]"
                        if enr.get("or_ci_low") is not None else "—"),
            func_haldane=bool(enr.get("haldane_corrected")),
            ce_annotated=f"{enr.get('ce_annotated')}/{enr.get('n_ce')}",
            bg_annotated=f"{enr.get('bg_annotated')}/{enr.get('n_bg')}",
            ce_proportion=G.f3(enr.get("ce_proportion"), 4),
            bg_proportion=G.f3(enr.get("bg_proportion"), 4),
        ))
    return rows


# ----------------------------------------------------------------- figure
def make_figure(out: dict, work: Path) -> None:
    """Four-panel summary, one panel per analysis.  Recomputes no statistic."""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib as mpl
    import matplotlib.pyplot as plt

    mpl.rcParams.update({
        "font.size": 8, "axes.titlesize": 8, "axes.labelsize": 8,
        "xtick.labelsize": 6, "ytick.labelsize": 6, "legend.fontsize": 6,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.linewidth": 0.8, "figure.dpi": 150, "savefig.dpi": 300,
    })
    FOCAL, COMP = "#1f4e79", "#9aa6b2"

    A = {r["variant"]: r for r in out["A_free_rate"]}
    Brows = out["B_block_bootstrap"]["rows"]
    C = out["C_paired_state"]
    D = out["D_maxasa_scales"]

    fig, axes = plt.subplots(2, 2, figsize=(9.2, 7.4))

    def letter(ax, s):
        ax.text(-0.14, 1.06, s, transform=ax.transAxes, fontsize=10,
                fontweight="bold", va="bottom", ha="left")

    # (a) tie resolution
    ax = axes[0, 0]
    order = [("primary_IG4_pre", "Q.YEAST+I+G4\n(pre-registered)"),
             ("fixedtree_R4", "Q.YEAST+R4"), ("fixedtree_R6", "Q.YEAST+R6")]
    vals = [A[k] for k, _ in order if k in A]
    xs = np.arange(len(vals))
    ax.bar(xs, [v["n_distinct"] for v in vals], width=0.6,
           color=[COMP, COMP, FOCAL][:len(vals)])
    for xi, v in zip(xs, vals):
        ax.text(xi, v["n_distinct"] + 4, f"{v['n_distinct']}\n{v['tie_fraction']*100:.0f}% tied",
                ha="center", va="bottom", fontsize=6)
    ax.set_xticks(xs)
    ax.set_xticklabels([lab for k, lab in order if k in A], fontsize=6)
    ax.set_ylabel("Distinct conservation values (of 209 residues)")
    ax.set_title("Free-rate heterogeneity more than doubles score resolution")
    ax.set_ylim(0, max(v["n_distinct"] for v in vals) * 1.30)
    letter(ax, "a")

    # (b) block bootstrap
    ax = axes[0, 1]
    iid = [r for r in Brows if r["block_length"].startswith("iid")][0]
    blk = [r for r in Brows if not r["block_length"].startswith("iid")]
    L = np.array([int(r["block_length"]) for r in blk])
    rho = np.array([r["rho"] for r in blk])
    lo = np.array([r["ci_low"] for r in blk])
    hi = np.array([r["ci_high"] for r in blk])
    ax.axhspan(iid["ci_low"], iid["ci_high"], color=COMP, alpha=0.3, zorder=0,
               label="pre-registered i.i.d. 95% CI")
    ax.errorbar(L, rho, yerr=[rho - lo, hi - rho], fmt="o", color=FOCAL, ms=3.5,
                lw=1.1, capsize=2, zorder=3, label="moving-block 95% CI")
    ax.axhline(0, color="#b03a2e", lw=0.8, ls=":", zorder=1)
    ax.set_xlabel("Block length (residues)")
    ax.set_ylabel("Spearman $\\rho$ (conservation vs RSA)")
    widen = 100 * (max(r["ci_width"] for r in blk) / iid["ci_width"] - 1)
    ax.set_title(f"Sequence-order dependence widens the interval by \u2264{widen:.0f}%")
    ax.legend(frameon=False, loc="lower left")
    ax.set_ylim(-0.72, 0.06)
    letter(ax, "b")

    # (c) paired open vs closed
    ax = axes[1, 0]
    t = C["table"]
    vals_c = [t["both"], t["open_only"], t["closed_only"]]
    ax.bar(np.arange(3), vals_c, width=0.55, color=[COMP, FOCAL, FOCAL])
    for xi, v in enumerate(vals_c):
        ax.text(xi, v + 0.3, str(v), ha="center", va="bottom", fontsize=7)
    ax.set_xticks(np.arange(3))
    ax.set_xticklabels(["exposed in\nboth states", "open only", "closed only"], fontsize=6)
    ax.set_ylabel("Highly conserved residues")
    p = C["mcnemar_exact_p"]
    exp = int(math.floor(math.log10(p)))
    ax.set_title(f"Membership flips one way: McNemar exact $p$ = "
                 f"{p/10**exp:.1f}\u00d710$^{{{exp}}}$")
    ax.set_ylim(0, max(vals_c) * 1.20)
    ax.text(0.02, 0.97, f"{C['n_ce_open']} conserved-exposed when open\n"
                        f"{C['n_ce_closed']} when closed\n{t['neither']} exposed in neither",
            transform=ax.transAxes, ha="left", va="top", fontsize=6, color="#444")
    letter(ax, "c")

    # (d) MaxASA scales
    ax = axes[1, 1]
    short = {"Wilke": "Tien 2013\n(pre-registered)", "Miller": "Miller 1987",
             "Sander": "Sander & Rost 1994", "Ahmad": "Ahmad 2003"}
    ys = np.arange(len(D))[::-1]
    for yi, row in zip(ys, D):
        lo_d, hi_d = (float(v) for v in row["rho_ci"].strip("[]").split(","))
        col = FOCAL if row["maxasa_scale"] == "Wilke" else COMP
        ax.plot([lo_d, hi_d], [yi, yi], color=col, lw=1.4, solid_capstyle="butt")
        ax.plot(row["rho"], yi, "o", color=col, ms=4)
    ax.set_yticks(ys)
    ax.set_yticklabels([short[r["maxasa_scale"]] for r in D], fontsize=6)
    ax.axvline(0, color="#b03a2e", lw=0.8, ls=":")
    ax.set_xlabel("Spearman $\\rho$ (conservation vs RSA)")
    ax.set_title("Normalisation scale does not move the association")
    ax.set_xlim(-0.72, 0.06)
    ax.margins(y=0.14)
    letter(ax, "d")

    fig.tight_layout(h_pad=2.2, w_pad=2.0)
    for ext in ("png", "pdf"):
        fig.savefig(work / f"P1_posthoc_summary.{ext}", bbox_inches="tight")
    plt.close(fig)


# ----------------------------------------------------------------- main
def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo", required=True, type=Path)
    ap.add_argument("--work", required=True, type=Path, help="output directory (not the repo)")
    args = ap.parse_args()
    repo, work = args.repo.resolve(), args.work.resolve()
    (work / "tables").mkdir(parents=True, exist_ok=True)

    sys.path.insert(0, str(repo / "scripts"))
    import goal6_analysis as G  # pre-registered estimator definitions

    base = pd.read_csv(repo / "results/tables/goal6_residue_table.tsv", sep="\t")
    for col in ["highly_conserved", "conserved_exposed", "functional", "dynamics"]:
        base[col] = base[col].astype(str).str.lower().isin(["true", "yes", "1"])
    assert len(base) == 209, f"expected the 209-residue analysis set, got {len(base)}"
    print(f"loaded analysis set: n={len(base)}  seed={G.SEED}  nboot={G.NBOOT}  nperm={G.NPERM}")

    out: dict = {"seed": G.SEED, "n_bootstrap": G.NBOOT, "n_permutations": G.NPERM,
                 "pre_registered": False}

    print("A  free-rate conservation metric ...")
    a_rows, a_scores = analysis_a(G, repo, work, base)
    out["A_free_rate"] = a_rows
    pd.DataFrame(a_rows).to_csv(work / "tables/posthoc_A_free_rate.tsv", sep="\t", index=False)
    a_scores.to_csv(work / "tables/posthoc_A_scores_per_residue.tsv", sep="\t", index=False)

    print("B  moving-block bootstrap ...")
    b_rows, b_meta = analysis_b(G, base)
    out["B_block_bootstrap"] = {"rows": b_rows, "meta": b_meta}
    pd.DataFrame(b_rows).to_csv(work / "tables/posthoc_B_block_bootstrap.tsv", sep="\t", index=False)

    print("C  paired open vs closed ...")
    out["C_paired_state"] = analysis_c(G, base)
    pd.DataFrame([out["C_paired_state"]]).to_csv(
        work / "tables/posthoc_C_paired_state.tsv", sep="\t", index=False)

    print("D  alternative MaxASA scales ...")
    d_rows = analysis_d(G, repo, base)
    out["D_maxasa_scales"] = d_rows
    pd.DataFrame(d_rows).to_csv(work / "tables/posthoc_D_maxasa_scales.tsv", sep="\t", index=False)

    (work / "posthoc_results.json").write_text(json.dumps(out, indent=2, default=str))

    print("F  figure ...")
    make_figure(out, work)

    print(f"wrote {work / 'posthoc_results.json'}, 5 tables and P1_posthoc_summary.{{png,pdf}}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
