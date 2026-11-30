# Execution log convention

Every computational run must leave a log file in `logs/` named by run ID,
e.g. `logs/RUN-001.log`. Logs are machine-readable traceability records, not
narrative reports.

Each log file must record, at minimum:

1. Run ID (matches `manifests/runs.schema.yml`)
2. Stage and step
3. Exact command line executed
4. Working directory
5. Start time and end time (ISO 8601)
6. Exit code
7. Input file paths + SHA-256 hashes
8. Output file paths + SHA-256 hashes
9. Tool name + resolved version
10. Key parameters and random seed (if applicable)
11. Any warnings/errors, including stdout/stderr capture
12. Operator name/tool that created the record

Logs under `logs/` are tracked except `*.log` glob for temporary noise;
persistent run logs should be named `RUN-*.log` and are intended to be kept.
Generated intermediate files (`*.aln`, `*.sasa`) remain ignored per `.gitignore`.
