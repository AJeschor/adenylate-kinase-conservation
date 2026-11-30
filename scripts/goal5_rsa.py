#!/usr/bin/env python3
"""Goal 5 — Solvent accessibility / RSA (Stage D). Stop before Goal 6.

Scope: RSA is the only structural variable; no additional structural metrics;
no docking; no predictive modelling; no modeling.

D4/D6/D10 approved. FreeSASA 2.2.1 [@Mitternacht2016FreeSASA] PRIMARY;
mkdssp/DSSP 4.6.1 [@Kabsch1983DSSP; @Touw2015DSSP] cross-check (NOT added
metric); fixed probe radius 1.4; no modeling; ligands removed for SASA +
original state recorded; chain A; altloc policy (1AKE ARG167 -> altloc A);
missing excluded + QC; no modeling.

RSA = SASA_residue / MaxASA_residue, explicit **Tien et al. 2013 'Theoretical'
MaxASA scale** [@Tien2013Maximum] (DOI 10.1371/journal.pone.0080635; Table 1;
one-letter values verified; source recorded). FreeSASA `relativeTotal` (its own
scale) also output for comparison. RSA range [0,1]; outliers documented;
`rsa_clamped`. Direction defined once. 

Primary = reference-state RSA (4AKE open apo chain A) [@Wong... no; structures];
contextual = 1AKE closed AP5A + DeltaRSA = RSA_open - RSA_closed; DeltaRSA
contextual-only, not predictor, not extra metric, not required for H1.
Buried RSA<0.10; partial 0.10-0.25; exposed >0.25; sensitivity later.
Highly-conserved top quartile (Goal4/D7).
"""
import argparse
import csv
import os
import sys

from goal4_iqtree_conservation import GAP_EXCLUSION_THRESHOLD, gap_excluded  # pre-registered rule

# Tien et al. 2013 'Theoretical' MaxASA (Angstrom^2), one-letter; verified
# (mapmuts MaxASA('Tien2013'); Tien MZ et al. PLoS ONE 8(11):e80635, Table 1).
TIEN2013_MAXASA = {
    "A": 129.0, "R": 274.0, "N": 195.0, "D": 193.0, "C": 167.0,
    "E": 223.0, "Q": 225.0, "G": 104.0, "H": 224.0, "I": 197.0,
    "L": 201.0, "K": 236.0, "M": 224.0, "F": 240.0, "P": 159.0,
    "S": 155.0, "T": 172.0, "W": 285.0, "Y": 263.0, "V": 174.0,
}
MAXASA_SOURCE = "Tien2013 theoretical (Table1); verified mapmuts MaxASA('Tien2013'); PLoS ONE 8(11):e80635; [@Tien2013Maximum]"

THREE_TO_ONE = {
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C", "GLN": "Q",
    "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I", "LEU": "L", "LYS": "K",
    "MET": "M", "PHE": "F", "PRO": "P", "SER": "S", "THR": "T", "TRP": "W",
    "TYR": "Y", "VAL": "V", "MSE": "M", "SEC": "U", "PYL": "O",
}

def classify(rsa):
    if rsa is None:
        return "unknown"
    if rsa < 0.10:
        return "buried"
    if rsa <= 0.25:
        return "partially_exposed"
    return "exposed"

def prep_chainA(src_pdb, out_pdb, chains=("A",)):
    """Protein ATOM records of `chains` (default chain A only; None = all chains of the
    asymmetric unit); remove ligands/waters (HETATM); altloc blank/'A'; no modeling."""
    kept = []
    for line in open(src_pdb):
        if line.startswith("ATOM"):
            if chains is not None and line[21] not in chains:
                continue
            altloc = line[16]
            if altloc not in (" ", "A", ""):
                continue  # altloc: keep first/blank + A; document
            kept.append(line)
    with open(out_pdb, "w") as o:
        o.writelines(kept)
        o.write("END\n")
    return out_pdb

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--struct-open", required=True)   # 4AKE.pdb (reference; open apo)
    ap.add_argument("--struct-closed", required=True) # 1AKE.pdb (contextual; closed AP5A)
    ap.add_argument("--conservation", default=None)   # conservation_mapped_phylo.tsv
    ap.add_argument("--out-rsa", required=True)       # rsa_per_state.tsv
    ap.add_argument("--out-combined", required=True)  # conservation_rsa_combined.tsv
    ap.add_argument("--work", default="data/processed/goal5_work")
    ap.add_argument("--gap-threshold", type=float, default=GAP_EXCLUSION_THRESHOLD)
    ap.add_argument("--annotation", default=None, help="annotation_mapped.tsv; provides the domain column")
    ap.add_argument("--assembly", choices=["chainA", "au"], default="chainA",
                    help="chainA = isolated chain A (primary, decision g); au = full asymmetric unit, chain A reported (sensitivity)")
    args = ap.parse_args()

    import freesasa  # FreeSASA python module (2.2.1); not CLI
    os.makedirs(args.work, exist_ok=True)

    params = freesasa.Parameters()
    try:
        probe = params.probeRadius
    except Exception:
        probe = 1.4

    def rsa_for(pdb, tag):
        suffix = "chainA" if args.assembly == "chainA" else "AU"
        clean = os.path.join(args.work, f"{tag}_{suffix}_nolig_altloc.pdb")
        prep_chainA(pdb, clean, chains=("A",) if args.assembly == "chainA" else None)
        struct = freesasa.Structure(clean)
        result = freesasa.calc(struct, params)
        areas = result.residueAreas()
        per_res = {}
        for chain, residues in areas.items():
            if chain != "A":
                continue   # AU mode: partner chains only occlude; report chain A
            for num, area in residues.items():
                try:
                    resnum = int(num)
                except (ValueError, TypeError):
                    continue  # skip non-integer/icode honestly
                aa1 = THREE_TO_ONE.get(area.residueType.upper(), "X")
                sasa = float(area.total)
                maxasa = TIEN2013_MAXASA.get(aa1)
                rsa = (sasa / maxasa) if maxasa else None
                per_res[resnum] = dict(
                    resnum=resnum, aa=aa1, sasa=sasa, maxasa=maxasa, rsa=rsa,
                    rel_total_freesasa=(float(area.relativeTotal) if area.hasRelativeAreas else None),
                    main_chain=float(area.mainChain), side_chain=float(area.sideChain),
                    polar=float(area.polar), apolar=float(area.apolar),
                )
        return per_res, result.totalArea()

    open_map, tot_open = rsa_for(args.struct_open, "open_4AKE")
    closed_map, tot_closed = rsa_for(args.struct_closed, "closed_1AKE")

    # --- rsa_per_state.tsv ---
    with open(args.out_rsa, "w") as o:
        cols = ["residue_id","aa","pdb_id","conformation","sasa","maxasa","maxasa_source",
                "rsa","rsa_clamped","rel_total_freesasa","main_chain","side_chain","polar","apolar",
                "buried_exposed","ligand_state","qc_flag"]
        o.write("\t".join(cols) + "\n")
        for tag, pdb, conf, lig, m in [("4AKE","4AKE","open","apo",open_map),
                                        ("1AKE","1AKE","closed","holo-AP5A-removed",closed_map)]:
            for num in sorted(m):
                r = m[num]
                rsa = r["rsa"]
                clamped = None
                qc = "PASS"
                if r["aa"] == "X":
                    qc = "NONSTANDARD_RESIDUE"
                elif rsa is None:
                    qc = "NO_MAXASA"
                else:
                    clamped = min(1.0, max(0.0, rsa))
                    if rsa < 0.0 or rsa > 1.0:
                        qc = "RSA_OUT_OF_RANGE_CHECK"
                row = [f"{tag}:A:{num}", r["aa"], pdb, conf,
                       round(r["sasa"], 3), r["maxasa"], MAXASA_SOURCE,
                       ("" if rsa is None else round(rsa, 4)),
                       ("" if clamped is None else round(clamped, 4)),
                       ("" if r["rel_total_freesasa"] is None else round(r["rel_total_freesasa"], 4)),
                       round(r["main_chain"], 3), round(r["side_chain"], 3),
                       round(r["polar"], 3), round(r["apolar"], 3),
                       classify(rsa), lig, qc]
                o.write("\t".join(str(x) for x in row) + "\n")

    # --- conservation_rsa_combined.tsv (reference-state RSA primary; DeltaRSA contextual) ---
    domains = {}
    if args.annotation:
        with open(args.annotation) as fh:
            for r in csv.DictReader(fh, delimiter="\t"):
                domains[int(r["reference_resnum"])] = r["domain"]
    conservation = {}
    if args.conservation and os.path.exists(args.conservation):
        with open(args.conservation) as fh:
            hdr = fh.readline().rstrip("\n").split("\t")
            for line in fh:
                d = dict(zip(hdr, line.rstrip("\n").split("\t")))
                try:
                    conservation[int(d["reference_resnum"])] = d
                except (ValueError, KeyError):
                    pass

    with open(args.out_combined, "w") as o:
        cols = ["residue_id","reference_resnum","aa","conservation_raw","conservation_score","conservation_norm",
                "conservation_entropy","gap_occupancy","gap_excluded",
                "rsa_open","rsa_closed","delta_rsa","buried_exposed_open","domain",
                "maxasa_source","qc_flag","included","exclude_reason"]
        o.write("\t".join(cols) + "\n")
        keys = sorted(set(open_map) | set(closed_map) | set(conservation))
        for num in keys:
            op = open_map.get(num); cl = closed_map.get(num); con = conservation.get(num, {})
            rsa_open = op["rsa"] if op else None
            rsa_closed = cl["rsa"] if cl else None
            delta = (rsa_open - rsa_closed) if (rsa_open is not None and rsa_closed is not None) else None
            aa = (op or cl or {}).get("aa", con.get("aa", ""))
            try:
                gap = float(con.get("gap_occupancy", "nan") or "nan")
            except ValueError:
                gap = float("nan")
            gx = gap_excluded(gap, args.gap_threshold)
            score = con.get("conservation_score", "")
            reasons = []
            if not (op and rsa_open is not None):
                reasons.append("no_RSA")
            if conservation and num not in conservation:
                reasons.append("unmapped")
            elif conservation and score in ("", "nan"):
                # Do NOT silently drop: invariant sites currently lack a score (open D5 decision)
                reasons.append("conservation_score_undefined")
            if gx:
                reasons.append(f"gap_occupancy>{args.gap_threshold}")
            elif conservation and gx is None:
                reasons.append("gap_occupancy_unknown")
            included = not reasons
            exclude_reason = ";".join(reasons)
            row = [f"ref{num}", num, aa,
                   con.get("conservation_raw", ""), con.get("conservation_score", ""), con.get("conservation_norm", ""),
                   con.get("conservation_entropy", ""),
                   ("" if gap != gap else gap), ("" if gx is None else ("yes" if gx else "no")),
                   ("" if rsa_open is None else round(rsa_open, 4)),
                   ("" if rsa_closed is None else round(rsa_closed, 4)),
                   ("" if delta is None else round(delta, 4)),
                   classify(rsa_open), domains.get(num, con.get("domain", "")), MAXASA_SOURCE,
                   ("PASS" if included else "EXCLUDED"), "yes" if included else "no", exclude_reason]
            o.write("\t".join(str(x) for x in row) + "\n")

    print(f"Goal5 RSA: FreeSASA probe={probe}; total SASA open={tot_open:.1f} closed={tot_closed:.1f}; "
          f"n_open={len(open_map)} n_closed={len(closed_map)}; Tien2013 MaxASA explicit; "
          f"RSA=SASA/MaxASA; buried<0.10 partial0.10-0.25 exposed>0.25; "
          f"reference-state 4AKE primary; 1AKE+DeltaRSA contextual; DeltaRSA=RSA_open-RSA_closed; "
          f"no modeling; no extra metric; STOPPED before Goal 6. combined={args.out_combined}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
