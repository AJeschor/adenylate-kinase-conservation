#!/usr/bin/env python3
"""Extended sensitivity grid (#4): is any reported boundary load-bearing?

READ-ONLY. Reuses scripts/goal6_analysis.py building blocks (build / spearman_ci /
mwu / perm_delta / enrichment / cliffs_delta / classify / bh / SEED / NBOOT /
NPERM). Writes a NEW output directory; never overwrites frozen tables, run
records, paper files, or goal6_results.json. No paper is rebuilt. No timing or
ordering statements are emitted. Nothing is silently corrected.

Grid (one dimension at a time; other dimensions at current primary values):
  A) gap-occupancy cut-off T; rule "exclude residue if column gap_occupancy > T";
     primary T=0.5; existing cut-offs 0.3 / 0.2; sweep + no-exclusion + 0.
  B) percentile P defining "highly conserved" (score >= Pth percentile, ties at
     threshold INCLUDED current); report tie handling (included / excluded /
     tie-free); current P=75 (top quartile; threshold -0.1650; 43 ties at
     threshold -> n=57 not 52); existing top-tertile + invariant checked.
  Baseline cell (T=0.5; P=75; ties included; n=209; buried<0.10; exposed>0.25;
  current MaxASA; primary model) must reproduce current goal6_results.json.
"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np
from statsmodels.stats.multitest import multipletests

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import goal6_analysis as g  # noqa: E402

V2 = ROOT / "data/processed/v2"
OUT = ROOT / "results" / "sensitivity_extended_4"

VARIANT = "primary"
SCORE = "score"
RSA_KEY = "4AKE_A"                 # 4AKE chain A, RSA open, Tien-2013 maxASA
RSA_MODE = "three"                 # buried<0.10 ; partial ; exposed>0.25
FUNC_KEY = "functional"
DYN_KEY = "dynamics"
GAP_BASE = 0.5
P_BASE = 75.0

T_GRID = [1.0, 0.5, 0.4, 0.3, 0.25, 0.2, 0.1, 0.0]
P_GRID = [50.0, 60.0, 200.0 / 3.0, 70.0, 75.0, 80.0, 85.0, 90.0, 95.0]

INPUTS = [
    V2 / "conservation/primary_phylo.tsv",
    V2 / "rsa/rsa_per_state.tsv",
    V2 / "rsa/rsa_per_state_au.tsv",
    V2 / "annotation_mapped.tsv",
    ROOT / "data/processed/v2/goal6/goal6_results.json",
]

LABEL = ("#4 extended sensitivity grid; read-only; reproducible; NOT a multiplicity "
         "addition; cells unadjusted across the sweep; no timing statements.")


def sha256(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def analyse_pct(tab, label, hc="quartile", P=None, tie_included=True, tie_free=False,
                rsa_mode=RSA_MODE, func_key=FUNC_KEY, dyn_key=DYN_KEY):
    """Lean variant of goal6_analysis.analyse with arbitrary percentile P + tie handling.
    Reuses g.spearman_ci / g.mwu / g.perm_delta / g.enrichment / g.classify; g.bh for q."""
    cons = np.array([t["cons"] for t in tab], float)
    rsa = np.array([t["rsa"] for t in tab], float)
    cls = [g.classify(v, rsa_mode) for v in rsa]
    n = len(cons)

    if hc == "quartile":
        thr = float(np.percentile(cons, 75)); hcflag = cons >= thr; P_eff = 75.0; ties = "included"
    elif hc == "tertile":
        thr = float(np.percentile(cons, 100 * 2 / 3)); hcflag = cons >= thr; P_eff = 200.0 / 3.0; ties = "included"
    elif hc == "invariant":
        thr = 0.0; hcflag = np.array([t["rate"] == 0.0 for t in tab]); P_eff = None; ties = "n/a"
    elif hc == "pct":
        P_eff = float(P); thr = float(np.percentile(cons, P_eff))
        if tie_free:
            order = np.argsort(-cons, kind="stable"); k = int(round(n * (100.0 - P_eff) / 100.0))
            hcflag = np.zeros(n, bool); hcflag[order[:max(0, k)]] = True; ties = "tie-free-rank"
        elif tie_included:
            hcflag = cons >= thr; ties = "included"
        else:
            hcflag = cons > thr; ties = "excluded"
    else:
        raise ValueError(hc)

    ce = {t["resnum"] for t, c, h in zip(tab, cls, hcflag) if h and c == "exposed"}
    fam_dyn = {t["resnum"] for t in tab if t[dyn_key]}
    fam_func = {t["resnum"] for t in tab if t[func_key]}
    universe = {t["resnum"] for t in tab}

    res = {"label": label, "n_included": n, "hc_mode": hc, "hc_percentile": P_eff,
           "hc_threshold": thr, "n_highly_conserved": int(hcflag.sum()),
           "n_conserved_exposed": len(ce), "tie_handling": ties}

    sp = g.spearman_ci(cons.tolist(), rsa.tolist(), f"{label}|rho|all")
    res["H1_spearman_all"] = sp
    res["no_ci_includes_zero"] = bool(sp["ci_low"] > 0 or sp["ci_high"] < 0)

    lab = [t[dyn_key] for t in tab]; v = [t["cons"] for t in tab]
    m = g.mwu([x for x, l in zip(v, lab) if l], [x for x, l in zip(v, lab) if not l], f"{label}|h2c|dynamics")
    if m.get("testable"):
        m["perm_p"] = g.perm_delta(v, lab, f"{label}|h2perm|dynamics")
    res["H2_compare_dynamics"] = m

    res["H2_enrich_functional_all_remaining"] = g.enrichment(ce, fam_func, universe, f"{label}|h2e|functional|all_remaining")
    res["H2_enrich_dynamics_all_remaining"] = g.enrichment(ce, fam_dyn, universe, f"{label}|h2e|dynamics|all_remaining")

    # per-cell BH q within this cell (descriptive; NOT a global multiplicity addition; sensitivity itself unadjusted)
    fn = res["H2_enrich_functional_all_remaining"]; dn = res["H2_enrich_dynamics_all_remaining"]
    entries = [(res["H1_spearman_all"], "p"), (m, "perm_p" if m.get("testable") and m.get("perm_p") is not None else "p"),
               (fn, "p"), (dn, "p")]
    pv = [e[0].get(e[1]) for e in entries if e[0].get(e[1]) is not None and e[0].get("testable", True)]
    if pv:
        qs = multipletests(pv, method="fdr_bh")[1]
        idx = 0
        for e in entries:
            if e[0].get(e[1]) is not None and e[0].get("testable", True):
                e[0]["q"] = float(qs[idx]); idx += 1
        res["q_family_size"] = len(pv)
    res["q_note"] = "per-cell BH within cell; descriptive; not a global multiplicity addition; sensitivity across cells unadjusted"
    return res


def enrich_view(e: dict) -> dict:
    a = e.get("ce_annotated", 0); n_ce = e.get("n_ce", 0); c = e.get("bg_annotated", 0); n_bg = e.get("n_bg", 0)
    return {
        "odds_ratio": e.get("odds_ratio"), "enrichment_factor": e.get("enrichment_factor"),
        "or_ci_low": e.get("or_ci_low"), "or_ci_high": e.get("or_ci_high"),
        "p": e.get("p"), "q": e.get("q"), "testable": e.get("testable"),
        "n_ce": n_ce, "n_bg": n_bg, "ce_annotated": a, "bg_annotated": c,
        "prop_ce_annotated": (a / n_ce) if n_ce else None,
        "prop_bg_annotated": (c / n_bg) if n_bg else None,
        "remainder_denominator": (n_bg - c) + (n_ce - a),
        "or_plus_ef_reported_together": True,
    }


def cell_row(dim, value, R, excl):
    sp = R["H1_spearman_all"]; m = R["H2_compare_dynamics"]
    fn = enrich_view(R["H2_enrich_functional_all_remaining"]); dn = enrich_view(R["H2_enrich_dynamics_all_remaining"])
    excl_resnums = sorted(e["resnum"] for e in excl)
    return {
        "dimension": dim, "value": value,
        "n": R["n_included"], "n_excluded": len(excl), "excluded_residues": excl_resnums,
        "excluded_reasons": sorted({r for e in excl for r in e.get("reasons", "").split(";") if r}),
        "n_highly_conserved": R["n_highly_conserved"], "n_conserved_exposed": R["n_conserved_exposed"],
        "hc_threshold": R["hc_threshold"], "tie_handling": R["tie_handling"],
        # primary
        "rho": sp["rho"], "ci_low": sp["ci_low"], "ci_high": sp["ci_high"], "p": sp["p"], "q": sp.get("q"),
        "no_ci_includes_zero": R["no_ci_includes_zero"],
        # dynamics-limb contrast
        "dyn_n1": m.get("n1"), "dyn_n2": m.get("n2"), "dyn_cliffs_delta": m.get("delta"),
        "dyn_ci_low": m.get("ci_low"), "dyn_ci_high": m.get("ci_high"),
        "dyn_mwu_p": m.get("p"), "dyn_perm_p": m.get("perm_p"), "dyn_q": m.get("q"), "dyn_testable": m.get("testable"),
        # conserved-exposed enrichment
        "ce_functional_OR": fn["odds_ratio"], "ce_functional_EF": fn["enrichment_factor"],
        "ce_functional_or_ci_low": fn["or_ci_low"], "ce_functional_or_ci_high": fn["or_ci_high"],
        "ce_functional_p": fn["p"], "ce_functional_q": fn["q"],
        "ce_functional_n_ce": fn["n_ce"], "ce_functional_n_bg": fn["n_bg"],
        "ce_functional_ce_annotated": fn["ce_annotated"], "ce_functional_bg_annotated": fn["bg_annotated"],
        "ce_functional_prop_ce": fn["prop_ce_annotated"], "ce_functional_prop_bg": fn["prop_bg_annotated"],
        "ce_dynamics_OR": dn["odds_ratio"], "ce_dynamics_EF": dn["enrichment_factor"],
        "ce_dynamics_or_ci_low": dn["or_ci_low"], "ce_dynamics_or_ci_high": dn["or_ci_high"],
        "ce_dynamics_p": dn["p"], "ce_dynamics_q": dn["q"],
        "ce_dynamics_ce_annotated": dn["ce_annotated"], "ce_dynamics_bg_annotated": dn["bg_annotated"],
        "ce_dynamics_prop_ce": dn["prop_ce_annotated"], "ce_dynamics_prop_bg": dn["prop_bg_annotated"],
    }


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    discrepancy = []

    ann, rsa, cons = g.load()
    prov = {
        "label": LABEL,
        "read_only": True, "no_paper_modification": True, "no_docx": True, "no_re_freeze": True,
        "no_silent_in_place_correction": True, "no_timing_or_ordering_statements": True,
        "not_independent_review": True, "not_added_to_multiplicity_families": True, "sensitivity_unadjusted_across_cells": True,
        "reused": "scripts/goal6_analysis.py: build, spearman_ci, mwu, perm_delta, enrichment, cliffs_delta, classify, bh",
        "primary_quantity": "Spearman rho(conservation, RSA); 95% percentile bootstrap CI; no-CI-includes-zero",
        "seed": g.SEED, "n_boot": g.NBOOT, "n_perm": g.NPERM,
        "variant": VARIANT, "score": SCORE, "rsa_key": RSA_KEY, "rsa_mode": RSA_MODE,
        "buried_lt": g.BURIED, "exposed_gt": g.EXPOSED, "maxasa": "Tien-2013 4AKE chain A (unchanged)",
        "gap_rule": "exclude residue if column gap_occupancy > T", "gap_base": GAP_BASE,
        "highly_conserved": "score >= Pth percentile of analysed set; current P=75; ties at threshold INCLUDED (baseline)",
        "func_key": FUNC_KEY, "dyn_key": DYN_KEY, "or_ef_convention": "OR and EF together + both proportions + CI + p + q; not OR-only; Haldane +0.5 only if a zero cell",
        "q_note": "per-cell BH within cell (descriptive); not a global multiplicity addition; sensitivity across cells unadjusted",
        "T_grid": T_GRID, "P_grid": P_GRID,
        "inputs_sha256": {str(p.relative_to(ROOT)): sha256(p) for p in INPUTS if p.exists()},
        "command": ".tools/bin/micromamba run -p .conda/ak-conservation python scripts/sensitivity_grid_extended.py",
    }

    rows = []

    # ---------------- BASELINE (must reproduce current goal6_results.json; STOP otherwise) ----------------
    tab0, excl0 = g.build(ann, rsa, cons, variant=VARIANT, score=SCORE, rsa_key=RSA_KEY, gap_thr=GAP_BASE)
    R0 = analyse_pct(tab0, "primary", hc="quartile", rsa_mode=RSA_MODE)
    baseline = {
        "cell": {"T": GAP_BASE, "P": P_BASE, "tie_handling": "included", "n": R0["n_included"]},
        "n_excluded": len(excl0), "excluded_residues": sorted(e["resnum"] for e in excl0),
        "rho": R0["H1_spearman_all"]["rho"], "ci_low": R0["H1_spearman_all"]["ci_low"], "ci_high": R0["H1_spearman_all"]["ci_high"],
        "no_ci_includes_zero": R0["no_ci_includes_zero"], "n_highly_conserved": R0["n_highly_conserved"],
        "n_conserved_exposed": R0["n_conserved_exposed"], "hc_threshold": R0["hc_threshold"],
        "ce_functional": enrich_view(R0["H2_enrich_functional_all_remaining"]),
        "ce_dynamics": enrich_view(R0["H2_enrich_dynamics_all_remaining"]),
        "dynamics_compare": R0["H2_compare_dynamics"],
    }

    # reproduce current frozen primary exactly (read-only comparison; nothing re-derived in place)
    ref_path = V2 / "goal6/goal6_results.json"
    reproduced = None
    if ref_path.exists():
        ref = json.load(open(ref_path))["primary"]
        ref_fn = ref["H2_enrich"]["functional|all_remaining"]; ref_dyn = ref["H2_enrich"]["dynamics|all_remaining"]
        checks = {
            "n_included": (R0["n_included"], ref["n_included"]),
            "n_highly_conserved": (R0["n_highly_conserved"], ref["n_highly_conserved"]),
            "n_conserved_exposed": (R0["n_conserved_exposed"], ref["n_conserved_exposed"]),
            "rho": (R0["H1_spearman_all"]["rho"], ref["H1_spearman"]["all"]["rho"]),
            "ci_low": (R0["H1_spearman_all"]["ci_low"], ref["H1_spearman"]["all"]["ci_low"]),
            "ci_high": (R0["H1_spearman_all"]["ci_high"], ref["H1_spearman"]["all"]["ci_high"]),
            "hc_threshold": (R0["hc_threshold"], ref["hc_threshold"]),
            "func_OR": (R0["H2_enrich_functional_all_remaining"]["odds_ratio"], ref_fn["odds_ratio"]),
            "func_EF": (R0["H2_enrich_functional_all_remaining"]["enrichment_factor"], ref_fn["enrichment_factor"]),
            "dyn_OR": (R0["H2_enrich_dynamics_all_remaining"]["odds_ratio"], ref_dyn["odds_ratio"]),
            "dyn_EF": (R0["H2_enrich_dynamics_all_remaining"]["enrichment_factor"], ref_dyn["enrichment_factor"]),
        }
        def close(a, b, tol=1e-9):
            if a is None or b is None:
                return a == b
            return abs(float(a) - float(b)) <= tol * max(1.0, abs(float(b)))
        reproduced = {k: {"got": v[0], "expected": v[1], "match": close(v[0], v[1])} for k, v in checks.items()}
        ok = all(c["match"] for c in reproduced.values())
    else:
        ok = False
        reproduced = {"error": "reference goal6_results.json not found"}

    baseline_out = {"baseline": baseline, "reproduced_vs_frozen_goal6_results": reproduced, "all_match": ok}
    json.dump(baseline_out, open(OUT / "baseline_reproduction.json", "w"), indent=2, default=float)

    if not ok:
        discrepancy.append({"severity": "S1", "item": "baseline reproduction failed",
                            "detail": "baseline cell did not reproduce frozen goal6_results.json; STOP", "closure": "open"})
        json.dump(discrepancy, open(OUT / "discrepancy_log.json", "w"), indent=2, default=float)
        json.dump(prov, open(OUT / "provenance.json", "w"), indent=2, default=float)
        print("BASELINE REPRODUCTION FAILED — STOP + report. See baseline_reproduction.json")
        print(json.dumps(reproduced, indent=2, default=float))
        sys.exit(2)

    rows.append(cell_row("baseline", "T=0.5;P=75;ties-incl", R0, excl0))

    # ---------------- A) gap-occupancy T sweep (P=75) ----------------
    for T in T_GRID:
        key = f"T={T}"
        tab, excl = g.build(ann, rsa, cons, variant=VARIANT, score=SCORE, rsa_key=RSA_KEY, gap_thr=T)
        R = analyse_pct(tab, f"gap_T_{T}", hc="quartile", rsa_mode=RSA_MODE)
        rows.append(cell_row("A_gap_threshold_T", T, R, excl))

    # ---------------- B) highly-conserved percentile P sweep (T=0.5) ----------------
    tabb, exclb = g.build(ann, rsa, cons, variant=VARIANT, score=SCORE, rsa_key=RSA_KEY, gap_thr=GAP_BASE)
    for P in P_GRID:
        R = analyse_pct(tabb, f"hc_P_{P:.4f}", hc="pct", P=P, tie_included=True, rsa_mode=RSA_MODE)
        rows.append(cell_row("B_highly_conserved_percentile_P", round(P, 6), R, exclb))
    # tie-handling comparison at P=75
    for tie_included, tie_free, tag in [(True, False, "ties_included"), (False, False, "ties_excluded"), (True, False, "ties_included")]:
        if tag == "ties_included" and any(r["dimension"] == "B_tie_handling" and r["value"] == "ties_included" for r in rows):
            continue
        R = analyse_pct(tabb, f"hc_P75_ties_{tag}", hc="pct", P=P_BASE, tie_included=tie_included, tie_free=tie_free, rsa_mode=RSA_MODE)
        rows.append(cell_row("B_tie_handling", tag, R, exclb))
    R = analyse_pct(tabb, "hc_P75_tie_free_rank", hc="pct", P=P_BASE, tie_free=True, rsa_mode=RSA_MODE)
    rows.append(cell_row("B_tie_handling", "tie_free_rank", R, exclb))
    # cross-check existing invariant / top-tertile modes
    R = analyse_pct(tabb, "hc_invariant", hc="invariant", rsa_mode=RSA_MODE); rows.append(cell_row("B_crosscheck", "invariant_only", R, exclb))
    R = analyse_pct(tabb, "hc_tertile", hc="tertile", rsa_mode=RSA_MODE); rows.append(cell_row("B_crosscheck", "top_tertile", R, exclb))

    # ---------------- write outputs (new dir) ----------------
    def clean(o):
        if isinstance(o, dict): return {k: clean(v) for k, v in o.items()}
        if isinstance(o, list): return [clean(v) for v in o]
        if isinstance(o, (np.floating, np.integer)): return o.item()
        if isinstance(o, np.bool_): return bool(o)
        return o

    rows = clean(rows)

    # CSV
    import csv
    csv_path = OUT / "sensitivity_grid.csv"
    cols = sorted({k for r in rows for k in r})
    with open(csv_path, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, extrasaction="ignore"); w.writeheader()
        for r in rows:
            w.writerow({k: (json.dumps(v) if isinstance(v, (list, dict)) else v) for k, v in r.items()})

    json.dump({"label": LABEL, "n_cells": len(rows), "cells": rows}, open(OUT / "sensitivity_grid.json", "w"), indent=2, default=float)

    rhos = [r["rho"] for r in rows if r.get("rho") is not None]
    no_zero_all = all(r["no_ci_includes_zero"] for r in rows)
    # load-bearing checks vs baseline
    b = rows[0]
    def mat(x, y, tol=1e-9):
        return x is not None and y is not None and abs(float(x) - float(y)) <= tol * max(1.0, abs(float(y)))
    breaks_zero = [r for r in rows if not r["no_ci_includes_zero"]]
    verdict = {
        "label": LABEL,
        "n_cells": len(rows),
        "rho_range": [min(rhos), max(rhos)] if rhos else None,
        "any_cell_breaks_no_ci_includes_zero": (not no_zero_all),
        "cells_breaking_no_ci_includes_zero": [{"dimension": r["dimension"], "value": r["value"], "rho": r["rho"], "ci": [r["ci_low"], r["ci_high"]]} for r in breaks_zero],
        "baseline_rho": b["rho"], "baseline_OR": b["ce_functional_OR"], "baseline_EF": b["ce_functional_EF"],
        "baseline_n": b["n"], "baseline_n_highly_conserved": b["n_highly_conserved"], "baseline_n_conserved_exposed": b["n_conserved_exposed"],
        # is each reported boundary load-bearing?
        "gap_T_base": GAP_BASE, "hc_P_base": P_BASE,
        "gap_threshold_T_load_bearing": any(not r["no_ci_includes_zero"] for r in rows if r["dimension"] == "A_gap_threshold_T"),
        "hc_percentile_P_load_bearing": any(not r["no_ci_includes_zero"] for r in rows if r["dimension"].startswith("B_")),
        "conserved_exposed_set_size_varies": len({r["n_conserved_exposed"] for r in rows}) > 1,
        "n_varies": len({r["n"] for r in rows}) > 1,
        "current_conserved_exposed_n19_reproduced_at_baseline": b["n_conserved_exposed"] == 19,
        "honest_scope": ("Sensitivity sweep of stated boundaries only; cells unadjusted; NOT added to multiplicity families; "
                         "NOT independent review; conservation/RSA constructs unchanged; residues not independent; "
                         "no new claim; current paper not modified; no timing statements."),
    }
    # load-bearing on OR/EF too
    def or_ef_changes(r):
        return (not mat(r["ce_functional_OR"], b["ce_functional_OR"])) or (not mat(r["ce_functional_EF"], b["ce_functional_EF"]))
    verdict["any_material_OR_EF_change_vs_baseline"] = any(or_ef_changes(r) for r in rows[1:])
    verdict["or_ef_note"] = ("OR/EF magnitude is recomputed per cell; conserved-exposed set size and remainder change with T/P, "
                             "so per-cell OR/EF differ from baseline mechanically. 'load-bearing' here = break no-CI-includes-zero, "
                             "loss of conserved-exposed enrichment significance, or conclusion change; current OR 20.00 EF 8.00 "
                             "(functional) and dynamics OR~2.00 EF~1.53 reproduced at baseline.")
    verdict["conclusion_unchanged_everywhere"] = no_zero_all
    verdict["conclusion_definition"] = "no-CI-includes-zero for primary rho; reproduced OR/EF conserved-exposed; no new claim"
    # --- conserved-exposed enrichment significance, separate from primary rho ---
    def ce_sig(r, pre):
        lo = r.get(pre + "or_ci_low"); hi = r.get(pre + "or_ci_high"); q = r.get(pre + "q")
        return (lo is not None and hi is not None and (lo > 1 or hi < 1)) and (q is not None and q < 0.05)
    verdict["functional_CE_enrichment_significant_everywhere"] = all(ce_sig(r, "ce_functional_") for r in rows if r.get("ce_functional_q") is not None)
    verdict["current_conserved_exposed_n19_OR20_EF8_reproduced_at_baseline"] = (b["n_conserved_exposed"] == 19 and mat(b["ce_functional_OR"], 20.0) and mat(b["ce_functional_EF"], 8.0))
    # --- dynamics-limb contrast (H2 dynamics vs not) is NOT simply always-null across the sweep ---
    verdict["dynamics_limb_baseline_null"] = not (b.get("dyn_q") is not None and b["dyn_q"] < 0.05)
    verdict["dynamics_limb_significant_in_cells"] = [{"dimension": r["dimension"], "value": r["value"], "cliffs_delta": r["dyn_cliffs_delta"], "q": r["dyn_q"], "OR_note": r["ce_dynamics_OR"]} for r in rows if r.get("dyn_q") is not None and r["dyn_q"] < 0.05]
    verdict["dynamics_CE_significant_in_cells"] = [{"dimension": r["dimension"], "value": r["value"], "OR": r["ce_dynamics_OR"], "EF": r["ce_dynamics_EF"], "q": r["ce_dynamics_q"]} for r in rows if ce_sig(r, "ce_dynamics_")]
    verdict["dynamics_note"] = ("baseline dynamics limb null (OR~2.00 EF~1.53; q); reproduced at baseline; in this extended sweep, stricter gap T "
                                "(and lower hc P in two cells) can make the dynamics contrast significant; UNADJUSTED sensitivity, NOT a global "
                                "multiplicity addition; does not rescue residue-level dynamics from domain-membership caveat.")
    verdict["q_convention"] = ("output p + per-cell BH q; sensitivity across cells unadjusted; not added to paper multiplicity families; "
                               "per-cell q family size = number of testable tests in cell (NOT paper BH-20); OR+EF together + proportions + CI + p + q; OR never shown alone.")
    # restate boundary verdict honestly (primary-rho break + conserved-exposed loss + OR/EF + conclusion)
    verdict["gap_threshold_T_load_bearing_including_dynamics"] = any(
        (not r["no_ci_includes_zero"]) or (r.get("dyn_q") is not None and r["dyn_q"] < 0.05)
        for r in rows if r["dimension"] == "A_gap_threshold_T")
    verdict["hc_percentile_P_load_bearing_including_dynamics"] = any(
        (not r["no_ci_includes_zero"]) or (r.get("dyn_q") is not None and r["dyn_q"] < 0.05)
        for r in rows if r["dimension"].startswith("B_"))
    verdict["any_break_of_no_ci_includes_zero"] = not no_zero_all
    verdict["any_loss_of_conserved_exposed_enrichment_significance"] = not verdict["functional_CE_enrichment_significant_everywhere"]

    json.dump(verdict, open(OUT / "verdict.json", "w"), indent=2, default=float)
    json.dump(discrepancy, open(OUT / "discrepancy_log.json", "w"), indent=2, default=float)
    json.dump(prov, open(OUT / "provenance.json", "w"), indent=2, default=float)

    # checksums of emitted outputs
    out_files = ["sensitivity_grid.csv", "sensitivity_grid.json", "baseline_reproduction.json", "verdict.json", "discrepancy_log.json", "provenance.json"]
    json.dump({f: sha256(OUT / f) for f in out_files if (OUT / f).exists()}, open(OUT / "checksums.json", "w"), indent=2)

    readme = f"""# Extended sensitivity grid (#4) — read-only

{LABEL}

Reuses `scripts/goal6_analysis.py` (read-only import; does NOT run `main`, does NOT write in place).
NOTHING modifies `manuscript/fifth_draft_v1.tex`, `appendix_f_audit_source.tex`, `*.bib`, `cseny.bst`,
`doi.sty`, `set.sty`, any `.docx`, any frozen table, run record, or `goal6_results.json`. Current PDF
is not rebuilt. No `.docx`. No timing/ordering/date statements.

## Reproduce
```
.tools/bin/micromamba run -p .conda/ak-conservation python scripts/sensitivity_grid_extended.py
```
Inputs (sha256 in `provenance.json`), seed `{g.SEED}`, n_boot `{g.NBOOT}`, n_perm `{g.NPERM}`.

## Grid
- **A** gap-occupancy `T` (`exclude if gap_occupancy > T`); base `T=0.5`; sweep {T_GRID}; P=75.
- **B** highly-conserved percentile `P` (`score >= Pth pct`, ties included base); base `P=75`; sweep {P_GRID};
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
"""
    (OUT / "README.md").write_text(readme)
    (OUT / "rerun.sh").write_text("#!/bin/sh\ncd \"$(dirname \"$0\")/../..\"\n"
                                  ".tools/bin/micromamba run -p .conda/ak-conservation python scripts/sensitivity_grid_extended.py\n")

    print(json.dumps(verdict, indent=2, default=float))
    print("\nwrote", OUT)
    print("cells", len(rows), "| csv", csv_path.name, "| checksums checksums.json")


if __name__ == "__main__":
    main()
