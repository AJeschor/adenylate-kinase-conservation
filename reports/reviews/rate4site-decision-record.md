# Decision record — Rate4Site 3.2 investigated; IQ-TREE 3 used for phylogeny-aware conservation (D5 tool choice)

**Record created:** 2026-11-29, retrospectively, by an AI agent during documentation reconciliation.
**Status:** **Tool change executed but not formally approved.** `reports/reviews/implementation-approvals.md` approves "phylogeny-aware primary + Shannon baseline" (D5) without naming a tool, and no record of choosing IQ-TREE over Rate4Site existed before this file.
**Approver (human):** _pending — project owner to confirm or amend_
**Rationale for abandoning Rate4Site:** _not recorded at the time; project owner to supply_. The facts below do not by themselves establish a rationale, and none is asserted here.

## What happened (evidence: `~/.zsh_history`, `~/.local/share/Trash/info/`; reconstructed, may be incomplete)

| Time (2026-11-29) | Event |
|---|---|
| 15:27 | `rate4site.3.2.source.zip` (source dated 2006–2009, directory `sourceMar09/`) saved to `~/Downloads` |
| 15:29–15:36 | Unpacked to `tools/rate4site.3.2.source/`; Makefiles, `DOUBLEREP`/`doubleRep` numeric representation and option parsing inspected |
| 15:53–16:08 | Built in a disposable copy `/tmp/rate4site-standard.*`; the copy was patched for modern C++ (stream-vs-`cerr` and stream-vs-`NULL` comparisons in `errorMsg.cpp`, `someUtil.cpp`, `rate4siteOptions.cpp`, `fromInstructionFile.cpp`); clean rebuild produced an executable |
| 16:11–16:18 | Smoke tests only (`-h`, invalid option, missing input file); two unconditional `assert(0)` calls removed from the build copy's `errorMsg.cpp`; I/O and parser code reviewed |
| 16:21 | Source tree, build directory and default output files (`r4s.res`, `r4sOrig.res`, `TheTree.txt`, in the project root) deleted |
| ~16:26–16:30 | IQ-TREE installed into `.conda/ak-conservation` (3.1.4; see `manifests/software-versions.md`) |
| 18:08 | Source archive moved to Trash |

## What was *not* done

- No recorded run of Rate4Site on the project alignment; no Rate4Site output was retained.
- No comparison of Rate4Site against IQ-TREE `--rate` or ConSurf.
- Compiler, flags and binary checksum were not recorded.
- Compiling and smoke-testing establish only that the code builds and its CLI responds. They do not validate numerical correctness under a modern compiler.

## Consequence for the project

IQ-TREE 3.1.4 `--rate` (empirical-Bayes site rates) is the de facto D5 primary estimator. The v1 IQ-TREE outputs were **provisional** (model and provenance mismatch, undefined scores at invariant sites). They are superseded by the v2 runs (RUN-021–023: ModelFinder BIC model, fixed seed, recorded tree, score = −rate; see `PROJECT_OVERVIEW_AND_RESEARCH_STATE.md` §7.5 and the status corrections in `docs/execution_steps.md`). If Rate4Site or ConSurf is later wanted as a sensitivity comparator, use a packaged or containerised build with its version and flags recorded, rather than a locally patched 2009 source.

## Sign-off

- [ ] Project owner confirms IQ-TREE 3 as the D5 primary tool
- [ ] Rationale recorded
- Approver: ____________  Date: __________
