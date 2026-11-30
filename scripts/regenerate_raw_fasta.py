#!/usr/bin/env python3
"""Regenerate a correct raw FASTA from a raw UniProt TSV (no network).

Fixes duplicated-sequence output; writes each record exactly once, wrapped at
60 chars. Authoritative source for lengths is the TSV 'Length'/'Sequence'.

Usage: python scripts/regenerate_raw_fasta.py TSV_IN FASTA_OUT
"""
import csv
import sys

def main() -> int:
    tsv_in, fasta_out = sys.argv[1], sys.argv[2]
    n = 0
    with open(tsv_in, newline="") as fh, open(fasta_out, "w") as out:
        for r in csv.DictReader(fh, delimiter="\t"):
            acc = (r.get("Entry") or r.get("accession") or "").strip()
            name = (r.get("Entry Name") or r.get("id") or acc).strip()
            org = (r.get("Organism") or r.get("organism_name") or "").strip()
            seq = (r.get("Sequence") or r.get("sequence") or "").strip().upper()
            if not acc or not seq:
                continue
            out.write(f">{acc}|{name}|{org}\n")
            for i in range(0, len(seq), 60):
                out.write(seq[i : i + 60] + "\n")
            n += 1
    print(f"wrote {n} records -> {fasta_out}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
