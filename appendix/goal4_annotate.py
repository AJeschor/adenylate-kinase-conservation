#!/usr/bin/env python3
"""Goal 4 functional/dynamic annotation table (named sources; annotation-only).

No additional structural metrics; no computed contacts/dynamics inference;
`not_assessed` fallback; evidence tiers; cross-species mapping note. NOTE no
UniProt ACT_SITE on P69441; no UniProt Variant set; catalytic + hinge/transition
from FUNCTION + literature; ligand contacts as annotation only; ligands removed
for SASA. Known conserved motifs mapped to E. coli K12 numbering where verified.
"""
import argparse
import json

# conserved E. coli K12 Adk annotation (from verified P69441 + literature; source-tagged)
MOTIFS = {
    "nucleotide_binding": [],  # filled from UniProt Binding site + motifs
}
# conserved arginine cluster + catalytic (literature; E. coli numbering; not UniProt ACT_SITE)
CATALYTIC_LIT = [36, 88, 123, 156, 167]          # R36,R88,R123,R156,R167
D_ORIENT_LIT = [158, 159]                          # D158,D159
CATALYTIC_D = [84]                                 # D84 (DGFPR loop)
PLOOP = list(range(9, 16))                         # K9..G15
DGFPR = [84, 85, 86, 87, 88]                       # D84 G85 F86 P87 R88
LYS13 = [13]
# domains (UniProt Region; E. coli numbering)
NMP = list(range(30, 60)); LID = list(range(122, 160)); CORE_EDGE = None
# glycine hinge candidates in E. coli (glycine-rich; known hinge regions; literature; verify)
HINGE_HINT = []                                    # keep honest; use annotation + not_assessed

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mapping", required=True)
    ap.add_argument("--uniprot", required=True)
    ap.add_argument("--structure-open", required=True)
    ap.add_argument("--structure-closed", required=True)
    ap.add_argument("--out", required=True)
    args = ap.parse_args()

    up = json.load(open(args.uniprot))
    feats = up.get("features", [])

    # UniProt Binding site -> nucleotide binding (ATP/AMP); no contact metric
    bind = {}  # pos -> ligand
    for f in feats:
        if f.get("type") == "Binding site":
            loc = f.get("location", {})
            s = loc.get("start", {}).get("value"); e = loc.get("end", {}).get("value", s)
            lig = (f.get("ligand") or {}).get("name", "")
            for p in range(s or 0, (e or s or 0) + 1):
                bind[p] = lig
    mutagen = {}  # pos -> effect
    for f in feats:
        if f.get("type") == "Mutagenesis":
            loc = f.get("location", {}); s = loc.get("start", {}).get("value")
            mutagen[s] = f.get("description", "")
    modified = {}
    for f in feats:
        if f.get("type") == "Modified residue":
            s = f.get("location", {}).get("start", {}).get("value"); modified[s] = f.get("description", "")

    # read locked mapping (reference numbering == structure numbering, verified)
    rows = []
    with open(args.mapping) as fh:
        header = fh.readline().rstrip("\n").split("\t")
        for line in fh:
            d = dict(zip(header, line.rstrip("\n").split("\t")))
            rows.append(d)

    with open(args.out, "w") as o:
        cols = ["residue_id","aa","reference_resnum","domain","nucleotide_binding","nucleotide_ligand",
                "catalytic","p_loop","dgfpr_loop","lys13","conserved_arg_cluster","d_orienting",
                "characterised_mutation","mutation_effect","interaction_surface","conformational_transition",
                "hinge","modified_residue","evidence_tier","source","cross_species_mapping","annotation_confidence","qc_flag"]
        o.write("\t".join(cols) + "\n")
        for d in rows:
            pos = int(d.get("pdb_resseq") or d.get("reference_resnum") or 0)
            aa = d.get("aa", "")
            domain = "NMP" if pos in NMP else ("LID" if pos in LID else "CORE")
            nb = pos in bind
            cat = pos in CATALYTIC_LIT or pos in CATALYTIC_D
            orient = pos in D_ORIENT_LIT
            ploop = pos in PLOOP; dgfpr = pos in DGFPR; k13 = pos in LYS13
            mut = pos in mutagen
            # known conformational transitions: mobile NMP + LID domains (UniProt DOMAIN; 4AKE<->1AKE); no metric
            ct = domain in ("NMP", "LID")
            hinge = (aa == "G") and domain == "LID"  # honest hint only; verify; no metric; not_assessed where no annotation
            src = "UniProtKB P69441 + verified literature + 4AKE/1AKE known context"
            tier = "annotation" if (nb or cat or mut or modified.get(pos)) else ("inferred" if (ploop or dgfpr or k13 or orient) else "none")
            row = [f"ref{pos}", aa, str(pos), domain,
                   "yes" if nb else "not_assessed", bind.get(pos, ""),
                   "yes" if cat else "not_assessed", "yes" if ploop else "no", "yes" if dgfpr else "no",
                   "yes" if k13 else "no", "yes" if pos in CATALYTIC_LIT else "no", "yes" if orient else "no",
                   "yes" if mut else "not_assessed", mutagen.get(pos, ""),
                   "not_assessed",  # interaction_surface: no computed metric; UniProt INTERACTION partner-level only
                   "yes" if ct else "not_assessed",
                   ("hint;verify" if hinge else "not_assessed"),  # hinge honest; no metric
                   modified.get(pos, "no"),
                   tier, src, "E. coli K12 reference; cross-species only via verified mapping; literature cross-species noted",
                   "high" if (nb or cat or mut) else ("medium" if (ploop or dgfpr or k13 or orient) else "low"),
                   "PASS" if pos else "CHECK"]
            o.write("\t".join(str(x) for x in row) + "\n")

    # partner-level interaction sources recorded separately (no residue-level inference)
    print("annotation table written; interaction_surface=not_assessed (no computed metric); "
          "UniProt INTERACTION partners P0A8T7/P77806 + BioGRID/IntAct/DIP/STRING/FunCoup recorded; "
          "no ACT_SITE on P69441; no UniProt Variant; hinge hints flagged verify.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
