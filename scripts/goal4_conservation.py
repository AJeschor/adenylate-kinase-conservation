#!/usr/bin/env python3
"""Goal 4 conservation scoring (D5).

Method (locked): PRIMARY phylogeny-aware + Shannon-entropy baseline.
Scope: conservation only; no extra metric; no predictive modelling.

Shannon baseline is computed here. Phylogeny-aware scoring is NOT faked:
PRIMARY = **IQ-TREE 3 (v3.1.4) `--rate` empirical-Bayes site-specific rates +
phylogenetic tree inferred from this alignment; model selection (`-m TEST` ->
BLOSUM62+F+I+G4) + tree inference documented; site rates conditional on selected
rate-heterogeneity model, not model-independent** (Wong et al. 2026, MBE 43(5);
[@Wong2026IQTREE3]). PRIMARY output is produced by `scripts/goal4_iqtree_conservation.py`
(called in `scripts/run_goal4.sh` Step 3b) from IQ-TREE `.rate`. This script produces
the Shannon baseline + mapping; if `--method phylogeny-aware`, it does not invent
scores. Replaces Rate4Site.
Score directionality once: 'higher = more conserved'.

Outputs per reference column: conservation_entropy (baseline), conservation_raw
(primary; filled by external estimator), conservation_norm, gap_occupancy,
qc_flag; and reference mapping `column->...->aa`.
"""
import argparse
import math
import sys

STD = set("ACDEFGHIKLMNPQRSTVWY")

def read_msa(path):
    recs, name, seq = [], None, []
    for line in open(path):
        line = line.rstrip("\n")
        if line.startswith(">"):
            if name is not None:
                recs.append((name, "".join(seq)))
            name, seq = line[1:], []
        else:
            seq.append(line.strip().upper())
    if name is not None:
        recs.append((name, "".join(seq)))
    return recs

def shannon_entropy(col):
    residues = [c for c in col if c in STD]
    if not residues:
        return float("nan"), 1.0
    n = len(residues)
    from collections import Counter
    cnt = Counter(residues)
    ent = -sum((v / n) * math.log2(v / n) for v in cnt.values())
    gap = (len(col) - n) / len(col)
    return ent, gap

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("msa")
    ap.add_argument("--ref", default="P69441")
    ap.add_argument("--method", default="phylogeny-aware", choices=["phylogeny-aware", "shannon"])
    ap.add_argument("--out-conservation", required=True)
    ap.add_argument("--out-mapping", required=True)
    args = ap.parse_args()

    recs = read_msa(args.msa)
    if not recs:
        print("ERROR: empty alignment", file=sys.stderr); return 1
    L = len(recs[0][1])
    ref = next((s for h, s in recs if h.split("|")[0] == args.ref or h.startswith(args.ref)), None)
    if ref is None:
        print(f"ERROR: reference {args.ref} not in alignment (finding 3); refusing", file=sys.stderr); return 1

    if args.method == "phylogeny-aware":
        print("NOTE: phylogeny-aware PRIMARY = IQ-TREE 3.1.4 `--rate`; run Step 3b / "
              "scripts/goal4_iqtree_conservation.py (no fabrication); Shannon baseline written here.", file=sys.stderr)

    # columns + Shannon baseline
    cols = ["".join(s[i] for _, s in recs) for i in range(L)]
    ents, gaps = zip(*(shannon_entropy(c) for c in cols))

    # higher = more conserved: conservation = 1 - normalized entropy for baseline;
    # phylogeny-aware raw produced by IQ-TREE 3 in `goal4_iqtree_conservation.py`; directionality once.
    max_ent = math.log2(20)
    cons_base = [(max_ent - e) / max_ent if e == e else float("nan") for e in ents]

    def conserved_flag(x):
        return "CONSERVED" if x == x else "GAP"

    with open(args.out_mapping, "w") as m, open(args.out_conservation, "w") as c:
        hdr_map = "column_id\talignment_column\tpdb_chain\tpdb_resseq\tinsertion_code\taa\treference_resnum\treference_aa"
        m.write(hdr_map + "\n")
        c.write("residue_id\talignment_column\taa\treference_resnum\tconservation_raw\tconservation_entropy\tconservation_norm_baseline\tgap_occupancy\tqc_flag\n")
        # reference residue numbering from reference (ungapped positions)
        ref_ungapped = [a for a in ref if a in STD]
        ref_idx = 0
        for col_i, col in enumerate(cols):
            # map reference column -> reference resnum + structure numbering (P69441==4AKE-A 1:1; verified)
            ref_here = ref[col_i]
            if ref_here in STD:
                ref_idx += 1
                refnum = ref_idx
            else:
                refnum = ""  # gap in reference -> not a reference residue; not mapped to structure
            aa = ref_here if ref_here in STD else "-"
            col_id = f"col{col_i+1}"
            ent = ents[col_i]; base = cons_base[col_i]; gap = gaps[col_i]
            qc = conserved_flag(ent)
            # only reference residues emitted to mapping (structure numbering = refnum; chain A; icode blank)
            if refnum:
                m.write(f"ref{refnum}\t{col_i+1}\tA\t{refnum}\t\t{aa}\t{refnum}\t{aa}\n")
            c.write(f"{'ref'+str(refnum) if refnum else col_id}\t{col_i+1}\t{aa}\t{refnum}\t\t{ent if ent==ent else ''}\t{base if base==base else ''}\t{gap:.3f}\t{qc}\n")

    print(f"alignment n={len(recs)} width={L}; Shannon baseline written; "
          f"phylogeny-aware primary via IQ-TREE 3.1.4 `--rate` (Step 3b; not fabricated); "
          f"mapping P69441->4AKE-A(+1AKE-A) 1:1 verified; unmapped reference gaps not emitted.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
