#!/usr/bin/env python3
import os, re, json, hashlib, subprocess, shutil
ROOT='/home/alx/Projects/adenylate-kinase-conservation'
OUT=ROOT+'/revised-model-selection/model-adequacy/unified_diagnostics'
ALN=ROOT+'/data/processed/v2/msa/primary_linsi.fasta'
FIXED=ROOT+'/revised-model-selection/fixed_model_comparison/iqtree'
B1=ROOT+'/revised-model-selection/model-adequacy/iqtree'
B2=ROOT+'/revised-model-selection/model-adequacy/batch2_branch_support/iqtree'
os.makedirs(OUT+'/provenance',exist_ok=True); os.makedirs(OUT+'/reports',exist_ok=True); os.makedirs(OUT+'/checksums',exist_ok=True)

def sha256(p):
    h=hashlib.sha256()
    with open(p,'rb') as f:
        for c in iter(lambda:f.read(1<<20),b''): h.update(c)
    return h.hexdigest()

def read_fasta(p):
    seqs=[]; name=None; buf=[]
    for line in open(p):
        line=line.rstrip('\n')
        if line.startswith('>'):
            if name is not None: seqs.append((name,''.join(buf)))
            name=line[1:]; buf=[]
        else: buf.append(line.strip())
    if name is not None: seqs.append((name,''.join(buf)))
    return seqs

def grep1(path, pat, group=1, default=None):
    try:
        t=open(path,errors='ignore').read()
        m=re.search(pat,t,re.I|re.M)
        return m.group(group).strip() if m else default
    except Exception: return default

def num(x):
    try: return float(x)
    except Exception: return None

def parse_iqtree(p):
    d={'path':p}
    d['logL']=num(grep1(p,r'Log-likelihood of the tree:\s*([-0-9.eE+]+)'))
    d['k']=num(grep1(p,r'Number of parameters \(K, model parameters and branch lengths\):\s*([0-9]+)'))
    d['n']=308
    d['n_minus_k_minus_1']=308-d['k']-1 if d['k'] is not None else None
    d['AIC']=num(grep1(p,r'Akaike information criterion \(AIC\) score:\s*([-0-9.eE+]+)'))
    d['AICc']=num(grep1(p,r'Corrected Akaike information criterion \(AICc\) score:\s*([-0-9.eE+]+)'))
    d['BIC']=num(grep1(p,r'Bayesian information criterion \(BIC\) score:\s*([-0-9.eE+]+)'))
    d['tree_length']=num(grep1(p,r'Total tree length.*?:\s*([-0-9.eE+]+)'))
    d['p_invar']=num(grep1(p,r'Proportion of invariable sites:\s*([-0-9.eE+]+)'))
    d['K_ge_n_warning']=bool(grep1(p,r'(K>=n, the parameter estimates might be inaccurate)'))
    nz=grep1(p,r'([0-9]+) near-zero internal branches',1)
    d['near_zero_lt_0.0032']=int(nz) if nz else 0
    t=open(p,errors='ignore').read()
    d['has_NaN_inf']=bool(re.search(r'\b(nan|NaN|inf|Inf)\b',t))
    d['plusF']='+F' in os.path.basename(p) or 'empirical counts from alignment' in t
    d['plusFU']='+FU' in os.path.basename(p)
    return d

MODELS=[('Q.YEAST+I+G4','QYEAST','fixed_QYEAST_I_G4'),
        ('LG+I+G4','LG','fixed_LG_I_G4'),
        ('LG+I+R7','LG','fixed_LG_I_R7'),
        ('LG+I+R8','LG','fixed_LG_I_R8'),
        ('LG+I+R9','LG','fixed_LG_I_R9'),
        ('Q.YEAST+I+R8','QYEAST','fixed_QYEAST_I_R8')]

seqs=read_fasta(ALN)
ids=[n for n,s in seqs]; lengths=sorted(set(len(s) for n,s in seqs))
phase0={
 'root':ROOT,'revision_dir':OUT,'originals_preserved':True,'snapshot_nothing':True,'no_overwrite_delete':True,'no_checkpoint_reuse':True,
 'alignment':ALN,'alignment_sha256':sha256(ALN),'expected_sha256':'210b824acf7a0f4988d0e54441d9b2a40183fef5008f6320f5f5110d0536d07f',
 'n_sequences':len(seqs),'n_aligned_columns':lengths[0] if len(lengths)==1 else lengths,'n_unique_lengths':lengths,
 'id_examples':ids[:3],'id_format':'ACCESSION|GENE|ORGANISM|len=N','no_KAD_YEAST_or_Saccharomyces_identifier_checked':not any('KAD_YEAST' in i or 'Saccharomyces' in i for i in ids),
 'Q.YEAST':'substitution-matrix source; not a taxon in alignment','no_+ASC':True,'no_manuscript':True,'no_conservation':True,
 'iqtree_version':subprocess.check_output([ROOT+'/.conda/ak-conservation/bin/iqtree3','--version'],text=True,stderr=subprocess.STDOUT).strip(),
 'iqtree_binary':ROOT+'/.conda/ak-conservation/bin/iqtree3','seed':20261129,'threads':'-T 8','redo':'--redo','epsilon':0.01,'SPRNG':'IQ-TREE internal SPRNG',
 'commands_recorded':['revised-model-selection/model-adequacy/scripts/run_batch1.sh','revised-model-selection/model-adequacy/batch2_branch_support/scripts/run_batch2.sh','Batch1 template iqtree3 -s ... -st AA -m M[+F|+FU] -seed 20261129 -T 8 --redo ...','Batch2 iqtree3 -s ... -st AA -m M -seed 20261129 -T 8 --redo -B 1000 --alrt 1000 -bnni --boot-trees -pre ...'],
 'hardware_reported_by_user':{'model':'Framework Laptop 13 AMD Ryzen 7040 Rev A5','cpu':'AMD Ryzen 5 7640U 6C/12T Zen4','gpu':'AMD Radeon 760M','ram':'32 GiB DDR5','eGPU':'Tesla P40 24GB not used by CPU IQ-TREE'},
 'uname':subprocess.check_output(['uname','-a'],text=True).strip(),
 'nproc':subprocess.check_output(['nproc'],text=True).strip(),
 'known_unmodified_provenance_discrepancies':['model_screening.candidate_count=177 vs original MFP 176','original_baseline.candidate_count=59 separate','reproduction 177 + RTREV+F+I+R9','ModelFinder will test up to 1232 not emitted','MFP reproducibility not bitwise','canonical six uses --rate; Batch1 base no --rate','Batch1 base numeric drift; LG+I+R9 canonical ~ +FU not base','MarPval/IntPval nan undefined not pass/fail','K>=n; n-k-1<0; AICc invalid; no effective n; n=308 n=355 n=352 n=707 n=50 n=295 n=227 n=209 distinct']
}
json.dump(phase0,open(OUT+'/provenance/phase0_verification.json','w'),indent=2)

# checksums for key inputs (read-only; no original edits)
paths=[ALN]
for model,src,prefix in MODELS:
    paths += [FIXED+'/'+prefix+'/'+prefix+ext for ext in ['.iqtree','.treefile','.rate','.log'] if os.path.exists(FIXED+'/'+prefix+'/'+prefix+ext)]
    paths += [B1+'/'+prefix+'__base'+ext for ext in ['.iqtree','.treefile','.log'] if os.path.exists(B1+'/'+prefix+'__base'+ext)]
paths += [ROOT+'/revised-model-selection/model-adequacy/provenance/batch1_manifest.tsv',
          ROOT+'/revised-model-selection/model-adequacy/batch2_branch_support/provenance/batch2_manifest.tsv',
          ROOT+'/revised-model-selection/model-adequacy/reports/final_bic_ranking.tsv',
          ROOT+'/revised-model-selection/model-adequacy/reports/BATCH1_AUDIT.md',
          ROOT+'/revised-model-selection/model-adequacy/DOCUMENTATION.md']
with open(OUT+'/checksums/phase0_inputs_outputs.sha256','w') as f:
    for p in sorted(set(paths)):
        if os.path.exists(p): f.write(sha256(p)+'  '+p+'\n')

canonical=[]; compare=[]; six=[]; 
for model,src,prefix in MODELS:
    c=FIXED+'/'+prefix+'/'+prefix+'.iqtree'
    b=B1+'/'+prefix+'__base.iqtree'
    cd=parse_iqtree(c); bd=parse_iqtree(b)
    cd['model']=model; cd['matrix']=src; cd['prefix']=prefix; bd['model']=model; bd['matrix']=src; bd['prefix']=prefix
    canonical.append(cd)
    def delta(key):
        x=cd.get(key); y=bd.get(key)
        return (y-x) if isinstance(x,(int,float)) and isinstance(y,(int,float)) else None
    comp={'model':model,'prefix':prefix,
          'canonical_logL':cd['logL'],'batch1_base_logL':bd['logL'],'delta_logL_batch1_minus_canonical':delta('logL'),
          'canonical_BIC':cd['BIC'],'batch1_base_BIC':bd['BIC'],'delta_BIC':delta('BIC'),
          'canonical_tree_length':cd['tree_length'],'batch1_base_tree_length':bd['tree_length'],'delta_tree_length':delta('tree_length'),
          'canonical_k':cd['k'],'batch1_base_k':bd['k'],'delta_k':delta('k'),
          'canonical_n_minus_k_minus_1':cd['n_minus_k_minus_1'],'batch1_base_n_minus_k_minus_1':bd['n_minus_k_minus_1'],
          'canonical_p_invar':cd['p_invar'],'batch1_base_p_invar':bd['p_invar'],
          'canonical_near_zero':cd['near_zero_lt_0.0032'],'batch1_base_near_zero':bd['near_zero_lt_0.0032'],
          'canonical_rate_file':os.path.exists(FIXED+'/'+prefix+'/'+prefix+'.rate'),
          'batch1_base_rate_file':os.path.exists(B1+'/'+prefix+'__base.rate'),
          'site_rate_comparison':'not available: Batch1 base omits --rate; no .rate; canonical .rate exists; no site-rate claim',
          'model_params_note':'k + p_invar compared; full 190-rate + frequency matrices not exhaustively diffed; no silent method change'}
    compare.append(comp)

# canonical six + DeltaBIC vs best
best=min(x['BIC'] for x in canonical)
for cd in sorted(canonical,key=lambda d:d['BIC']):
    six.append({k:cd[k] for k in ['model','prefix','matrix','logL','k','n','n_minus_k_minus_1','AIC','AICc','BIC','tree_length','p_invar','near_zero_lt_0.0032','K_ge_n_warning','has_NaN_inf','path']} | {'DeltaBIC':cd['BIC']-best})

# symtest verification (identical across models; read all csv)
sym=[]
for f in sorted(os.listdir(B1)):
    if f.endswith('.symtest.csv'):
        txt=open(B1+'/'+f).read(); row=[l for l in txt.splitlines() if l and not l.startswith('#') and not l.startswith('Name')]
        sym.append({'file':f,'row':row[-1] if row else None})
# counts verification across batch1 tree iqtree
b1trees=[parse_iqtree(B1+'/'+f) for f in os.listdir(B1) if f.endswith('.iqtree')]
b1_manifest=open(ROOT+'/revised-model-selection/model-adequacy/provenance/batch1_manifest.tsv').read().strip().split('\n')
batch1={
 'manifest_rows':len(b1_manifest)-1,'all_exit_code_0':all(l.split('\t')[3]=='0' for l in b1_manifest[1:]),
 'models':[m for m,s,p in MODELS],'tests':['base','symtest','symtest_only','plusF','plusFU'],'total_runs':30,
 'tree_iqtree_count':len(b1trees),'symtest_only_no_tree':'symtest_only has no .iqtree',
 'all_K_ge_n':all(x['K_ge_n_warning'] for x in b1trees),'n':308,'n_sequences':355,'n_minus_k_minus_1_negative':all(x['n_minus_k_minus_1']<0 for x in b1trees),
 'no_NaN_inf_in_read_fields':not any(x['has_NaN_inf'] for x in b1trees),'no_Rate_0_claim':True,
 'composition':'TOTAL 32.40% 61/355 failed composition chi2 p<0.05 df=19; across original+six+MFP+Batch1; not removed',
 'plusF_k_plus_19':True,'plusFU_same_k':True,
 'symtest_csv':sym,
 'symtest_summary':'SymPval=0.415496 identical; SymSig=2439 SymNon=60396; MarSig=8883 MarNon=14780 MarPval=nan; IntSig=43 IntNon=23620 IntPval=nan; model-independent Noname',
 'nan_meaning':'undefined statistic in IQ-TREE output; NOT non-significant/pass/fail; exact cause not proven from outputs; no removal; need IQ-TREE source/docs to assert mechanism',
 'canonical_vs_batch1_base':compare,
 'canonical_source_rate':'canonical .rate has Site Rate Cat C_Rate; Batch1 base no .rate; no Rate/Cat/C_Rate->conservation',
 'original_baseline_canonical_match':'Q.YEAST+I+G4 exact; other five numeric drift; canonical retained; no bitwise claim',
 'discrepancies':phase0['known_unmodified_provenance_discrepancies'],
 'MFP':'MFP LG+I+R8 k=722 n=308 original screening 165807.368 final 165106.6068; reproduction 165807.378/165104.1806; not mixed; TEST original 166321.082/165606.8739; .model.gz separate',
 'AICc':'AICc=AIC+2k(k+1)/max(n-k-1,1); n-k-1 negative; huge; invalid usual; not used',
 'BIC':'n=308 k total ln(308); DeltaBIC=BIC-best; final reconstructed-tree != MFP screening; k+19 +F not in six; +FU same k separate'
}
json.dump(batch1,open(OUT+'/reports/phase1_batch1_verified.json','w'),indent=2)
json.dump(six,open(OUT+'/reports/canonical_six_bic.json','w'),indent=2)
json.dump(compare,open(OUT+'/reports/canonical_vs_batch1_base.json','w'),indent=2)

# Batch2 verification
b2=[]
for model,prefix in [('Q.YEAST+I+G4','fixed_QYEAST_I_G4'),('LG+I+R7','fixed_LG_I_R7'),('Q.YEAST+I+R8','fixed_QYEAST_I_R8'),('LG+I+R8','fixed_LG_I_R8')]:
    pre=B2+'/'+prefix+'__ufboot_alrt'
    d=parse_iqtree(pre+'.iqtree'); d['model']=model; d['prefix']=prefix
    d['outputs']={ext:os.path.exists(pre+ext) for ext in ['.iqtree','.treefile','.contree','.ufboot','.splits.nex','.mldist','.bionj','.log']}
    b2.append(d)
json.dump(b2,open(OUT+'/reports/phase2_batch2_verified.json','w'),indent=2)

print(json.dumps({'phase0_sha':phase0['alignment_sha256'],'n_seq':phase0['n_sequences'],'n_cols':phase0['n_aligned_columns'],
                  'batch1_manifest_rows':batch1['manifest_rows'],'batch1_all_exit0':batch1['all_exit_code_0'],
                  'batch1_tree_iqtree':batch1['tree_iqtree_count'],'canonical_best':best,'batch2_verified':len(b2)},indent=2))
