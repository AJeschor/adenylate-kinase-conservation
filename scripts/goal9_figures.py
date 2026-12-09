#!/usr/bin/env python3
"""Goal 9 — figures for the v2 pre-registered analysis.

Reads ONLY the frozen outputs in results/tables/ (plus the chain-A structure that
Goal 5 ran FreeSASA on) and renders every figure from them. No statistic is
recomputed here: every estimate, CI and q-value printed on a figure is read from
the table that Goal 6 / Goal 7 wrote. Scope rules hold — association only, no
causal language, no new structural metric; the structures carry existing
conservation and RSA values in the B-factor column and nothing else.

Outputs (figures/):
  F1_rsa_vs_conservation      H1: RSA vs conservation, all 209 included residues
  F2_domain_burial            H1: conservation by RSA class within each domain
  F3_*.pdb / F3_selections.txt  4AKE chain A, B-factor = conservation / RSA
  F4_sensitivity              Goal 7: 19 alternative specifications
  S1_per_residue_track        per-residue conservation and RSA along the sequence
  S2_annotation_effects       H2: Cliff's delta per annotation family

Each figure also gets a paper-ready `*.caption.md`. Those captions are then
written into the thesis: every `![...](figures/<stem>.png)` embed in
ROOT/manuscript/*.md has its alt text replaced by the caption, verbatim, because
Pandoc turns the alt text of a standalone image into the LaTeX \\caption{} that
reaches the page and the List of Figures. Re-running this script therefore keeps
the manuscript in step with the run instead of letting the two drift. The sync is
idempotent, changes nothing else in those files, and is skipped when there is no
manuscript directory (as in the staging-mirror provenance runs).

Usage: goal9_figures.py [--root DIR] [--outdir DIR]
                        [--manuscript DIR | --no-manuscript]
"""
import argparse
import re
from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.lines import Line2D
from matplotlib.patches import Patch

SEED = 20261129
DPI = 300
# Pre-registered RSA cut-offs (execution_steps Goal 5/6).
BURIED, EXPOSED = 0.10, 0.25
# Domain colours: one hue per domain, reused on every panel and both structures.
DOM = {"CORE": "#3B6EA5", "NMP": "#E08214", "LID": "#7B3294"}
DOM_ORDER = ["CORE", "NMP", "LID"]
CLASS_ORDER = ["buried", "partial", "exposed"]
FLAG = "#000000"      # conserved-and-exposed ring
GREY = "#9A9A9A"
SENTINEL = -1.00      # B-factor for residues excluded by the gap rule


def style(sizes=(8, 7, 6)):
    """Role-mapped font ladder, outward ticks, frameless legends, 300 dpi."""
    base, annot, tick = sizes
    mpl.rcParams.update({
        "figure.dpi": 150, "savefig.dpi": DPI, "savefig.bbox": "tight",
        "font.size": base, "axes.titlesize": base, "axes.labelsize": base,
        "legend.fontsize": annot, "xtick.labelsize": tick, "ytick.labelsize": tick,
        "axes.titlelocation": "left", "axes.titleweight": "regular", "axes.titlepad": 6,
        "axes.spines.top": False, "axes.spines.right": False,
        "xtick.direction": "out", "ytick.direction": "out",
        "legend.frameon": False, "legend.handletextpad": 0.5, "legend.borderpad": 0.2,
        "lines.markeredgewidth": 0.6, "axes.linewidth": 0.7,
        "xtick.major.width": 0.7, "ytick.major.width": 0.7,
        "font.family": "sans-serif", "pdf.fonttype": 42, "ps.fonttype": 42,
    })


def tsv(p):
    return pd.read_csv(p, sep="\t")


def parse_ci(s):
    """'[-0.613, -0.404]' -> (-0.613, -0.404)."""
    lo, hi = re.findall(r"-?\d+\.?\d*", str(s))[:2]
    return float(lo), float(hi)


def fmt_q(q):
    q = str(q).strip()
    return "q < 0.0001" if q.startswith("<") else f"q = {float(q):.3g}"


def qtxt(q):
    """Caption-style q value: 'q < 0.0001' or 'q = 0.0713' (keeps the stored digits)."""
    q = str(q).strip()
    return "q < 0.0001" if q.startswith("<") else f"q = {q}"


def thou(x):
    return f"{int(x):,}"


def save(fig, out, stem):
    for ext in ("png", "pdf"):
        # CreationDate=None keeps the PDF byte-reproducible for checksum records.
        fig.savefig(out / f"{stem}.{ext}",
                    metadata={"CreationDate": None} if ext == "pdf" else None)
    plt.close(fig)
    return out / f"{stem}.png"


# --------------------------------------------------------------- F1
def fig1(d, ce, h1, out):
    """RSA vs conservation, every included residue, coloured by domain."""
    overall = h1[(h1.test == "Spearman rho") & (h1.domain == "all")].iloc[0]
    lo, hi = parse_ci(overall.ci)
    fig = plt.figure(figsize=(6.4, 4.6))
    gs = fig.add_gridspec(2, 2, width_ratios=[1, 0.18], height_ratios=[0.18, 1],
                          wspace=0.04, hspace=0.04)
    ax = fig.add_subplot(gs[1, 0])
    axt = fig.add_subplot(gs[0, 0], sharex=ax)
    axr = fig.add_subplot(gs[1, 1], sharey=ax)

    # class boundaries
    for x in (BURIED, EXPOSED):
        ax.axvline(x, color=GREY, lw=0.6, ls=(0, (4, 3)), zorder=0)
    ax.axhline(0, color=GREY, lw=0.6, ls=(0, (1, 2)), zorder=0)

    for dom in DOM_ORDER:
        g = d[d.domain == dom]
        ax.scatter(g.rsa, g.cons, s=16, facecolor=DOM[dom], edgecolor="white",
                   linewidth=0.3, alpha=0.9, zorder=3, label=f"{dom} (n = {len(g)})")
    flagged = d[d.conserved_exposed]
    ax.scatter(flagged.rsa, flagged.cons, s=46, facecolor="none", edgecolor=FLAG,
               linewidth=0.8, zorder=4)

    # label the three most exposed flagged residues (§6.9 extremes)
    for _, r in flagged.nlargest(3, "rsa").iterrows():
        ax.annotate(f"{r.aa}{r.resnum}", (r.rsa, r.cons), textcoords="offset points",
                    xytext=(-6, -11), ha="right", fontsize=7,
                    arrowprops=dict(arrowstyle="-", lw=0.5, color=FLAG,
                                    shrinkA=0, shrinkB=3))
    n_inv = int((d.cons == 0).sum())
    ax.text(0.012, 0.985,
            f"dotted line: {n_inv} invariant sites (site rate = 0)\n"
            f"dashed lines: buried < {BURIED:.2f}   |   exposed > {EXPOSED:.2f}",
            transform=ax.transAxes, ha="left", va="top", fontsize=7,
            color="#444444", linespacing=1.4)

    ax.text(0.015, 0.355,
            f"Spearman $\\rho$ = {overall.estimate:+.3f}  [{lo:.3f}, {hi:.3f}],  "
            f"{fmt_q(overall.q)},  n = {int(overall.n)}",
            transform=ax.transAxes, fontsize=7, va="bottom")

    ax.set_xlabel("Relative solvent accessibility (4AKE chain A, Tien 2013 MaxASA)")
    ax.set_ylabel("Conservation  (\u2212IQ-TREE site rate;  0 = invariant)\n"
                  "higher = more conserved", linespacing=1.4)
    ax.margins(x=0.04)
    ax.set_ylim(d.cons.min() * 1.03, 0.52)

    handles = [Line2D([], [], marker="o", ls="", markerfacecolor=DOM[k],
                      markeredgecolor="white", markersize=4.5,
                      label=f"{k} (n = {int((d.domain == k).sum())})") for k in DOM_ORDER]
    handles.append(Line2D([], [], marker="o", ls="", markerfacecolor="none",
                          markeredgecolor=FLAG, markersize=6.5,
                          label=f"conserved & exposed (n = {len(ce)}; "
                                f"{int(ce.functional.sum())} annotated)"))
    ax.legend(handles=handles, loc="lower right", bbox_to_anchor=(1.0, 0.09),
              handlelength=1.0, labelspacing=0.35)

    axt.hist(d.rsa, bins=28, color=GREY, lw=0)
    axr.hist(d.cons, bins=28, orientation="horizontal", color=GREY, lw=0)
    for a in (axt, axr):
        a.set_axis_off()

    axt.set_title("Conservation declines as solvent accessibility rises", pad=4)
    return save(fig, out, "F1_rsa_vs_conservation")


# --------------------------------------------------------------- F2
def fig2(d, h1, out):
    """Conservation by RSA class, within each domain; delta annotated per panel."""
    rng = np.random.default_rng(SEED)
    delt = h1[h1.test.str.startswith("Mann-Whitney")].set_index("domain")
    fig, axes = plt.subplots(1, 3, figsize=(6.4, 3.3), sharey=True,
                             gridspec_kw=dict(wspace=0.08))
    for ax, dom in zip(axes, DOM_ORDER):
        g = d[d.domain == dom]
        for i, cl in enumerate(CLASS_ORDER):
            v = g.loc[g.rsa_class == cl, "cons"].to_numpy()
            if len(v) == 0:
                continue
            x = i + rng.uniform(-0.17, 0.17, len(v))
            inner = cl == "partial"
            ax.scatter(x, v, s=13, facecolor="none" if inner else DOM[dom],
                       edgecolor=DOM[dom], linewidth=0.5,
                       alpha=0.55 if inner else 0.85, zorder=3)
            ax.plot([i - 0.28, i + 0.28], [np.median(v)] * 2, color="black",
                    lw=1.4, zorder=4, solid_capstyle="butt")
            ax.annotate(f"n = {len(v)}", (i, 0.04), xycoords=("data", "axes fraction"),
                        ha="center", fontsize=6, color="#666666")
        row = delt.loc[dom]
        lo, hi = parse_ci(row.ci)
        tr = ax.get_xaxis_transform()
        ax.plot([0, 2], [0.23, 0.23], transform=tr, color="#444444", lw=0.6,
                clip_on=False)
        for xe in (0, 2):
            ax.plot([xe, xe], [0.23, 0.245], transform=tr, color="#444444", lw=0.6,
                    clip_on=False)
        ax.text(1, 0.205, f"$\\delta$ = {row.estimate:.3f} [{lo:.2f}, {hi:.2f}]\n{fmt_q(row.q)}",
                transform=tr, ha="center", va="top", fontsize=6.5, color="#444444",
                linespacing=1.4)
        ax.set_xticks(range(3))
        ax.set_xticklabels(["buried\n<0.10", "partial", "exposed\n>0.25"])
        ax.set_title(f"{dom}", fontsize=8)
        ax.set_xlim(-0.55, 2.55)
    axes[0].set_ylabel("Conservation  (\u2212site rate)")
    axes[0].set_ylim(d.cons.min() * 1.48, d.cons.max() + 0.14)
    axes[1].set_xlabel("Relative solvent accessibility class")
    fig.subplots_adjust(top=0.80)
    fig.suptitle("Buried residues are more conserved in CORE and LID; NMP is "
                 "under-powered and not significant",
                 x=0.045, y=0.985, ha="left", va="top", fontsize=8)
    fig.text(0.045, 0.915,
             "Cliff's $\\delta$ compares buried with exposed; partial residues are "
             "shown (open) but are not in that test.",
             fontsize=6.5, color="#666666", ha="left", va="top")
    return save(fig, out, "F2_domain_burial")


# --------------------------------------------------------------- F4
def fig4(sens, h1, out):
    """Specification curve: every alternative analysis choice, rho with CI."""
    prim = h1[(h1.test == "Spearman rho") & (h1.domain == "all")].iloc[0]
    plo, phi = parse_ci(prim.ci)
    s = sens.iloc[::-1].reset_index(drop=True)      # first row at the top
    y = np.arange(len(s))
    fig, ax = plt.subplots(figsize=(6.4, 5.0))
    ax.axvspan(plo, phi, color="#3B6EA5", alpha=0.11, lw=0, zorder=0)
    ax.axvline(0, color="#444444", lw=0.7, zorder=1)
    lo, hi = zip(*[parse_ci(c) for c in s.rho_ci])
    ax.hlines(y, lo, hi, color="#555555", lw=0.9, zorder=2)
    ax.scatter(s.rho, y, s=22, color="#3B6EA5", zorder=3)
    for yi, (r, n) in enumerate(zip(s.rho, s.n)):
        ax.annotate(f"{r:+.3f}" + ("" if n == 209 else f"  (n = {n})"),
                    (max(hi[yi], 0) + 0.012, yi), va="center", fontsize=6.5,
                    color="#444444")
    ax.set_yticks(y)
    # goal8 still words the NMP + LID family as the "dynamics set"
    relabel = {"Dynamics set restricted to evidence tier \u2260 none":
               "Mobile-domain set restricted to its 11 annotated residues"}
    ax.set_yticklabels([relabel.get(x, x) for x in s.description], fontsize=6.5)
    ax.set_ylim(-0.8, len(s) - 0.2)
    ax.set_xlim(-0.82, 0.30)
    ax.set_xlabel("Spearman $\\rho$ (conservation vs RSA), 95% bootstrap CI")
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.annotate(f"primary analysis\n$\\rho$ = {prim.estimate:+.3f} "
                f"[{plo:.3f}, {phi:.3f}]",
                ((plo + phi) / 2, len(s) - 0.35), ha="center", va="bottom",
                fontsize=6.5, color="#2A5580", linespacing=1.3)
    ax.set_title("Every alternative specification reproduces the negative "
                 "association", pad=18)
    return save(fig, out, "F4_sensitivity")


# --------------------------------------------------------------- S1
def figS1(d, exc, out):
    """Per-residue conservation and RSA along the sequence, with domain bands."""
    segs = {"CORE": [(1, 29), (60, 121), (160, 185), (191, 214)],
            "NMP": [(30, 59)], "LID": [(122, 159)]}
    full = pd.DataFrame({"resnum": np.arange(1, 215)}).merge(d, on="resnum", how="left")
    fig, (a1, a2, a3) = plt.subplots(
        3, 1, figsize=(6.6, 3.9), sharex=True,
        gridspec_kw=dict(height_ratios=[1, 1, 0.12], hspace=0.12))
    exl = set(exc.resnum)
    for ax, col, lab in ((a1, "cons", "Conservation\n(\u2212site rate)"),
                         (a2, "rsa", "RSA\n(4AKE chain A)")):
        colors = [DOM.get(dm, GREY) for dm in full.domain.fillna("")]
        ax.bar(full.resnum, full[col].fillna(0), width=0.9, color=colors, lw=0)
        for r in sorted(exl):
            ax.axvspan(r - 0.5, r + 0.5, color=GREY, alpha=0.5, hatch="///",
                       lw=0, zorder=2)
        ax.set_ylabel(lab, fontsize=7, linespacing=1.3)
        ax.margins(x=0.005)
    a2.axhline(EXPOSED, color="#444444", lw=0.6, ls=(0, (4, 3)))
    a2.annotate("exposed > 0.25", (2, EXPOSED), xytext=(0, 3),
                textcoords="offset points", ha="left", fontsize=6, color="#444444")
    for _, r in d[d.conserved_exposed].iterrows():
        a1.plot(r.resnum, 0.10, marker="v", ms=2.6, color=FLAG, clip_on=False)
    a1.text(0.995, 1.055, "\u25bc conserved & exposed", transform=a1.transAxes,
            ha="right", va="bottom", fontsize=6, color=FLAG)
    for dom, ss in segs.items():
        for lo, hi in ss:
            a3.axvspan(lo - 0.5, hi + 0.5, color=DOM[dom], alpha=0.85, lw=0)
            if hi - lo > 20:
                a3.text((lo + hi) / 2, 0.5, dom, ha="center", va="center",
                        fontsize=6, color="white")
    a3.set_ylim(0, 1)
    a3.set_yticks([])
    for sp in a3.spines.values():
        sp.set_visible(False)
    a3.set_xlabel("Residue number (E. coli K-12 adenylate kinase, UniProt P69441)")
    a3.set_xlim(0.5, 214.5)
    a1.set_title("Conservation and accessibility along the sequence", pad=16)
    a1.text(0.0, 1.055, "hatched = excluded by the gap rule (A186\u2013N190)",
            transform=a1.transAxes, fontsize=6, color="#666666", ha="left", va="bottom")
    return save(fig, out, "S1_per_residue_track")


# --------------------------------------------------------------- S2
def figS2(h2, out):
    """Cliff's delta per annotation family (H2a)."""
    s = h2.iloc[::-1].reset_index(drop=True)
    y = np.arange(len(s))
    lo, hi = zip(*[parse_ci(c) for c in s.ci])
    fig, ax = plt.subplots(figsize=(6.0, 2.9))
    ax.axvline(0, color="#444444", lw=0.7)
    ax.hlines(y, lo, hi, color="#555555", lw=0.9)
    ax.scatter(s.cliffs_delta, y, s=24, color="#3B6EA5", zorder=3)
    for yi, r in s.iterrows():
        ax.annotate(f"{r.cliffs_delta:+.3f}   {fmt_q(r.q)}", (hi[yi] + 0.02, yi),
                    va="center", fontsize=6.5, color="#444444")
    # goal6 still keys the NMP + LID family as "dynamics"; label it by what it is.
    names = {"dynamics": "mobile domain (NMP + LID)"}
    labels = [f"{names.get(n, n.replace('_', ' '))}  (n = {k})"
              for n, k in zip(s.family, s.n_annotated)]
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=7)
    ax.set_ylim(-0.7, len(s) - 0.3)
    ax.set_xlim(-0.12, 1.42)
    ax.tick_params(axis="y", length=0)
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("Cliff's $\\delta$, annotated vs remaining residues "
                  "(positive = annotated more conserved)")
    ax.set_title("Functionally annotated residues are more conserved; the "
                 "mobile domains are not", pad=16)
    fig.text(0.125, 0.885,
             "The mobile-domain row is NMP \u222a LID against CORE: a "
             "domain-location contrast, not a test of residue-level dynamics.",
             fontsize=6, color="#666666", ha="left")
    return save(fig, out, "S2_annotation_effects")


# --------------------------------------------------------------- F3 structures
def structures(d, pdb_in, out):
    """4AKE chain A with B-factor replaced by conservation / RSA (no new metric)."""
    from Bio.PDB import PDBIO, PDBParser

    n_struct = len({r.id[1] for r in
                    PDBParser(QUIET=True).get_structure("x", str(pdb_in)).get_residues()})
    n_exc = n_struct - len(d)

    cons_min = float(d.cons.min())
    cmap = {int(r.resnum): 100.0 * (float(r.cons) - cons_min) / (0.0 - cons_min)
            for _, r in d.iterrows()}
    rmap = {int(r.resnum): 100.0 * float(r.rsa) for _, r in d.iterrows()}
    written = []
    for tag, vals, note in (
        ("conservation", cmap,
         f"B = 100*(cons - {cons_min:.5f})/(0 - {cons_min:.5f}); 100 = invariant"),
        ("rsa", rmap, "B = 100 * RSA (4AKE chain A, Tien 2013 MaxASA)"),
    ):
        st = PDBParser(QUIET=True).get_structure("x", str(pdb_in))
        n_set = n_sent = 0
        for res in st.get_residues():
            v = vals.get(res.id[1], SENTINEL)
            n_set += v != SENTINEL
            n_sent += v == SENTINEL
            for at in res:
                at.set_bfactor(v)
        p = out / f"F3_4AKE_chainA_{tag}.pdb"
        io = PDBIO()
        io.set_structure(st)
        io.save(str(p))
        head = [f"REMARK  99 B-FACTOR COLUMN REPLACED: {tag.upper()}",
                f"REMARK  99 {note}",
                f"REMARK  99 {n_sent} residues excluded by the gap rule carry "
                f"B = {SENTINEL:.2f} (sentinel, select with b < 0)",
                f"REMARK  99 {n_set} residues carry values; source "
                f"results/tables/goal6_residue_table.tsv",
                "REMARK  99 Visualisation only; no new structural metric computed."]
        p.write_text("\n".join(head) + "\n" + p.read_text())
        written.append(p)

    ce = sorted(d.loc[d.conserved_exposed, "resnum"].astype(int))
    inv = sorted(d.loc[d.cons == 0, "resnum"].astype(int))
    ce_s, inv_s = "+".join(map(str, ce)), "+".join(map(str, inv))
    sel = out / "F3_selections.txt"
    sel.write_text(
        "# Selections for the F3 structure panels (PyMOL syntax; chain A).\n"
        "# Both panels must use the same explicit scale: the two files have different\n"
        "# data ranges (conservation 0-100, RSA 0-81.8), so an unbounded spectrum would\n"
        "# silently put them on different scales.\n"
        f"# conserved & exposed (n = {len(ce)})\n"
        f"select conserved_exposed, chain A and resi {ce_s}\n"
        f"# invariant sites, rate = 0 (n = {len(inv)})\n"
        f"select invariant, chain A and resi {inv_s}\n"
        "# gap-rule exclusions carry a negative B-factor\n"
        "select excluded, chain A and b < -0.5\n"
        "spectrum b, white_blue, polymer and not excluded, minimum=0, maximum=100\n"
        "color grey70, excluded\n")
    written.append(sel)

    # Bin edges in B-factor units, from the data's own conservation quartiles.
    # The top bin is the pre-registered "highly conserved" set (score >= -0.1650).
    import numpy as _np
    qc = [float(d.cons.quantile(q)) for q in (0.25, 0.50, 0.75)]
    bq = [100.0 * (c - cons_min) / (0.0 - cons_min) for c in qc]
    nb = [int((d.cons >= qc[2]).sum()),
          int(((d.cons >= qc[1]) & (d.cons < qc[2])).sum()),
          int(((d.cons >= qc[0]) & (d.cons < qc[1])).sum()),
          int((d.cons < qc[0]).sum())]
    nr = [int((d.rsa_class == c).sum()) for c in CLASS_ORDER]
    cbin = ["+".join(str(int(r)) for r in d.loc[m, "resnum"]) for m in (
        d.cons < qc[0], (d.cons >= qc[0]) & (d.cons < qc[1]),
        (d.cons >= qc[1]) & (d.cons < qc[2]), d.cons >= qc[2])]
    rbin = ["+".join(str(int(r)) for r in d.loc[d.rsa_class == c, "resnum"])
            for c in CLASS_ORDER]
    dbin = ["+".join(str(int(r)) for r in d.loc[d.domain == k, "resnum"])
            for k in DOM_ORDER]
    pml = out / "F3_render.pml"
    pml.write_text(f"""\
# F3_render.pml \u2014 renders the two Figure 3 panels at a shared orientation and scale.
# Generated by scripts/goal9_figures.py - edit the view block, not the values.\n# NB: PyMOL splits on ';' even inside a comment, so comments here carry none.
#
#   headless:     pymol -cq F3_render.pml
#   interactive:  pymol F3_render.pml      (then re-orient and run: @F3_render.pml)
#
# Open-source PyMOL, in its OWN environment \u2014 never the locked analysis env:
#   micromamba create -p .conda/pymol -c conda-forge pymol-open-source
#   .tools/bin/micromamba run -p .conda/pymol pymol -cq figures/F3_render.pml

cd figures
load F3_4AKE_chainA_conservation.pdb, domains
load F3_4AKE_chainA_conservation.pdb, conservation
load F3_4AKE_chainA_rsa.pdb, rsa

# ---- presentation
hide everything
show cartoon
bg_color white
set ray_opaque_background, 1
set ray_shadows, 0
set antialias, 2
set cartoon_side_chain_helper, 1
set cartoon_transparency, 0
set specular, 0.2

# ---- selections (residue numbers are read from the analysis table)
select conserved_exposed, resi {ce_s}
select invariant, resi {inv_s}
# gap-rule residues carry the sentinel B = {SENTINEL:.2f}
select excluded, b < -0.5

# ---- colour.
# Discrete bins, not a continuous ramp: conservation B-values are strongly
# left-skewed, so an even ramp renders almost the whole chain one colour.
# The bins are the project's own categories, so the panels read against
# Figures 1 and 2 directly.
#
# Residue lists, not B-factor thresholds: the PDB B-factor field holds only two
# decimals, and two residues (G80, D147, conservation -0.16499) round onto the
# -0.16500 level, so a threshold on b would put them in the wrong bin.
# conservation quartiles of the analysed residues:
#   most conserved  (pre-registered top quartile, score >= {qc[2]:.4f}) n = {nb[0]}
#   score >= {qc[1]:.4f}                                                n = {nb[1]}
#   score >= {qc[0]:.4f}                                                n = {nb[2]}
#   least conserved                                                     n = {nb[3]}
# panel (a) is the orientation key: domain architecture, same palette as Figures 1-2
set_color dom_core, [0.231, 0.431, 0.647]
set_color dom_nmp,  [0.878, 0.506, 0.078]
set_color dom_lid,  [0.482, 0.196, 0.580]
color dom_core, domains and resi {dbin[0]}
color dom_nmp,  domains and resi {dbin[1]}
color dom_lid,  domains and resi {dbin[2]}

set_color cons1, [0.937, 0.953, 1.000]
set_color cons2, [0.741, 0.843, 0.906]
set_color cons3, [0.420, 0.682, 0.839]
set_color cons4, [0.129, 0.443, 0.710]
color cons1, conservation and resi {cbin[0]}
color cons2, conservation and resi {cbin[1]}
color cons3, conservation and resi {cbin[2]}
color cons4, conservation and resi {cbin[3]}

# pre-registered RSA classes, as classified in the analysis table
#   buried  < 10   n = {nr[0]}
#   partial 10-25  n = {nr[1]}
#   exposed > 25   n = {nr[2]}
set_color rsa1, [0.996, 0.902, 0.863]
set_color rsa2, [0.988, 0.573, 0.447]
set_color rsa3, [0.796, 0.094, 0.114]
color rsa1, rsa and resi {rbin[0]}
color rsa2, rsa and resi {rbin[1]}
color rsa3, rsa and resi {rbin[2]}

# gap-rule exclusions last, so they are never coloured by a bin
color grey70, excluded

# Continuous alternative, if you prefer a ramp (replace the blocks above):
#   spectrum b, white_blue,      conservation and polymer and not excluded, minimum=0, maximum=100
#   spectrum b, white_firebrick, rsa          and polymer and not excluded, minimum=0, maximum=100
show sticks, conserved_exposed and sidechain
color black, conserved_exposed and sidechain and elem C

# ---- one orientation for both panels, so they can be read side by side.
# To use your own view: orient by hand, run `get_view`, paste the 18 numbers here.
orient polymer
zoom polymer, 3

# ---- render
disable all
enable domains
ray 1800, 1800
png F3a_domains.png, dpi=300

disable all
enable conservation
ray 1800, 1800
png F3b_conservation.png, dpi=300

disable all
enable rsa
ray 1800, 1800
png F3c_rsa.png, dpi=300

enable conservation

# ---- self-check: residue counts per bin must match the analysis table
python
from pymol import cmd
for lab, sel, want in [
        ("conservation bin 4 (most conserved)",
         "conservation and name CA and resi {cbin[3]}", {nb[0]}),
        ("conservation bin 1 (least conserved)",
         "conservation and name CA and resi {cbin[0]}", {nb[3]}),
        ("RSA buried",  "rsa and name CA and resi {rbin[0]}", {nr[0]}),
        ("RSA exposed", "rsa and name CA and resi {rbin[2]}", {nr[2]}),
        ("gap-rule excluded", "conservation and name CA and b < -0.5", {n_exc})]:
    got = cmd.count_atoms(sel)
    print("CHECK  %-38s n = %3d  expected %3d  %s"
          % (lab, got, want, "ok" if got == want else "MISMATCH"))
python end

print "wrote F3a_domains.png, F3b_conservation.png, F3c_rsa.png"
print "now re-run scripts/goal9_figures.py to compose figures/F3_structures.png"
""")
    written.append(pml)
    written.append(sel)
    return written


# --------------------------------------------------------------- F3 composite
def compose_f3(d, ce, out):
    """Tile the three PyMOL renders into Figure 3, with the keys they need.

    Skipped (with a message) when the renders are absent: they require PyMOL,
    which is deliberately not in the analysis environment. Run
    `pymol -cq figures/F3_render.pml` first, then re-run this script.
    """
    import matplotlib.image as mpimg

    panels = [("F3a_domains.png", "Domain architecture"),
              ("F3b_conservation.png", "Conservation"),
              ("F3c_rsa.png", "Solvent accessibility")]
    paths = [out / f for f, _ in panels]
    if not all(p.exists() for p in paths):
        print("  [skip] F3_structures.png - run `pymol -cq figures/F3_render.pml` first")
        return []

    imgs = [mpimg.imread(p) for p in paths]
    # One crop box for all three: identical geometry, so the panels stay registered.
    ink = np.zeros(imgs[0].shape[:2], bool)
    for im in imgs:
        ink |= (im[..., :3] < 0.97).any(-1)
    ys, xs = np.where(ink)
    pad = 12
    y0, y1 = max(ys.min() - pad, 0), min(ys.max() + pad, ink.shape[0])
    x0, x1 = max(xs.min() - pad, 0), min(xs.max() + pad, ink.shape[1])

    qc = [float(d.cons.quantile(q)) for q in (0.25, 0.50, 0.75)]
    nb = [int((d.cons >= qc[2]).sum()),
          int(((d.cons >= qc[1]) & (d.cons < qc[2])).sum()),
          int(((d.cons >= qc[0]) & (d.cons < qc[1])).sum()),
          int((d.cons < qc[0]).sum())]
    CONS_C = ["#EFF3FF", "#BDD7E7", "#6BAED6", "#2171B5"]
    RSA_C = ["#FEE6DC", "#FC9272", "#CB181D"]
    keys = [
        [(DOM[k], f"{k} ({int((d.domain == k).sum())})") for k in DOM_ORDER],
        [(CONS_C[0], f"least conserved ({nb[3]})"), (CONS_C[1], f"({nb[2]})"),
         (CONS_C[2], f"({nb[1]})"), (CONS_C[3], f"most conserved ({nb[0]})")],
        [(RSA_C[0], f"buried, RSA < {BURIED:.2f} ({int((d.rsa_class == 'buried').sum())})"),
         (RSA_C[1], f"partial ({int((d.rsa_class == 'partial').sum())})"),
         (RSA_C[2], f"exposed, RSA > {EXPOSED:.2f} "
                    f"({int((d.rsa_class == 'exposed').sum())})")]]

    fig, axes = plt.subplots(1, 3, figsize=(6.8, 3.1))
    for ax, im, (_, title), key, letter in zip(axes, imgs, panels, keys, "abc"):
        ax.imshow(im[y0:y1, x0:x1])
        ax.set_axis_off()
        ax.set_title(title, fontsize=8, loc="center", pad=3)
        ax.text(-0.02, 1.03, letter, transform=ax.transAxes, fontsize=10,
                fontweight="bold", va="bottom", ha="left")
        handles = [Patch(facecolor=c, edgecolor="#777777", linewidth=0.4, label=l)
                   for c, l in key]
        ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.01),
                  fontsize=6, handlelength=0.9, handleheight=0.9, labelspacing=0.3,
                  borderpad=0.1, ncol=1 if len(key) < 4 else 2, columnspacing=0.8)
    fig.subplots_adjust(wspace=0.02, bottom=0.17, top=0.88)
    fig.text(0.5, 0.012,
             f"All panels: 4AKE chain A, identical orientation.  Black sticks mark "
             f"the {len(ce)} conserved-and-exposed residues;  grey = the "
             f"{int(214 - len(d))} residues excluded by the gap rule.",
             ha="center", fontsize=6.5, color="#555555")
    p = out / "F3_structures.png"
    fig.savefig(p)
    fig.savefig(out / "F3_structures.pdf", metadata={"CreationDate": None})
    plt.close(fig)
    return [p, out / "F3_structures.pdf"]


# --------------------------------------------------------------- captions
def meta(root):
    """Method details for the captions, parsed from the compiled results docs.

    Parsed rather than typed so a caption cannot drift from the run it describes;
    a missing field is a hard failure, not a silently wrong caption.
    """
    cons = (root / "results/03_conservation.md").read_text()
    aln = (root / "results/02_alignments_and_gap_rule.md").read_text()
    rsa = (root / "results/04_solvent_accessibility.md").read_text()
    hyp = (root / "results/07_hypothesis_tests.md").read_text()
    g6 = (root / "scripts/goal6_analysis.py").read_text()
    m = {}
    m["iqtree"] = re.search(r"IQ-TREE ([\d.]+)", cons).group(1)
    m["model"] = re.search(r"model used\*\* \| \*\*(.+?)\*\*", cons).group(1)
    m["seqs"], m["sites"] = re.search(r"Sequences × sites \| (\d+) × (\d+)", cons).groups()
    m["mafft"] = re.search(r"MAFFT strategy fixed to ([\w-]+)", aln).group(1)
    m["freesasa"] = re.search(r"FreeSASA ([\d.]+)", rsa).group(1)
    m["probe"] = re.search(r"probe ([\d.]+) Å", rsa).group(1)
    m["hc_cut"] = re.search(r"top quartile, score ≥ (-?[\d.]+)", hyp).group(1)
    m["n_h1"], m["n_h2"] = re.search(r"H1 = (\d+) tests, H2 = (\d+) tests", hyp).groups()
    m["nboot"], m["nperm"] = re.search(r"NBOOT, NPERM = \d+, (\d+), (\d+)", g6).groups()
    assert all(m.values()), "caption metadata incomplete"
    return m


WORD = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six", 7: "seven",
        8: "eight", 9: "nine", 10: "ten"}


def wrap(s):
    """Normalise typography, then fill. Manuscript conventions: true minus signs,
    thousands separators, no numeral opening a sentence."""
    import textwrap
    s = " ".join(s.split())
    s = re.sub(r"(?<=[\s(\u2265=])-(?=[.\d])", "\u2212", s)   # ASCII hyphen -> minus
    return textwrap.fill(s, 88)


HEAD = ("<!-- Generated by scripts/goal9_figures.py. Every value is read from "
        "results/tables/*.tsv\n     and results/*.md; do not edit by hand \u2014 re-run "
        "the script instead. -->\n\n")


def captions(d, ce, exc, h1, h2, sens, root, out):
    m = meta(root)
    n = len(d)
    exc_list = ", ".join(f"{r.aa}{r.resnum}" for _, r in exc.iterrows())
    doms = {k: int((d.domain == k).sum()) for k in DOM_ORDER}
    sp = h1[h1.test == "Spearman rho"].set_index("domain")
    mw = h1[h1.test.str.startswith("Mann-Whitney")].set_index("domain")
    cls = {c: int((d.rsa_class == c).sum()) for c in CLASS_ORDER}
    _qc = [float(d.cons.quantile(q)) for q in (0.25, 0.50, 0.75)]
    nb = [int((d.cons >= _qc[2]).sum())]

    def ci(row, col="ci"):
        lo, hi = parse_ci(row[col])
        return f"{lo:.3f} to {hi:.3f}"

    cons_def = (
        f"conservation, defined as the negative of the empirical-Bayes posterior mean "
        f"site rate estimated by IQ-TREE {m['iqtree']} under {m['model']} from "
        f"{m['seqs']} bacterial adenylate kinase orthologues aligned with MAFFT "
        f"{m['mafft']} ({m['sites']} alignment columns), so that higher values denote "
        f"stronger conservation and 0 denotes an invariant site")
    rsa_def = (
        f"relative solvent accessibility (RSA) computed with FreeSASA {m['freesasa']} "
        f"(Lee\u2013Richards, {m['probe']} \u00c5 probe) on the isolated chain A of PDB "
        f"4AKE (open, apo; ligands and waters removed) and expressed as a fraction of "
        f"the Tien et al. (2013) theoretical maximum accessibility")
    gap_note = (
        f"{WORD[len(exc)].capitalize()} reference residues ({exc_list}) were removed by "
        f"the pre-registered "
        f"gap rule (alignment column gap fraction > 0.5) and are not included")
    assoc = ("All estimates are associations; conservation alone is not evidence of "
             "function and no causal interpretation is implied.")

    texts = {}

    texts["F1_rsa_vs_conservation"] = wrap(f"""
**Figure 1. Evolutionary conservation decreases as relative solvent accessibility
increases across the {n} analysed residues of *Escherichia coli* adenylate kinase.**
Each point is one reference residue of *E. coli* K-12 adenylate kinase (UniProt
P69441), plotted by {rsa_def}, against {cons_def}. Point colour denotes structural
domain (CORE, n = {doms['CORE']}; NMP, n = {doms['NMP']}; LID, n = {doms['LID']}).
Vertical dashed lines mark the pre-registered RSA class boundaries (buried < {BURIED:.2f},
exposed > {EXPOSED:.2f}); the horizontal dotted line marks the
{int((d.cons == 0).sum())} invariant sites. Open rings mark the {len(ce)} residues
meeting the pre-registered conserved-and-exposed criterion (conservation in the top
quartile, score \u2265 {m['hc_cut']}, together with RSA > {EXPOSED:.2f}), of which
{int(ce.functional.sum())} carry an independent functional annotation; the three most
accessible of these are labelled. Marginal histograms show the univariate
distributions. Spearman's rank correlation is
\u03c1 = {sp.loc['all'].estimate:.3f} (95% bootstrap CI {ci(sp.loc['all'])};
Benjamini\u2013Hochberg {qtxt(sp.loc['all'].q)}
within a family of {m['n_h1']} tests; n = {int(sp.loc['all'].n)}), from
{thou(m['nboot'])} bootstrap resamples. {gap_note}. {assoc}
""")

    texts["F2_domain_burial"] = wrap(f"""
**Figure 2. Buried residues are more conserved than exposed residues within the CORE
and LID domains, with the NMP domain under-powered.** Conservation (defined as in
Figure 1) for every residue of each structural domain, stratified by the
pre-registered RSA class (buried < {BURIED:.2f}, partially exposed {BURIED:.2f}\u2013{EXPOSED:.2f},
exposed > {EXPOSED:.2f}; RSA as in Figure 1). Points are jittered horizontally for
visibility and the horizontal bar marks the class median; counts are given beneath each
class. Brackets report Cliff's \u03b4 for the buried versus exposed comparison with its
95% bootstrap CI and Benjamini\u2013Hochberg-adjusted q value (Mann\u2013Whitney U test,
family of {m['n_h1']} tests): CORE \u03b4 = {mw.loc['CORE'].estimate:.3f}
({ci(mw.loc['CORE'])}), NMP \u03b4 = {mw.loc['NMP'].estimate:.3f} ({ci(mw.loc['NMP'])}),
LID \u03b4 = {mw.loc['LID'].estimate:.3f} ({ci(mw.loc['LID'])}). Positive \u03b4 indicates
greater conservation among buried residues. The NMP comparison rests on
{WORD[int(mw.loc['NMP'].n.split('/')[0])]} buried residues and does not reach the conventional
q < 0.05 threshold (q = {mw.loc['NMP'].q}); it is reported as inconclusive rather than
null. Partially exposed residues are plotted as open symbols and are not part of the
buried versus exposed test. {gap_note}. {assoc}
""")

    texts["F3_structures"] = wrap(f"""
**Figure 3. Conservation and solvent accessibility mapped onto the structure of
*Escherichia coli* adenylate kinase.** Cartoon representation of chain A of PDB 4AKE
(open, apo conformation), in one orientation across all three panels. (a) Domain
architecture, coloured as in Figures 1 and 2 (CORE, NMP, LID), provided as an
orientation key. (b) Conservation and (c) relative solvent accessibility, both as
defined in Figure 1, each binned into the categories used in the statistical analysis:
conservation by quartile of the analysed residues, with the top bin the pre-registered
highly conserved set (n = {nb[0]}); RSA by the pre-registered classes (buried < {BURIED:.2f},
partial, exposed > {EXPOSED:.2f}). Discrete bins rather than a continuous ramp because
the conservation values are strongly left-skewed, and residue lists rather than
B-factor thresholds because the PDB B-factor field carries only two decimals. Black
sticks mark the side chains of the {len(ce)} residues meeting the conserved-and-exposed
criterion. The {WORD[len(exc)]} residues removed by the pre-registered gap rule
({exc_list}) are grey in every panel. Underlying values are supplied as coordinate
files with conservation and RSA written into the B-factor column
(`F3_4AKE_chainA_conservation.pdb`, `F3_4AKE_chainA_rsa.pdb`); the structure is used
only to display values computed elsewhere, and no structural metric beyond solvent
accessibility was derived from the coordinates. {assoc}
""")

    srange = f"{sens.rho.max():.3f} to {sens.rho.min():.3f}"
    nvar = sorted(set(int(x) for x in sens.n))
    texts["F4_sensitivity"] = wrap(f"""
**Figure 4. The conservation\u2013accessibility association is reproduced under every
pre-registered alternative analysis.** Spearman's \u03c1 between conservation and RSA
(as defined in Figure 1) re-estimated under each of the {len(sens)} sensitivity analyses
specified in the analysis plan, spanning the conservation metric, the substitution
model, the multiple sequence alignment, the redundancy filter, the structural state and
MaxASA reference used for RSA, the RSA class boundaries, the definition of high
conservation, the gap-exclusion threshold, and exclusion of the functionally annotated
residues. Points are the point estimates and horizontal lines the 95% bootstrap CIs
({thou(m['nboot'])} resamples); the shaded band is the 95% CI of the primary analysis
(\u03c1 = {sp.loc['all'].estimate:.3f}, {ci(sp.loc['all'])}). Estimates range from
{srange} and no interval includes zero. Analyses that alter the residue set report their
own n ({', '.join(str(x) for x in nvar)}); all others use the primary n =
{int(sp.loc['all'].n)}. These are unadjusted robustness checks and are deliberately not
part of either multiplicity-corrected test family. {assoc}
""")

    texts["S1_per_residue_track"] = wrap(f"""
**Supplementary Figure S1. Conservation and solvent accessibility along the adenylate
kinase sequence.** Per-residue conservation (upper panel) and RSA (lower panel), both as
defined in Figure 1, for the {n} analysed residues of *E. coli* K-12 adenylate kinase
(UniProt P69441), with bars coloured by structural domain and the domain architecture
shown beneath (CORE: 1\u201329, 60\u2013121, 160\u2013185, 191\u2013214; NMP: 30\u201359;
LID: 122\u2013159). The dashed line in the lower panel marks the exposed threshold
(RSA > {EXPOSED:.2f}). Triangles mark the {len(ce)} conserved-and-exposed residues.
The hatched band covers the {WORD[len(exc)]} residues removed by the pre-registered gap rule
({exc_list}), which are excluded from all statistics. {assoc}
""")

    h2i = h2.set_index("family")
    dyn = h2i.loc["dynamics"]
    texts["S2_annotation_effects"] = wrap(f"""
**Supplementary Figure S2. Residues carrying functional annotation are more conserved
than the remainder; residues in the mobile domains are not.** Cliff's \u03b4 comparing
conservation (as defined in Figure 1) between annotated and unannotated residues, for
each testable annotation family, with 95% bootstrap CIs and Benjamini\u2013Hochberg-adjusted
q values from a permutation test on \u03b4 ({thou(m['nperm'])} permutations; family of
{m['n_h2']} tests). Positive \u03b4 indicates greater conservation among annotated
residues, and the number of annotated residues is given beside each family label.
The mobile-domain row (NMP plus LID; the conformational-transition set of the annotation
table) is a contrast of domain location rather than a test of residue-level dynamic
behaviour, and it overlaps the per-domain analyses in
Figure 2; its estimate is \u03b4 = {dyn.cliffs_delta:.3f} ({ci(dyn)}, {qtxt(dyn.q)}).
Annotation is drawn from UniProt and the primary literature and is independent of the
conservation estimates. {gap_note}. {assoc}
""")

    prov = {
        "F1_rsa_vs_conservation": ["goal6_residue_table.tsv", "goal6_conserved_exposed.tsv",
                                   "goal6_h1.tsv"],
        "F2_domain_burial": ["goal6_residue_table.tsv", "goal6_h1.tsv"],
        "F3_structures": ["goal6_residue_table.tsv", "goal6_excluded_residues.tsv"],
        "F4_sensitivity": ["goal8_sensitivity_summary.tsv", "goal6_h1.tsv"],
        "S1_per_residue_track": ["goal6_residue_table.tsv", "goal6_excluded_residues.tsv"],
        "S2_annotation_effects": ["goal6_h2_comparison.tsv"],
    }
    written = []
    for stem, body in texts.items():
        p = out / f"{stem}.caption.md"
        p.write_text(HEAD + body + "\n\n---\n\n*Not part of the caption \u2014 source data: "
                     + ", ".join(f"`results/tables/{t}`" for t in prov[stem])
                     + ". Status: provisional pending independent review (D9).*\n")
        written.append(p)
    return written


def readme(out, figs):
    lines = ["# Figures", "",
             "Generated by `scripts/goal9_figures.py` from the frozen tables in",
             "`results/tables/`. No statistic is recomputed here. Each figure has a",
             "paper-ready caption in the matching `*.caption.md` file.", "",
             "| Figure | Files | Caption |", "| --- | --- | --- |"]
    for stem, desc in figs:
        if stem == "F3_structures":
            files = ("`F3_structures.png`, `F3_structures.pdf`, "
                     "`F3_4AKE_chainA_conservation.pdb`, `F3_4AKE_chainA_rsa.pdb`, "
                     "`F3_render.pml`, `F3_selections.txt`")
        else:
            files = f"`{stem}.png`, `{stem}.pdf`"
        lines.append(f"| {desc[0]} | {files} | `{stem}.caption.md` |")
    lines += ["", "Figure 3 is composed from three PyMOL renders. PyMOL is deliberately",
              "not in the analysis environment, so regenerate it in two steps:",
              "`pymol -cq figures/F3_render.pml`, then re-run this script to tile the",
              "panels and add the keys. The coordinate files carry conservation and RSA",
              "in the B-factor column for independent inspection.", "",
              "All outputs are provisional pending independent review (D9)."]
    p = out / "README.md"
    p.write_text("\n".join(lines) + "\n")
    return p


# ----------------------------------------------------- manuscript caption sync
CAPTION_FOOTER = "\n---\n"


def caption_text(p):
    """One caption file as it should read in the thesis.

    Drops the generator comment and the "not part of the caption" source-data
    footer, then flattens to a single line so it can sit inside a Markdown image
    alt text. Both assertions are failures, not warnings: a caption that lost its
    bold label, or that contains a square bracket, would silently produce a
    malformed figure rather than an error.
    """
    t = re.sub(r"<!--.*?-->", "", p.read_text(encoding="utf-8"), flags=re.S)
    t = t.split(CAPTION_FOOTER)[0]
    # wrap() splits hyphenated compounds across lines, so a hyphen at a line end
    # is a broken word, not a space: "pre-\nspecified" must rejoin as
    # "pre-specified", never "pre- specified". Do this before collapsing space.
    t = re.sub(r"-\n[ \t]*", "-", t)
    t = re.sub(r"\s+", " ", t).strip()
    assert t.startswith("**"), f"{p.name}: caption does not open with its bold label"
    assert "[" not in t and "]" not in t, (
        f"{p.name}: a square bracket would terminate the image alt text")
    return t


def sync_manuscript(out, man):
    """Put the authored captions into the thesis, verbatim.

    Pandoc's implicit_figures turns the alt text of a standalone image into the
    LaTeX \\caption{}, so the alt text is what reaches the page and the List of
    Figures. Writing it from the caption files here is what stops the manuscript
    drifting from the run that produced the figures: re-running this script
    updates both. The pass is idempotent and rewrites nothing else in the file.

    Skipped, not failed, when there is no manuscript directory — the provenance
    workflow runs this script against a staging mirror that holds only the
    result tables.
    """
    if not man.is_dir():
        print(f"# manuscript sync skipped: no {man}")
        return []
    caps = {p.name[: -len(".caption.md")]: caption_text(p)
            for p in sorted(out.glob("*.caption.md"))}
    if not caps:
        print("# manuscript sync skipped: no caption files")
        return []
    changed, embedded = [], set()
    for md in sorted(man.glob("*.md")):
        before = md.read_text(encoding="utf-8")
        after = before
        for stem, cap in caps.items():
            pat = re.compile(r"!\[[^\]]*\]\(([^)]*" + re.escape(stem) + r"\.png)\)")
            if not pat.search(after):
                continue
            embedded.add(stem)
            after = pat.sub(lambda m: f"![{cap}]({m.group(1)})", after)
        if after != before:
            md.write_text(after, encoding="utf-8")
            changed.append(md)
    for stem in sorted(set(caps) - embedded):
        print(f"# caption written but figure not embedded in the manuscript: {stem}")
    return changed


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=str(Path(__file__).resolve().parent.parent))
    ap.add_argument("--outdir", default=None)
    ap.add_argument("--manuscript", default=None,
                    help="thesis directory to sync captions into "
                         "(default: ROOT/manuscript when it exists)")
    ap.add_argument("--no-manuscript", action="store_true",
                    help="render figures and captions only; leave the thesis untouched")
    a = ap.parse_args()
    root = Path(a.root).resolve()
    tab = root / "results/tables"
    out = Path(a.outdir).resolve() if a.outdir else root / "figures"
    out.mkdir(parents=True, exist_ok=True)
    style()

    d = tsv(tab / "goal6_residue_table.tsv")
    ce = tsv(tab / "goal6_conserved_exposed.tsv")
    exc = tsv(tab / "goal6_excluded_residues.tsv")
    h1 = tsv(tab / "goal6_h1.tsv")
    h2 = tsv(tab / "goal6_h2_comparison.tsv")
    sens = tsv(tab / "goal8_sensitivity_summary.tsv")
    assert len(d) == 209 and d.cons.notna().all(), "residue table is not the 209-row v2 set"
    assert not set(d.resnum) & set(exc.resnum), "excluded residues leaked into the plotted set"

    made = [fig1(d, ce, h1, out), fig2(d, h1, out), fig4(sens, h1, out),
            figS1(d, exc, out), figS2(h2, out)]
    made += structures(d, root / "data/processed/v2/rsa/work/"
                             "open_4AKE_chainA_nolig_altloc.pdb", out)
    made += compose_f3(d, ce, out)
    made += captions(d, ce, exc, h1, h2, sens, root, out)
    made.append(readme(out, [
        ("F1_rsa_vs_conservation", ("Figure 1 \u2014 conservation vs RSA",)),
        ("F2_domain_burial", ("Figure 2 \u2014 conservation by RSA class within domain",)),
        ("F3_structures", ("Figure 3 \u2014 conservation and RSA on the structure",)),
        ("F4_sensitivity", ("Figure 4 \u2014 sensitivity analyses",)),
        ("S1_per_residue_track", ("Figure S1 \u2014 per-residue sequence track",)),
        ("S2_annotation_effects", ("Figure S2 \u2014 annotation families",)),
    ]))
    for p in made:
        print(p.relative_to(out.parent if out.parent != root else root))

    if not a.no_manuscript:
        man = Path(a.manuscript).resolve() if a.manuscript else root / "manuscript"
        for p in sync_manuscript(out, man):
            try:
                print(f"{p.relative_to(root)} (captions synced)")
            except ValueError:
                print(f"{p} (captions synced)")


if __name__ == "__main__":
    main()
