#!/usr/bin/env python3
"""Goal 5 / Goal 7 QC: cross-check FreeSASA residue SASA against DSSP (mkdssp) ACC.

QC only. This is NOT an additional structural metric and is not used in any
hypothesis test. It checks that the primary RSA values (FreeSASA, isolated
chain A, ligands removed) are not an artefact of one SASA implementation.

Like-for-like comparison: DSSP is run on the SAME prepared chain-A,
ligand-free files used for FreeSASA (data/processed/goal5_work/*_chainA_nolig_altloc.pdb).
Both SASA values are normalised with the same Tien et al. 2013 theoretical
MaxASA and the same pre-registered classes (buried <0.10; partial 0.10-0.25;
exposed >0.25), imported from scripts/goal5_rsa.py.

Optional context (also QC only): if DSSP output for the full asymmetric unit
is given (--dssp-*-au), chain A ACC in the AU is compared with isolated chain A
ACC. This lists residues whose accessibility depends on the chain/assembly
choice (crystal contacts with chain B), which bears on the open chain/assembly
decision.

Agreement is reported descriptively; no pass/fail criterion is pre-registered.
Outputs: a per-residue TSV and a JSON summary.
"""
import argparse
import csv
import json
import sys

from scipy.stats import pearsonr, spearmanr

from goal5_rsa import TIEN2013_MAXASA, classify  # same MaxASA + class rule as primary RSA

CLASSES = ("buried", "partially_exposed", "exposed")


def read_dssp(path, chain="A"):
    """Classic DSSP format -> {resnum: (aa, acc)} for one chain (break lines skipped)."""
    out, started = {}, False
    for line in open(path):
        if line.startswith("  #  RESIDUE"):
            started = True
            continue
        if not started or len(line) < 38 or line[13] == "!":
            continue
        if line[11] != chain or line[10] != " ":   # chain; skip insertion codes (none expected)
            continue
        out[int(line[5:10])] = (line[13], float(line[34:38]))
    return out


def read_freesasa(path, pdb_id):
    out = {}
    with open(path) as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            if r["pdb_id"] == pdb_id:
                out[int(r["residue_id"].split(":")[2])] = (r["aa"], float(r["sasa"]))
    return out


def kappa(a, b):
    n = len(a)
    po = sum(x == y for x, y in zip(a, b)) / n
    pe = sum((a.count(c) / n) * (b.count(c) / n) for c in CLASSES)
    return (po - pe) / (1 - pe) if pe < 1 else float("nan")


def compare(pdb_id, fs, ds, ds_au=None, rsa_flag=0.10, au_flag=10.0):
    rows, problems = [], []
    for num in sorted(set(fs) | set(ds)):
        if num not in fs or num not in ds:
            problems.append(f"{pdb_id}:{num} missing in {'DSSP' if num in fs else 'FreeSASA'}")
            continue
        (aa_f, s_f), (aa_d, s_d) = fs[num], ds[num]
        if aa_f != aa_d:
            problems.append(f"{pdb_id}:{num} residue mismatch {aa_f}/{aa_d}")
        mx = TIEN2013_MAXASA[aa_f]
        r_f, r_d = s_f / mx, s_d / mx
        row = dict(residue_id=f"{pdb_id}:A:{num}", aa=aa_f, sasa_freesasa=round(s_f, 3),
                   acc_dssp=s_d, rsa_freesasa=round(r_f, 4), rsa_dssp=round(r_d, 4),
                   rsa_diff=round(r_f - r_d, 4), class_freesasa=classify(r_f),
                   class_dssp=classify(r_d))
        row["class_agree"] = "yes" if row["class_freesasa"] == row["class_dssp"] else "no"
        row["flag"] = ";".join(x for x in (
            "class_disagree" if row["class_agree"] == "no" else "",
            f"abs_rsa_diff>{rsa_flag}" if abs(r_f - r_d) > rsa_flag else "") if x)
        if ds_au is not None and num in ds_au:
            row["acc_dssp_au"] = ds_au[num][1]
            row["au_minus_isolated"] = ds_au[num][1] - s_d
            if s_d - ds_au[num][1] >= au_flag:
                row["flag"] = ";".join(x for x in (row["flag"], "crystal_contact_in_AU") if x)
        rows.append(row)

    f = [r["sasa_freesasa"] for r in rows]; d = [r["acc_dssp"] for r in rows]
    cf = [r["class_freesasa"] for r in rows]; cd = [r["class_dssp"] for r in rows]
    diffs = sorted(abs(r["rsa_diff"]) for r in rows)
    summ = dict(
        structure=pdb_id, n=len(rows),
        spearman_rho_sasa=round(spearmanr(f, d).statistic, 4),
        pearson_r_sasa=round(pearsonr(f, d).statistic, 4),
        median_abs_rsa_diff=round(diffs[len(diffs) // 2], 4),
        max_abs_rsa_diff=round(diffs[-1], 4),
        mean_rsa_diff_freesasa_minus_dssp=round(sum(r["rsa_diff"] for r in rows) / len(rows), 4),
        class_agreement=round(sum(x == y for x, y in zip(cf, cd)) / len(rows), 4),
        cohen_kappa=round(kappa(cf, cd), 4),
        class_counts_freesasa={c: cf.count(c) for c in CLASSES},
        class_counts_dssp={c: cd.count(c) for c in CLASSES},
        class_disagreements=[r["residue_id"] for r in rows if r["class_agree"] == "no"],
        abs_rsa_diff_over_flag=[r["residue_id"] for r in rows if abs(r["rsa_diff"]) > rsa_flag],
        problems=problems,
    )
    if ds_au is not None:
        hit = [r["residue_id"] for r in rows if "crystal_contact_in_AU" in r["flag"]]
        summ["au_context"] = dict(
            note=f"chain A residues whose DSSP ACC drops by >= {au_flag} A^2 when chain B "
                 "(full asymmetric unit) is present; QC context for the chain/assembly decision",
            n=len(hit), residues=hit,
            buried_class_changes=sum(1 for r in rows if "acc_dssp_au" in r and
                                     classify(r["acc_dssp_au"] / TIEN2013_MAXASA[r["aa"]]) != r["class_dssp"]))
    return rows, summ


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--rsa", required=True, help="data/processed/rsa_per_state.tsv (FreeSASA)")
    ap.add_argument("--dssp-open", required=True); ap.add_argument("--dssp-closed", required=True)
    ap.add_argument("--dssp-open-au"); ap.add_argument("--dssp-closed-au")
    ap.add_argument("--out-tsv", required=True); ap.add_argument("--out-json", required=True)
    ap.add_argument("--rsa-flag", type=float, default=0.10, help="flag |RSA_FreeSASA - RSA_DSSP| above this")
    ap.add_argument("--au-flag", type=float, default=10.0, help="flag AU-vs-isolated ACC drops >= this (A^2)")
    a = ap.parse_args()

    allrows, summaries = [], []
    for pdb, dsf, dsau in (("4AKE", a.dssp_open, a.dssp_open_au), ("1AKE", a.dssp_closed, a.dssp_closed_au)):
        rows, s = compare(pdb, read_freesasa(a.rsa, pdb), read_dssp(dsf),
                          read_dssp(dsau) if dsau else None, a.rsa_flag, a.au_flag)
        allrows += rows; summaries.append(s)

    cols = ["residue_id", "aa", "sasa_freesasa", "acc_dssp", "rsa_freesasa", "rsa_dssp", "rsa_diff",
            "class_freesasa", "class_dssp", "class_agree", "acc_dssp_au", "au_minus_isolated", "flag"]
    with open(a.out_tsv, "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols, delimiter="\t", extrasaction="ignore", restval="")
        w.writeheader(); w.writerows(allrows)
    meta = dict(purpose="QC cross-check FreeSASA vs DSSP; not an analysis variable",
                maxasa="Tien2013 theoretical (from scripts/goal5_rsa.py)",
                classes="buried <0.10; partially_exposed 0.10-0.25; exposed >0.25",
                acceptance_criteria="none pre-registered; descriptive",
                rsa_flag=a.rsa_flag, au_flag=a.au_flag, structures=summaries)
    with open(a.out_json, "w") as fh:
        json.dump(meta, fh, indent=2)
    for s in summaries:
        print(f"{s['structure']}: n={s['n']} rho={s['spearman_rho_sasa']} r={s['pearson_r_sasa']} "
              f"median|dRSA|={s['median_abs_rsa_diff']} class_agree={s['class_agreement']} "
              f"kappa={s['cohen_kappa']} disagreements={len(s['class_disagreements'])} "
              f"problems={len(s['problems'])}" +
              (f" AU-contact residues={s['au_context']['n']}" if 'au_context' in s else ""))
    return 1 if any(s["problems"] for s in summaries) else 0


if __name__ == "__main__":
    sys.exit(main())
