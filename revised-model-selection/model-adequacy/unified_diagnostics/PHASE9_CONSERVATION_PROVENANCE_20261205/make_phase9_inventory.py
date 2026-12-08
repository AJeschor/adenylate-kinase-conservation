#!/usr/bin/env python3
import os, json, hashlib
ROOT='/home/alx/Projects/adenylate-kinase-conservation'
OUT=ROOT+'/revised-model-selection/model-adequacy/unified_diagnostics/PHASE9_CONSERVATION_PROVENANCE_20261205'

def sha(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1<<20),b''): h.update(c)
    return h.hexdigest()

def rec(path, role, evidence, notes='NOT DOCUMENTED'):
    p=os.path.join(ROOT,path)
    return {'path':path,'role':role,'exists':os.path.exists(p),'size_bytes':os.path.getsize(p) if os.path.exists(p) else None,
            'sha256':sha(p) if os.path.isfile(p) else None,'evidence':evidence,'notes':notes}

inv={
 'task':'Phase 9 read-only conservation provenance audit and Step 2 preparation',
 'mode':'READ_ONLY; no modify/delete/rename/overwrite/move/regenerate; no inference; no conservation; no stats; no manuscript',
 'phase8_decision':{'original_model_retained':'Q.YEAST+I+G4','provisional_and_retained':'Q.YEAST+I+G4','LG+I+R7':'numerical sensitivity only','no_revised_model_promotion':True,'no_revised_conservation_recalculation':True,'no_revised_H1_H2_H3':True,'no_manuscript_modification':True},
 'observed_evidence_vs_interpretation_vs_recommendation':'labels used in report',
 'retained_original_model_analysis':{
   'model_used_for_parameter_estimation':'Q.YEAST+I+G4',
   'model_selection':'iqtree3 -m TEST, ModelFinder BIC; Best-fit model according to BIC = Q.YEAST+I+G4',
   'command':'iqtree3 -s data/processed/v2/msa/primary_linsi.fasta -m TEST --rate -seed 20261129 -T 8 -pre data/processed/v2/iqtree/primary',
   'exact_command_variant_recorded':'scripts/run_pipeline_v2.sh line 105 uses pre data/processed/v2/iqtree/primary; logs/RUN-021 command uses -pre v2/iqtree/primary relative to data/processed; no --redo recorded',
   'tree_used_for_rate_estimation':'data/processed/v2/iqtree/primary.treefile (ML tree inferred from same MSA; not -te for original primary)',
   'site_rate_used_for_conservation':'data/processed/v2/iqtree/primary.rate',
   'site_rate_type':'IQ-TREE --rate empirical-Bayes posterior mean site rate; Site,Rate,Cat,C_Rate; only Rate parsed; Cat/C_Rate not used',
   'conservation_mapping_used':'data/processed/v2/conservation/primary_mapping.tsv',
   'shannon_baseline_used_for_optional_merge':'data/processed/v2/conservation/primary_shannon.tsv',
   'alignment':'data/processed/v2/msa/primary_linsi.fasta',
   'conservation_output':'data/processed/v2/conservation/primary_phylo.tsv',
   'seed':'20261129','threads':'-T 8','software':'IQ-TREE 3.1.4','python':'3.11.16',
   'not_documented':['random seed internal SPRNG not explicit','epsilon not explicit','KMP/OMP/AVX+FMA not explicit','duration_seconds empty','RUN-023 input_files empty','parent_run_id empty','RUN-023 random_seed empty','no checkpoint reuse explicitly recorded','no bitwise reproducibility claim'],
   'separate_from_phase8_fixed_re_run':'revised-model-selection/fixed_model_comparison/iqtree/fixed_QYEAST_I_G4/* uses -m Q.YEAST+I+G4 not -m TEST; numeric differences; NOT the conservation input'
 },
 'conservation_transformation':{
   'conservation_score':'conservation_score = -rate (negated empirical-Bayes posterior mean site rate); higher=more conserved; invariant rate=0 -> score=0 maximum',
   'conservation_raw':'raw IQ-TREE Rate preserved','site_rate_raw':'raw IQ-TREE Rate preserved',
   'normalization_scaling_ranking':'No normalization/scaling/ranking for conservation_score; conservation_norm is SEPARATE min-max normalization of conservation_score over reference residues; span=(hi-lo) or 1; NaN excluded; no primary score threshold; no rank output',
   'conservation_entropy':'separate Shannon baseline merged; not used in -rate score; Shannon unweighted gaps excluded',
   'gap_rule':'gap_occupancy from Shannon; gap_excluded = gap_occupancy > 0.5; excluded residues retained in tables; default threshold .5; script sensitivity .3/.2 exists but not applied in v2 pipeline; downstream n=209 excludes five gap-rule residues; NOT DOCUMENTED exhaustive application downstream beyond recorded scripts',
   'rate_missing':'rate missing -> NaN conservation_score, empty output, qc_flag=NO_RATE; no fabrication; no Rate=0 created; invariant Rate=0 retained finite',
   'Cat_C_Rate':'Cat integer highest-posterior category (0 invariant,1 slow...); C_Rate corresponding rate; NOT used by goal4_iqtree_conservation.py; distinct from Rate; no conservation classification in Phase9',
   'gaps_insertions_missing_ambiguous':'alignment gaps/non-standard excluded from Shannon; reference gaps not emitted to mapping; unmapped/missing excluded QC; P69441->4AKE-A->1AKE-A 1:1; insertion_code blank; no modeling; NOT DOCUMENTED exhaustive original insertion handling beyond recorded fields'
 },
 'reference_mapping':{
   'reference_accession':'P69441','reference_name':'E. coli K-12 adenylate kinase','reference_sequence_record':'data/reference/P69441_uniprot.json',
   'reference_length_alignment_reference':'214 residues (P69441 1-214); 308 aligned columns; 355 sequences',
   'reference_structures':'P69441 == 4AKE chain A == 1AKE chain A; 214 residues 1-214 identical; data/reference/structures/4AKE.pdb; data/reference/structures/1AKE.pdb',
   'mapping_columns':'column_id, alignment_column, pdb_chain=A, pdb_resseq, insertion_code=blank, aa, reference_resnum, reference_aa',
   'mapping_rows':'primary_mapping.tsv 214 data rows + header; primary_phylo.tsv 214 data rows + header; no duplicates documented; complete mapping claimed in recorded outputs; NOT revalidated in Phase9; NOT DOCUMENTED if all original runtime QC retained',
   'alignment_site_vs_reference_residue':'alignment_column 1..308 distinct from reference_resnum/pdb_resseq 1..214; reference gaps not mapped; non-reference columns not emitted',
   'gap_excluded_reference_residues':'A186,E187,A188,G189,N190 (A186-N190); gap fraction >0.5; retained in conservation table; excluded downstream; n=209',
   'analyzed_reference_residues':'n=214 conservation; n=209 downstream after gap rule; n=14 invariant/rate0; NOT conservation calculation in Phase9',
   'muscle/v1_note':'v2 uses MAFFT L-INS-i; v1/stale scripts may differ; NOT silently corrected'
 },
 'software_provenance':{
   'IQ-TREE':'3.1.4 built Sep 29 2026','Python':'3.11.16','MAFFT':'7.526 L-INS-i localpair maxiterate1000 thread1 reorder','CD-HIT':'4.8.1','MUSCLE':'5.3 sensitivity','FreeSASA':'2.2.1 downstream not conservation','env':'.conda/ak-conservation; manifests/conda-linux-64.explicit.txt; manifests/software-versions*',
   'runs':'RUN-019 mapping/Shannon; RUN-021 IQ-TREE Q.YEAST+I+G4; RUN-023 conservation_score=-rate; RUN-024/030 downstream not Phase9 conservation; scripts/run_pipeline_v2.sh',
   'command_conservation':'goal4_iqtree_conservation.py --rate-file V.rate --mapping A_mapping.tsv --conservation-in A_shannon.tsv --out V_phylo.tsv',
   'command_mapping_shannon':'goal4_conservation.py MSA --ref P69441 --out-conservation V_shannon.tsv --out-mapping V_mapping.tsv'
 },
 'files':[
   rec('data/processed/v2/msa/primary_linsi.fasta','alignment','sha256 210b824a...; 355x308','355 sequences 308 aa columns'),
   rec('data/processed/v2/curated/nr90_ref.fasta','curated CD-HIT90 reference-forced input','v2 primary source','P69441 forced'),
   rec('data/processed/v2/curated/cdhit90.clstr','CD-HIT90 provenance','untouched','not modified'),
   rec('data/processed/v2/iqtree/primary.iqtree','original model/tree stats','ModelFinder + tree reconstruction','Q.YEAST+I+G4; logL -80772.1166; k=709; n=308; BIC 165606.8739; original screening separate'),
   rec('data/processed/v2/iqtree/primary.treefile','tree used for rate estimation','primary.treefile','unrooted; no support in original'),
   rec('data/processed/v2/iqtree/primary.rate','IQ-TREE site rates','Site,Rate,Cat,C_Rate','308 sites; empirical Bayes; Rate only used'),
   rec('data/processed/v2/iqtree/primary.log','original IQ-TREE log','commands/outputs','original'),
   rec('data/processed/v2/iqtree/primary.model.gz','ModelFinder model cache','NOT conservation input','separate; no checkpoint reuse in Phase9'),
   rec('data/processed/v2/iqtree/primary.ckp.gz','IQ-TREE checkpoint','not reused','NOT DOCUMENTED original checkpoint policy; Phase9 no checkpoints'),
   rec('data/processed/v2/conservation/primary_mapping.tsv','reference mapping','214 rows','locked'),
   rec('data/processed/v2/conservation/primary_shannon.tsv','Shannon baseline','308 columns','optional merge'),
   rec('data/processed/v2/conservation/primary_phylo.tsv','original conservation scores','conservation_score=-rate','214 rows; no modification'),
   rec('appendix/primary.treefile','appendix copy tree','not Phase9 modified','copy'),
   rec('appendix/primary.rate','appendix copy site rates','not Phase9 modified','copy'),
   rec('appendix/primary_phylo.tsv','appendix copy conservation','not Phase9 modified','copy'),
   rec('appendix/primary_mapping.tsv','appendix copy mapping','not Phase9 modified','copy'),
   rec('appendix/primary_shannon.tsv','appendix copy Shannon','not Phase9 modified','copy'),
   rec('scripts/run_pipeline_v2.sh','original v2 pipeline','lines 103-139','Q.YEAST+I+G4; no conservation re-run'),
   rec('scripts/goal4_conservation.py','mapping + Shannon','P69441; STD; gap','NOT DOCUMENTED stale model mention BLOSUM62+F+I+G4 in docstring'),
   rec('scripts/goal4_iqtree_conservation.py','conservation transformation','-rate; .5; minmax','Cat/C_Rate ignored'),
   rec('scripts/run_goal4.sh','older v1/goal4 pipeline','conflicting BLOSUM62+F+I+G4','NOT authoritative for v2; not corrected'),
   rec('appendix/goal4_iqtree_conservation.py','appendix copy scorer','not modified','copy'),
   rec('appendix/goal4_conservation.py','appendix copy mapping','not modified','copy'),
   rec('appendix/run_pipeline_v2.sh','appendix copy v2 pipeline','not modified','copy'),
   rec('logs/RUN-019.log','mapping/Shannon run','input_files empty','duration empty'),
   rec('logs/RUN-021.log','IQ-TREE run','Q.YEAST+I+G4 checksums','duration empty; sha recorded'),
   rec('logs/RUN-023.log','conservation tables','-rate; no inputs','input_files empty; random_seed empty; NOT DOCUMENTED'),
   rec('logs/RUN-024.log','downstream RSA','not Phase9 conservation','not recalculated'),
   rec('logs/RUN-030.log','posthoc','not Phase9; not modified','posthoc not model promotion'),
   rec('results/03_conservation.md','existing report','score=-rate; 214; n209 downstream','top ModelFinder table vs final log discrepancy not corrected'),
   rec('appendix/03_conservation.md','appendix report copy','not modified','copy'),
   rec('appendix/software-versions.md','provenance note','correction says superseded v1 only; also earlier BLOSUM62+I+G4 /tmp note','not silently resolve'),
   rec('manifests/software-versions.md','software manifest','Q.YEAST+I+G4; provisional v1 note','read'),
   rec('docs/execution_steps.md','historical provenance','stale BLOSUM62 discrepancy recorded','not corrected'),
   rec('PROJECT_OVERVIEW_AND_RESEARCH_STATE.md','project state','historical discrepancies recorded','not corrected'),
   rec('revised-model-selection/provenance/run_record.json','revised provenance','not original conservation','candidate_count issue preserved'),
   rec('revised-model-selection/model-adequacy/unified_diagnostics/decision_gate/PHASE8_DECISION_GATE.md','Phase8','original retained; no-go','not modified'),
   rec('data/reference/P69441_uniprot.json','reference record','P69441','not modified'),
   rec('data/reference/structures/4AKE.pdb','reference structure','4AKE-A','not modified'),
   rec('data/reference/structures/1AKE.pdb','reference structure','1AKE-A','not modified'),
   rec('data/README.md','data docs','Q.YEAST+I+G4; primary_phylo','not modified'),
   rec('manuscript/methods.md','manuscript read-only','existing statements inspected; NOT EDITED','not modified')
 ],
 'NOT DOCUMENTED':[
   'exact duration for RUN-019/021/023 (duration_seconds empty)','RUN-023 input_files empty','RUN-023 random_seed empty','RUN-023 parent_run_id empty','RUN-019 input_files empty','internal SPRNG recorded? no','epsilon recorded for original primary? no','KMP/OMP/AVX+FMA recorded for original primary? no','original no-checkpoint policy? no','whether original conservation input files exactly match current checksums at time of RUN-023 beyond recorded output sha','stale v1 BLOSUM62 vs Q.YEAST v2 conflict not silently resolved','no proof model adequacy','no proof numerical reproducibility','not revalidated conservation arithmetic in Phase9','no structural analysis performed'
 ]
}
os.makedirs(OUT,exist_ok=True)
json.dump(inv,open(OUT+'/PHASE9_INVENTORY.json','w'),indent=2)
with open(OUT+'/PHASE9_CHECKSUMS.sha256','w') as f:
    for item in inv['files']:
        if item['sha256']:
            f.write(item['sha256']+'  '+item['path']+'\n')
print('inventory files=',len(inv['files']))
print('checksums=',sum(1 for i in inv['files'] if i['sha256']))
