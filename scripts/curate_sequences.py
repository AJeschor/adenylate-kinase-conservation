#!/usr/bin/env python3
"""Stage B1: Retrieve candidate bacterial ADK sequences from UniProtKB.

Queries the UniProt REST API for reviewed (Swiss-Prot) bacterial adenylate
kinase sequences and writes a TSV + FASTA to data/raw/, plus a dataset
manifest row to manifests/.

This is a read-only data-acquisition step. No computation beyond retrieval
and light parsing is performed here.

Usage:
    python scripts/curate_sequences.py [--size N] [--out data/raw]
"""

import argparse
import hashlib
import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib import request, parse
from urllib.error import URLError, HTTPError

UNIPROT_BASE = "https://rest.uniprot.org/uniprotkb/search"

# Query per Stage B protocol (D2): Bacteria + reviewed + adenylate kinase.
# tax_id 2 = Bacteria. reviewed:true = Swiss-Prot only.
DEFAULT_QUERY = (
    '(taxonomy_id:2) AND (reviewed:true) '
    'AND (protein_name:"adenylate kinase" OR gene:adk)'
)

FIELDS = (
    "accession,id,protein_name,gene_names,organism_name,organism_id,"
    "length,sequence,cc_function,ft_domain,xref_pfam,xref_interpro"
)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _get(url: str):
    req = request.Request(url, headers={"User-Agent": "adk-conservation-plan/1.0"})
    try:
        with request.urlopen(req, timeout=120) as resp:
            if resp.status != 200:
                raise RuntimeError(f"UniProt returned HTTP {resp.status}")
            return resp.read().decode("utf-8"), dict(resp.headers)
    except HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")[:500]
        raise RuntimeError(f"UniProt HTTP error {e.code}: {body}") from e
    except URLError as e:
        raise RuntimeError(f"UniProt URL error: {e}") from e


def query_uniprot(query: str, size: int, fields: str):
    """Retrieve ALL results, following UniProt's `Link: <...>; rel="next"` cursor pagination.

    `size` is the page size (UniProt maximum 500). Returns (records, total, release).
    Raises if the number of records differs from UniProt's `x-total-results`.
    (Before 2026-11-29 this function fetched a single page, which truncated the
    695-entry result set to 500; see reports/reviews/analysis-decisions-2026-11-29.md.)
    """
    params = {"query": query, "format": "tsv", "fields": fields, "size": str(size)}
    url = UNIPROT_BASE + "?" + parse.urlencode(params)
    header, records, total, release, pages = None, [], None, None, 0
    while url:
        print(f"Querying UniProt: {url}")
        text, hdrs = _get(url)
        h = {k.lower(): v for k, v in hdrs.items()}
        total = int(h.get("x-total-results", "-1")) if total is None else total
        release = release or h.get("x-uniprot-release")
        lines = text.rstrip("\n").split("\n")
        if header is None:
            header = lines[0].split("\t")
        elif lines[0].split("\t") != header:
            raise RuntimeError("TSV header changed between pages")
        for line in lines[1:]:
            parts = line.split("\t")
            if len(parts) != len(header):
                raise RuntimeError(f"malformed TSV line on page {pages + 1}: {line[:80]}")
            records.append(dict(zip(header, parts)))
        pages += 1
        m = re.search(r'<([^>]+)>;\s*rel="next"', h.get("link", ""))
        url = m.group(1) if m else None
    if total != len(records):
        raise RuntimeError(f"retrieved {len(records)} records but UniProt reports {total}")
    print(f"Retrieved {len(records)} records in {pages} page(s); x-total-results={total}; release={release}")
    return records, total, release


def write_tsv(records: list[dict], path: Path) -> None:
    if not records:
        path.write_text("")
        return
    header = list(records[0].keys())
    with open(path, "w") as f:
        f.write("\t".join(header) + "\n")
        for r in records:
            f.write("\t".join(r.get(k, "") for k in header) + "\n")


def write_fasta(records: list[dict], path: Path) -> None:
    # NOTE: UniProt TSV returns display column names (Entry, Entry Name,
    # Organism), not the API field names (accession, id, organism_name).
    # Map explicitly so headers are not "unknown".
    def pick(r: dict, *names: str) -> str:
        for n in names:
            v = r.get(n)
            if v not in (None, ""):
                return v
        return ""

    with open(path, "w") as f:
        for r in records:
            acc = pick(r, "accession", "Entry")
            name = pick(r, "id", "Entry Name") or acc
            org = pick(r, "organism_name", "Organism")
            seq = pick(r, "sequence", "Sequence")
            header = f">{acc}|{name}|{org}"
            f.write(header + "\n")
            # wrap sequence at 60 chars (written exactly once)
            for i in range(0, len(seq), 60):
                f.write(seq[i : i + 60] + "\n")


def append_manifest_row(manifest_path: Path, row: dict) -> None:
    manifest_path.parent.mkdir(parents=True, exist_ok=True)
    exists = manifest_path.exists()
    with open(manifest_path, "a") as f:
        if not exists:
            f.write("# dataset manifest (append-only)\n")
        f.write(json.dumps(row, sort_keys=True) + "\n")


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--size", type=int, default=500, help="page size (UniProt max 500); all pages are fetched")
    ap.add_argument("--dataset-id", default="DS-001", help="manifest dataset ID for this retrieval")
    ap.add_argument("--out", default="data/raw", help="output directory")
    ap.add_argument("--manifest", default="manifests/datasets.tsv", help="manifest path")
    args = ap.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    records, total, release = query_uniprot(DEFAULT_QUERY, args.size, FIELDS)

    if not records:
        print("No records retrieved; nothing written.", file=sys.stderr)
        return 1

    ts = datetime.now(timezone.utc).strftime("%Y%m%d-%H%M%S")
    tsv_path = out_dir / f"uniprot_bacterial_adk_reviewed_{ts}.tsv"
    fasta_path = out_dir / f"uniprot_bacterial_adk_reviewed_{ts}.fasta"

    write_tsv(records, tsv_path)
    write_fasta(records, fasta_path)

    tsv_hash = sha256_file(tsv_path)
    fasta_hash = sha256_file(fasta_path)

    print(f"Wrote TSV: {tsv_path} (sha256={tsv_hash})")
    print(f"Wrote FASTA: {fasta_path} (sha256={fasta_hash})")

    # Length distribution pilot (inform D2 length rule & D3 clustering)
    lengths = [int(r.get("length", 0) or 0) for r in records if r.get("length")]
    if lengths:
        print(
            f"Length pilot: n={len(lengths)} min={min(lengths)} "
            f"max={max(lengths)} median={sorted(lengths)[len(lengths)//2]}"
        )

    manifest_row = {
        "dataset_id": args.dataset_id,
        "dataset_type": "raw",
        "source_database": "UniProtKB",
        "source_url": UNIPROT_BASE,
        "query": DEFAULT_QUERY,
        "accession_count": len(records),
        "retrieved_date": datetime.now(timezone.utc).isoformat(),
        "tsv_file": str(tsv_path),
        "tsv_sha256": tsv_hash,
        "fasta_file": str(fasta_path),
        "fasta_sha256": fasta_hash,
        "taxon_scope": "Bacteria (tax_id:2)",
        "reviewed_status": "reviewed (Swiss-Prot)",
        "filters_applied": "reviewed:true; bacteria; adenylate kinase name/gene",
        "notes": f"Stage B1 retrieval; all pages (x-total-results={total}); UniProt release {release}",
        "uniprot_release": release, "total_results": total,
    }
    append_manifest_row(Path(args.manifest), manifest_row)
    print(f"Appended manifest row to {args.manifest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
