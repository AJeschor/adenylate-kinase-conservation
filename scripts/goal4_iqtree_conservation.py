#!/usr/bin/env python3
"""Goal 4 PRIMARY phylogeny-aware conservation via IQ-TREE 3 (D5 resolved).

IQ-TREE v3.1.4 `--rate` writes empirical-Bayes site-specific rates to `.rate`
(a phylogenetic tree is inferred from the MSA; site rate=1 baseline, >1 faster/
less conserved, <1 slower/more conserved). No fabrication.

Conservation directionality ONCE: **higher = more conserved.**
- `site_rate_raw`   : IQ-TREE raw rate preserved.
- `conservation_raw`: preserved raw site rate (as produced).
- `conservation_score`: higher=more conserved = **negated rate (−rate)** (decision c,
  2026-11-29). Finite for every site; invariant sites (rate 0) get the maximum, 0.
  Replaces 1/rate, which was undefined at rate 0 and dropped the most conserved sites.
- `conservation_norm`: min-max of conservation_score over reference residues.
- Shannon-entropy baseline retained separately (conservation_entropy).
Merged with locked `residue_mapping.tsv` (P69441==4AKE-A==1AKE-A; unmapped/gaps
excluded; no modeling). No additional structural metric; no predictive modelling.

CITATION: Wong et al. (2026), IQ-TREE 3, Molecular Biology and Evolution 43(5);
[@Wong2026IQTREE3].
CAVEAT: site-rate estimation is CONDITIONAL on the selected rate-heterogeneity
model; model selection (`-m TEST` -> BLOSUM62+F+I+G4) + tree inference (tree
from this MSA; `-n 0` fixed for rate estimation) are documented + justified;
scores are NOT model-independent measurements. Replaces Rate4Site.
"""
import argparse
import math
import sys

# Pre-registered gap/occupancy exclusion rule (approved 2026-11-29;
# reports/reviews/gap-occupancy-rule.md): a reference residue is excluded from
# the primary statistical analysis when its alignment column's gap fraction
# (non-standard/gap characters / all sequences) exceeds this value.
# Sensitivity analyses: 0.3 and 0.2. Excluded residues are retained in tables.
GAP_EXCLUSION_THRESHOLD = 0.5
GAP_SENSITIVITY_THRESHOLDS = (0.3, 0.2)


def gap_excluded(gap, threshold=GAP_EXCLUSION_THRESHOLD):
    """True if gap fraction exceeds the threshold; None if gap fraction unknown."""
    if gap is None or gap != gap:
        return None
    return gap > threshold

def parse_rate(path):
    """Parse IQ-TREE .rate -> {site_1based: rate}."""
    rates = {}
    for line in open(path):
        line = line.strip()
        if not line or line.startswith("#") or line.lower().startswith("site"):
            continue
        parts = line.split()
        if len(parts) < 2:
            continue
        try:
            site = int(parts[0]); rate = float(parts[1])
        except ValueError:
            continue
        rates[site] = rate
    return rates

def read_mapping(path):
    rows = []
    with open(path) as fh:
        hdr = fh.readline().rstrip("\n").split("\t")
        for line in fh:
            rows.append(dict(zip(hdr, line.rstrip("\n").split("\t"))))
    return rows

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rate-file", required=True, help="IQ-TREE .rate output")
    ap.add_argument("--mapping", required=True, help="residue_mapping.tsv (locked)")
    ap.add_argument("--conservation-in", default=None, help="existing conservation_mapped.tsv for Shannon merge")
    ap.add_argument("--out", required=True)
    ap.add_argument("--gap-threshold", type=float, default=GAP_EXCLUSION_THRESHOLD)
    args = ap.parse_args()

    rates = parse_rate(args.rate_file)
    if not rates:
        print("ERROR: no site rates parsed; refusing (no fabrication)", file=sys.stderr); return 1
    mapping = read_mapping(args.mapping)

    # Shannon baseline keyed by alignment_column
    shannon = {}
    gapocc = {}
    if args.conservation_in:
        with open(args.conservation_in) as fh:
            h = fh.readline().rstrip("\n").split("\t")
            for line in fh:
                d = dict(zip(h, line.rstrip("\n").split("\t")))
                try:
                    shannon[int(d["alignment_column"])] = float(d.get("conservation_entropy") or "nan")
                    gapocc[int(d["alignment_column"])] = float(d.get("gap_occupancy") or "nan")
                except (ValueError, KeyError):
                    pass

    rows = []
    for m in mapping:
        col = int(m["alignment_column"]); resnum = m["pdb_resseq"]; aa = m["aa"]
        rate = rates.get(col)
        score = -rate if rate is not None else float("nan")   # decision c: −rate
        rows.append(dict(residue_id=m.get("column_id", f"ref{resnum}"), alignment_column=col,
                         aa=aa, reference_resnum=resnum, site_rate_raw=rate,
                         conservation_raw=rate, conservation_score=score,
                         conservation_entropy=shannon.get(col, float("nan")),
                         gap_occupancy=gapocc.get(col, float("nan"))))
    scores = [r["conservation_score"] for r in rows if r["conservation_score"] == r["conservation_score"]]
    lo, hi = (min(scores), max(scores)) if scores else (0.0, 1.0)
    span = (hi - lo) or 1.0

    with open(args.out, "w") as o:
        cols = ["residue_id","alignment_column","aa","reference_resnum","site_rate_raw",
                "conservation_raw","conservation_score","conservation_norm","conservation_entropy",
                "gap_occupancy","gap_excluded","qc_flag"]
        o.write("\t".join(cols) + "\n")
        for r in rows:
            sc = r["conservation_score"]
            norm = ((sc - lo) / span) if sc == sc else float("nan")
            gx = gap_excluded(r["gap_occupancy"], args.gap_threshold)
            vals = [r["residue_id"], r["alignment_column"], r["aa"], r["reference_resnum"],
                    r["site_rate_raw"], r["conservation_raw"], sc, norm, r["conservation_entropy"],
                    r["gap_occupancy"], ("" if gx is None else ("yes" if gx else "no")),
                    "PASS" if sc == sc else "NO_RATE"]
            o.write("\t".join("" if (v != v) else str(v) for v in vals) + "\n")

    print(f"IQ-TREE site rates parsed={len(rates)}; reference mapped={len(rows)}; "
          f"higher=more conserved; raw preserved; Shannon baseline merged; no fabrication; stopped before Goal 5; model-dependent (not model-independent).")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
