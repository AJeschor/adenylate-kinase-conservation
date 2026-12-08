# Phase 1: extended IQ-TREE model selection

This directory contains only a new revised-analysis candidate. The original `Q.YEAST+I+G4` analysis remains the unchanged baseline at `data/processed/v2/iqtree/primary.*`, `data/processed/v2/msa/primary_linsi.fasta`, `data/processed/posthoc/`, original `results/`, `appendix/`, `manifests/`, `logs/`, and `manuscript/`.

- Command: `phase1_command.txt`
- Parameters: `parameters.json`
- IQ-TREE version: `iqtree_version.txt`
- Input checksum: `input_manifest.sha256`
- Original working-tree checksums before run: `original_working_tree_before.sha256`
- Original primary checksums before run: `original_primary_inputs_before.sha256`
- Original git status before run: `original_git_status_before.txt`
- Captured stdout/stderr: `../logs/extended_MFP_BIC_primary.stdout`
- IQ-TREE native log: `../iqtree/extended_MFP_BIC_primary.log`
- IQ-TREE outputs: `../iqtree/extended_MFP_BIC_primary.*`
- Output checksums: `output_manifest.sha256`
- Run record: `run_record.json`
- Original checksum verification after run: `original_working_tree_after_check.txt`
- Original git diff verification after run: `original_git_diff_after.txt`

**No model has been promoted. No downstream analysis has been run. No manuscript has been changed.** Revised outputs are candidates for evaluation in a later Phase 2, not validated replacements.
