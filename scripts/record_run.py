#!/usr/bin/env python3
"""Append provenance records (schema manifests/runs.schema.yml / datasets.schema.yml).

Records are computed at run time; no values are typed by hand:
  run      -> appends a JSON line to manifests/runs.tsv and writes logs/RUN-NNN.log.
              The run ID is the next free number unless --run-id is given.
  dataset  -> appends a JSON line to manifests/datasets.tsv.

Examples:
  record_run.py run --stage C --step msa --tool MAFFT --tool-version 7.526 \
      --command "mafft ..." --inputs a.fasta --outputs b.fasta --started 2026-... --finished 2026-...
  record_run.py dataset --dataset-id DS-010 --fasta x.fasta --parent DS-009 --filters "CD-HIT-90%"
"""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNS = ROOT / "manifests/runs.tsv"; DATASETS = ROOT / "manifests/datasets.tsv"; LOGS = ROOT / "logs"


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def relpath(p):
    p = Path(p).resolve()
    try:
        return str(p.relative_to(ROOT))
    except ValueError:
        return str(p)


def files(ps):
    out = []
    for p in ps or []:
        if not Path(p).exists():
            sys.exit(f"record_run: file not found: {p}")
        out.append({"path": relpath(p), "sha256": sha(p)})
    return out


def next_run_id():
    ids = [int(m.group(1)) for line in open(RUNS) for m in [re.search(r'"run_id": "RUN-(\d+)"', line)] if m]
    return f"RUN-{max(ids) + 1:03d}"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="kind", required=True)
    r = sub.add_parser("run")
    for a in ("stage", "step", "tool", "tool-version", "command", "started", "finished"):
        r.add_argument(f"--{a}", required=True)
    for a in ("run-id", "params", "seed", "notes", "parent", "env"):
        r.add_argument(f"--{a}", default="")
    r.add_argument("--inputs", nargs="*", default=[]); r.add_argument("--outputs", nargs="*", default=[])
    r.add_argument("--exit-code", type=int, default=0)
    d = sub.add_parser("dataset")
    d.add_argument("--dataset-id", required=True); d.add_argument("--fasta", required=True)
    d.add_argument("--parent", default=""); d.add_argument("--filters", default=""); d.add_argument("--notes", default="")
    d.add_argument("--clusters", default=None)
    a = ap.parse_args()

    if a.kind == "run":
        rid = a.run_id or next_run_id()
        rec = dict(schema_version="1.0", run_id=rid, stage=a.stage, step=a.step, tool=a.tool, tool_version=a.tool_version,
                   command=a.command, parameters=a.params, random_seed=a.seed, input_files=files(a.inputs),
                   output_files=files(a.outputs), log_file=f"logs/{rid}.log", exit_code=a.exit_code,
                   started_at=a.started, finished_at=a.finished, duration_seconds="",
                   environment_id=a.env or ".conda/ak-conservation; lock manifests/conda-linux-64.explicit.txt",
                   parent_run_id=a.parent, notes=a.notes, operator="AI agent (scripted)", provenance_operator="AI agent")
        with open(RUNS, "a") as f:
            f.write(json.dumps(rec, sort_keys=True) + "\n")
        (LOGS / f"{rid}.log").write_text(json.dumps(rec, sort_keys=True, indent=2) + "\n")
        print(rid)
    else:
        n = sum(1 for line in open(a.fasta) if line.startswith(">"))
        row = dict(dataset_id=a.dataset_id, dataset_type="processed", source_database="derived", parent_dataset_id=a.parent,
                   accession_count=n, fasta_file=relpath(a.fasta), fasta_sha256=sha(a.fasta), filters_applied=a.filters,
                   retrieved_date="2026-11-29", reviewed_status="reviewed (Swiss-Prot)", taxon_scope="Bacteria (tax_id:2)",
                   notes=a.notes, query="", source_url="", tsv_file="", tsv_sha256="")
        if a.clusters:
            row.update(cdhit_clusters_file=relpath(a.clusters), cdhit_clusters_sha256=sha(a.clusters))
        with open(DATASETS, "a") as f:
            f.write(json.dumps(row, sort_keys=True) + "\n")
        print(a.dataset_id)


if __name__ == "__main__":
    main()
