#!/usr/bin/env python3
import os,re,json
ROOT='/home/alx/Projects/adenylate-kinase-conservation'
OUT=ROOT+'/revised-model-selection/model-adequacy/unified_diagnostics'
FIXED=ROOT+'/revised-model-selection/fixed_model_comparison/iqtree'
B2=ROOT+'/revised-model-selection/model-adequacy/batch2_branch_support/iqtree'
MODELS=[('Q.YEAST+I+G4','fixed_QYEAST_I_G4'),('LG+I+R7','fixed_LG_I_R7'),('Q.YEAST+I+R8','fixed_QYEAST_I_R8'),('LG+I+R8','fixed_LG_I_R8')]

def read_newick(s):
    s=s.strip(); 
    if s.endswith(';'): s=s[:-1]
    pos=0
    def parse_subtree():
        nonlocal pos
        children=[]; name=''
        if s[pos]=='(':
            pos+=1
            while True:
                children.append(parse_subtree())
                if s[pos]==',':
                    pos+=1; continue
                if s[pos]==')':
                    pos+=1; break
        # read name/support until : , ) 
        start=pos
        while pos<len(s) and s[pos] not in ':,();':
            pos+=1
        name=s[start:pos].strip()
        # support after ) is included in name
        if pos<len(s) and s[pos]==':':
            pos+=1
            start=pos
            while pos<len(s) and s[pos] not in ',();':
                pos+=1
            # branch length ignored
        return (name,children)
    tree=parse_subtree()
    return tree

def leaves(node):
    name,ch=node
    if not ch: return {name}
    out=set()
    for c in ch: out|=leaves(c)
    return out

def splits(node,allleaves,acc):
    name,ch=node
    if ch:
        part=set()
        for c in ch: part|=leaves(c)
        a=frozenset(part); b=frozenset(allleaves-part)
        # ignore trivial splits
        if len(a)>1 and len(b)>1:
            acc.add(frozenset((a,b))) if False else acc.add(frozenset(min(a,b,key=lambda x:(len(x),sorted(x)))))
        for c in ch: splits(c,allleaves,acc)
    return acc

def canon_split(node,allleaves):
    part=leaves(node); a=part; b=allleaves-part
    return min(a,b,key=lambda x:(len(x),sorted(x)))

def tree_splits(path):
    t=read_newick(open(path).read())
    allleaves=leaves(t); acc=set()
    name,ch=t
    for c in ch:
        # recursively add
        stack=[c]
        while stack:
            node=stack.pop(); nm,cch=node
            if cch:
                part=leaves(node); a=part; b=allleaves-part
                if len(a)>1 and len(b)>1: acc.add(frozenset(min(a,b,key=lambda x:(len(x),sorted(x)))))
                stack.extend(cch)
    return allleaves,acc

def len_from(path):
    m=re.search(r'Total tree length.*?:\s*([-0-9.eE+]+)',open(path,errors='ignore').read(),re.I)
    return float(m.group(1)) if m else None

def nz_from(path):
    m=re.search(r'([0-9]+) near-zero internal branches',open(path,errors='ignore').read())
    return int(m.group(1)) if m else 0

report=[]
for model,prefix in MODELS:
    base=FIXED+'/'+prefix+'/'+prefix+'.treefile'
    supp=B2+'/'+prefix+'__ufboot_alrt.treefile'
    contree=B2+'/'+prefix+'__ufboot_alrt.contree'
    ufboot=B2+'/'+prefix+'__ufboot_alrt.ufboot'
    l1,s1=tree_splits(base); l2,s2=tree_splits(supp)
    n=len(l1)
    shared=len(s1&s2); only1=len(s1-s2); only2=len(s2-s1)
    rf=only1+only2
    norm=rf/(2*(n-3)) if n>3 else None
    report.append({'model':model,'prefix':prefix,
        'base_tree':base,'support_tree':supp,'contree':contree,'ufboot_file':os.path.exists(ufboot),
        'n_leaves':n,'base_internal_splits':len(s1),'support_internal_splits':len(s2),
        'shared':shared,'base_only':only1,'support_only':only2,'RF':rf,'normalized_RF':norm,'n_minus_3':n-3,
        'base_tree_length':len_from(base.replace('.treefile','.iqtree')),'support_tree_length':len_from(supp.replace('.treefile','.iqtree')),
        'base_near_zero':nz_from(base.replace('.treefile','.iqtree')),'support_near_zero':nz_from(supp.replace('.treefile','.iqtree')),
        'note':'unrooted; base canonical vs Batch2 -bnni support; support values not topology change proof; no scf reuse; no +ASC; K>=n'})

json.dump(report,open(OUT+'/reports/PHASE3_TOPOLOGY.json','w'),indent=2)
md=['# Phase 3 topology (read-only)','', 'Canonical base `.treefile` vs Batch2 `-bnni` `.treefile`. Unrooted; `n=352` internal; `n=355` leaves. RF = base-only + support-only; normalized `RF/(2*(n-3))`. No originals changed; no inference; no scf reuse; no +ASC; `K>=n`; no conservation.','', '|model|n|base splits|support splits|shared|base-only|support-only|RF|norm RF|len base→support|nz base→support|','|---|---|---|---|---|---|---|---|---|---|---|']
for r in report:
    md.append(f"|{r['model']}|{r['n_leaves']}|{r['base_internal_splits']}|{r['support_internal_splits']}|{r['shared']}|{r['base_only']}|{r['support_only']}|{r['RF']}|{r['normalized_RF']:.5f}|{r['base_tree_length']}→{r['support_tree_length']}|{r['base_near_zero']}→{r['support_near_zero']}|")
md += ['', 'Support `UFBoot≥95`+`SH-aLRT≥80` screening only; not proof; not `scf/gcf`; `scf` not assumed `k`; `gcf` not run; no independent gene trees; `MFP RF=134` separate; `n=352`.']
open(OUT+'/reports/PHASE3_TOPOLOGY.md','w').write('\n'.join(md))
print('\n'.join(md))
