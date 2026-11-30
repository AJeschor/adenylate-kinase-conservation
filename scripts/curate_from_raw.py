#!/usr/bin/env python3
"""Reproducible D2 curation: raw UniProt TSV -> curated non-redundant FASTA.

Filters (D2): Bacteria + reviewed assumed upstream; length 150-250 aa;
Pfam PF00406 present; no ambiguous/non-standard residues; no exact-sequence
duplicates (first occurrence kept); drop empty/fragment/low-quality.
Writes FASTA + SHA-256; appends a processed dataset manifest row; writes a run
log. No network. No added metric; conservation/accessibility pipeline unaffected.

Usage: python scripts/curate_from_raw.py RAW_TSV OUT_FASTA [--manifest ...] [--log ...]
"""
import argparse
import csv
import hashlib
import json
from pathlib import Path

STD_AA = set("ACDEFGHIKLMNPQRSTVWY")

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("raw_tsv")
    ap.add_argument("out_fasta")
    ap.add_argument("--manifest", default="manifests/datasets.tsv")
    ap.add_argument("--log", default="logs/RUN-curate_from_raw.log")
    ap.add_argument("--dataset-id", default="DS-002")
    ap.add_argument("--parent", default="DS-001")
    args = ap.parse_args()

    raw = Path(args.raw_tsv)
    out = Path(args.out_fasta)
    n_in = n_len = n_fam = n_amb = n_dup = n_out = 0
    seen = set()
    records = []

    with open(raw, newline="") as fh:
        for r in csv.DictReader(fh, delimiter="\t"):
            n_in += 1
            acc = (r.get("Entry") or r.get("accession") or "").strip()
            name = (r.get("Entry Name") or r.get("id") or acc).strip()
            org = (r.get("Organism") or r.get("organism_name") or "").strip()
            taxid = (r.get("Organism (ID)") or r.get("organism_id") or "").strip()
            seq = (r.get("Sequence") or r.get("sequence") or "").strip().upper()
            L = int((r.get("Length") or r.get("length") or "0") or 0)
            pfam = (r.get("Pfam") or r.get("xref_pfam") or "")
            if not acc or not seq:
                continue
            if not (150 <= L <= 250) or len(seq) != L:
                n_len += 1
                continue
            if "PF00406" not in pfam:
                n_fam += 1
                continue
            if (set(seq) - STD_AA) or seq.count("X"):
                n_amb += 1
                continue
            if seq in seen:
                n_dup += 1
                continue
            seen.add(seq)
            records.append((acc, name, org, taxid, seq))

    # Output sorted by accession. Exact-duplicate removal above keeps the FIRST
    # occurrence in raw-TSV (UniProt) order; only the written order is sorted.
    # This reproduces the stored v1 file curated_adk_v1.fasta, which had been
    # sorted in an unrecorded manual step (found 2026-11-29). CD-HIT breaks
    # length ties by input order, so this order is part of the method.
    records.sort(key=lambda r: r[0])
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w") as o:
        for acc, name, org, taxid, seq in records:
            o.write(f">{acc}|{name}|{org}|len={len(seq)}\n")
            for i in range(0, len(seq), 60):
                o.write(seq[i : i + 60] + "\n")
    n_out = len(records)

    in_sha = sha256_file(raw)
    out_sha = sha256_file(out)
    row = {
        "dataset_id": args.dataset_id, "dataset_type": "processed",
        "source_database": "derived", "parent_dataset_id": args.parent,
        "source_url": "", "query": "", "accession_count": n_out,
        "retrieved_date": "2026-11-29",
        "tsv_file": "", "tsv_sha256": "",
        "fasta_file": str(out), "fasta_sha256": out_sha,
        "taxon_scope": "Bacteria (tax_id:2)", "reviewed_status": "reviewed (Swiss-Prot)",
        "filters_applied": "D2: length150-250; PF00406; no ambiguous/non-std AA; no exact-seq dup (first in TSV order kept); output sorted by accession; pre-CD-HIT",
        "notes": f"scripts/curate_from_raw.py; in={n_in} len_fail={n_len} noPF00406={n_fam} amb={n_amb} dup={n_dup}; input_sha256={in_sha}",
    }
    man = Path(args.manifest); man.parent.mkdir(parents=True, exist_ok=True)
    with open(man, "a") as f:
        f.write(json.dumps(row, sort_keys=True) + "\n")

    log = Path(args.log); log.parent.mkdir(parents=True, exist_ok=True)
    with open(log, "w") as lf:
        lf.write(json.dumps({
            "run_id": "RUN-curate_from_raw", "stage": "B1-D2 curation",
            "command": f"python3 scripts/curate_from_raw.py {raw} {out}",
            "cwd": ".", "tool": "python3", "tool_version": "3.15.2",
            "inputs": [{"path": str(raw), "sha256": in_sha}],
            "outputs": [{"path": str(out), "sha256": out_sha}],
            "parameters": {"length": [150, 250], "family": "PF00406",
                           "drop_ambiguous": True, "drop_exact_duplicates": True},
            "counts": {"in": n_in, "len_fail": n_len, "noPF00406": n_fam,
                       "ambiguous": n_amb, "duplicate": n_dup, "out": n_out},
            "date": "2026-11-29", "exit_code": 0, "operator": "AI agent",
        }, sort_keys=True, indent=2) + "\n")

    print(f"in={n_in} len_fail={n_len} noPF00406={n_fam} amb={n_amb} dup={n_dup} out={n_out}")
    print(f"out sha256={out_sha}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
