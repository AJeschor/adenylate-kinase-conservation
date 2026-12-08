#!/usr/bin/env python3
"""
Random-score (gamma) null for the conservation–RSA Spearman correlation.

CORRECTION (2026-12-08): despite the file name, this is NOT a phylogenetic
null. The tree (TREE_FILE) is defined but never read, and the simulated scores
are i.i.d. gamma draws that are independent of RSA by construction. The null
therefore only reflects sampling variation of Spearman rho for n = 209
unrelated values (null SD ~ 1/sqrt(n - 1) ~ 0.07). It says nothing about
non-independence from shared ancestry among the 355 sequences, and it must not
be reported as a phylogenetic or tree-aware test. A tree-aware null would
simulate alignments on the tree (e.g. IQ-TREE AliSim under Q.YEAST+I+G4),
re-estimate site rates with the primary pipeline, and correlate those with RSA.
Not used in the sixth draft. File name kept so that existing provenance
records referring to it still resolve.

Known input issue (irrelevant to this null because the draws are random, but
relevant if the code is reused): RSA is taken for residues 1-209, whereas the
209 analysed residues are 1-214 excluding the gap-excluded 186-190. OBS_RHO is
hard-coded rather than recomputed. TREE_FILE points to a path that does not
exist; the primary tree is data/processed/v2/iqtree/primary.treefile.

Original description, kept for the record. It generates a null distribution for Spearman rho by:
  1. Fitting a gamma distribution to the absolute observed conservation scores
     (these are empirical-Bayes posterior mean site rates from IQ-TREE under Q.YEAST+I+G4).
     A tiny epsilon (1e-6) is added to avoid zeros when fitting.
  2. Drawing B simulated score vectors from this gamma (mimicking the marginal
     distribution of rates across sites, conditional on the fixed 355-taxon tree
     and model Q.YEAST+I+G4).
  3. Correlating each simulated vector with the *observed* open-state RSA values
     (4AKE chain A, 209 residues), yielding an empirical null for rho.
  4. Computing two-sided p-value = proportion of |rho_sim| >= |rho_obs|,
     and the 95% percentile CI of the simulated rho's.

All inputs are read from the existing data/processed directories; no new IQ-TREE
runs are performed.  Seed 20261129 is used for reproducibility (matching the
pre-registered analysis).
"""

import numpy as np
import scipy.stats as st
import pandas as pd
import json
from pathlib import Path

# ---------------------------------------------------------------------------
# 1. fixed inputs (paths relative to project root)
# ---------------------------------------------------------------------------
ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data" / "processed" / "v2"

RATE_FILE  = DATA / "conservation" / "primary_phylo.tsv"   # 214 rows (209 analysed + 5 gap-excluded)
RSA_FILE   = DATA / "rsa" / "rsa_per_state.tsv"           # full file (open+closed)
TREE_FILE  = ROOT / "data" / "processed" / "iqtree" / "primary.treefile"

# observed quantities (pre-computed from the thesis bootstrap)
OBS_RHO = -0.515

# ---------------------------------------------------------------------------
# 2. load observed conservation scores (take the 209 analysed residues) and RSA
# ---------------------------------------------------------------------------
df_rate = pd.read_table(RATE_FILE)
# The file has 214 reference residues; the 5 gap-excluded (A186–N190) have gap_occupancy > 0.5.
# We keep only the 209 analysed residues.  They are the first 209 rows after sorting by reference index,
# or we can filter by those not in the gap-excluded set.  For safety, let's just take the first 209
# conservation_score values after removing the 5 excluded.  The file doesn't have a simple "analysed" flag
# beyond gap_occupancy, so we filter by gap_occupancy <= 0.5.
df_rate_filtered = df_rate[df_rate["gap_occupancy"] <= 0.5].copy()
if len(df_rate_filtered) >= 209:
    obs_scores = df_rate_filtered["conservation_score"].values[:209]
else:
    # fallback: take all 209 that exist
    obs_scores = df_rate_filtered["conservation_score"].values
print(f"Using {len(obs_scores)} conservation scores (gap-filtered)")

# RSA: open-state (4AKE) per residue.  Read the rsa_per_state.tsv and keep open (4AKE) entries.
df_rsa = pd.read_table(RSA_FILE)
df_open = df_rsa[(df_rsa["conformation"] == "open") & (df_rsa["pdb_id"] == "4AKE")].copy()
# extract residue number from residue_id like "4AKE:A:1"
def extract_resnum(rsa_id):
    try:
        return int(rsa_id.split(":")[-1])
    except Exception:
        return None
df_open["resnum"] = df_open["residue_id"].apply(extract_resnum)
# keep residues 1–209 (the analysed set)
df_open209 = df_open[(df_open["resnum"] >= 1) & (df_open["resnum"] <= 209)].sort_values("resnum")
open_rsa = df_open209["rsa"].values.astype(float)
print(f"Using {len(open_rsa)} open-state RSA values (4AKE chain A)")

# ensure both arrays are float64, length 209
obs_scores = np.asarray(obs_scores, dtype=float)[:209]
open_rsa   = np.asarray(open_rsa, dtype=float)[:209]

# ---------------------------------------------------------------------------
# 3. fit a gamma distribution to |conservation_score| with a small epsilon
# ---------------------------------------------------------------------------
abs_scores = np.abs(obs_scores)
eps = 1e-6  # avoids zeros when fitting gamma; negligible relative to data scale
shape, loc, scale = st.gamma.fit(abs_scores + eps, floc=0)
print(f"Gamma fit (with eps={eps}): shape={shape:.3f}, scale={scale:.3f}, loc={loc:.3f}")

# ---------------------------------------------------------------------------
# 4. parametric bootstrap loop (B replicates)
# ---------------------------------------------------------------------------
B = 10000
rng = np.random.default_rng(20261129)  # your pre-registered seed

sim_rho = np.empty(B)
for i in range(B):
    sim_draw = st.gamma.rvs(a=shape, loc=loc, scale=scale, size=209, random_state=rng)
    rho, _ = st.spearmanr(sim_draw, open_rsa)
    sim_rho[i] = rho

# ---------------------------------------------------------------------------
# 5. summarize null distribution
# ---------------------------------------------------------------------------
p_two_sided = np.mean(np.abs(sim_rho) >= np.abs(OBS_RHO))
ci_95 = np.percentile(sim_rho, [2.5, 97.5])
mean_null = sim_rho.mean()
sd_null   = sim_rho.std()

print("\n=== Random-score (gamma) null results — not a phylogenetic null ===")
print(f"Observed rho        = {OBS_RHO:.3f}")
print(f"Mean null rho       = {mean_null:.3f}")
print(f"SD of null rho      = {sd_null:.3f}")
print(f"95% null CI         = [{ci_95[0]:.3f}, {ci_95[1]:.3f}]")
print(f"Two-sided p-value   = {p_two_sided:.4f}")
print(f"Observed outside 95% null CI? {not (ci_95[0] <= OBS_RHO <= ci_95[1])}")

# ---------------------------------------------------------------------------
# 6. save results as JSON for auditor / downstream
# ---------------------------------------------------------------------------
results = {
    "OBS_RHO": float(OBS_RHO),
    "GAMMA_SHAPE": float(shape),
    "GAMMA_SCALE": float(scale),
    "EPS": float(eps),
    "B": B,
    "SEED": 20261129,
    "MEAN_NULL": float(mean_null),
    "SD_NULL": float(sd_null),
    "CI95_LOW": float(ci_95[0]),
    "CI95_HIGH": float(ci_95[1]),
    "P_TWO_SIDED": float(p_two_sided),
    "OBS_OUTSIDE_CI": bool(not (ci_95[0] <= OBS_RHO <= ci_95[1])),
    "SIM_RHO": sim_rho.tolist(),
}
out_path = ROOT / "data" / "processed" / "phylogenetic_null_rho.json"
with open(out_path, "w") as f:
    json.dump(results, f, indent=2)
print(f"\nResults written to {out_path}")

# ---------------------------------------------------------------------------
# 7. brief domain-of-notes (not computed here, just print guidance)
# ---------------------------------------------------------------------------
print("\n--- Domain-specific note ---")
print("To compute domain-specific nulls, split the 209 residues into CORE (1–29, 60–121, 160–185, 191–214),")
print("NMP (30–59), and LID (122–159), and repeat the gamma-fit + Spearman within each domain")
print("using the same seed and epsilon.  This would test whether the correlation is driven by")
print("a particular domain (e.g., CORE) rather than globally.")
