#!/usr/bin/env python3
"""Ensure a reference accession is present in a non-redundant FASTA set.

CD-HIT-90% clusters by sequence identity; a reference (e.g., P69441 for
structure mapping) may fall inside a cluster without being the representative.
This documented, deterministic post-step appends the reference sequence if it
is not already present, so the analysis alignment can place reference residues
in explicit columns. No re-clustering; no metric added.

Usage: python scripts/ensure_reference.py NR90.fasta CURATED.fasta OUT.fasta [REF=P69441]
"""
import hashlib
import sys

def read_fasta(path):
    recs, name, seq = [], None, []
    with open(path) as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith(">"):
                if name is not None:
                    recs.append((name, "".join(seq)))
                name, seq = line[1:], []
            else:
                seq.append(line.strip())
    if name is not None:
        recs.append((name, "".join(seq)))
    return recs

def acc(header):
    return header.split("|")[0].split()[0]

def sha256_file(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    nr90, curated, out = sys.argv[1], sys.argv[2], sys.argv[3]
    ref = sys.argv[4] if len(sys.argv) > 4 else "P69441"
    reps = read_fasta(nr90)
    if any(acc(h) == ref for h, _ in reps):
        print(f"{ref} already present; no change")
        reps_out = reps
        added = False
    else:
        src = next(((h, s) for h, s in read_fasta(curated) if acc(h) == ref), None)
        if src is None:
            print(f"ERROR: {ref} not found in curated pool", file=sys.stderr)
            return 1
        reps_out = reps + [src]
        added = True
        print(f"{ref} not a cluster representative in {nr90}; appended from curated pool")
    with open(out, "w") as o:
        for h, s in reps_out:
            o.write(f">{h}\n")
            for i in range(0, len(s), 60):
                o.write(s[i : i + 60] + "\n")
    print(f"nr_in={len(reps)} out={len(reps_out)} added={added}")
    print(f"out sha256={sha256_file(out)}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
