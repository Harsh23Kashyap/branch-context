"""Finite, immutable-input branch analysis. No binary or system execution."""
from pathlib import Path
import argparse,hashlib,json,platform,time
ROOT=Path(__file__).resolve().parents[1]
ALL=(1<<32)-1
METHODS=['path-insensitive','interval','bitset','concrete']
def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,sort_keys=True,separators=(',',':'))+'\n')
def validate(program):
    if program.get('domain')!=list(range(32)):raise ValueError('Domain must be the32 unchanged inputs0..31')
    nodes=program.get('nodes')
    if not isinstance(nodes,list) or not 1<=len(nodes)<=64:raise ValueError('Invalid node list')
    for i,node in enumerate(nodes):
        if node.get('op')=='end':
            if not isinstance(node.get('label'),str) or not node['label']:raise ValueError('Missing terminal label')
        elif node.get('op')=='test':
            if any(type(node.get(f)) is not int for f in ['mask','value','yes','no']):raise ValueError('Test values must be integers')
            if not 1<=node['mask']<=31 or not 0<=node['value']<=31:raise ValueError('Predicate outside five-bit domain')
            if not all(i<node[f]<len(nodes) for f in ['yes','no']):raise ValueError('Edges must advance to an existing node')
        else:raise ValueError('Unknown operation')
def oracle(program):
    nodes=program['nodes'];relation=[set() for _ in nodes];paths=[];evaluations=0
    for x in range(32):
        pc=0;path=[]
        while True:
            path.append(pc);relation[pc].add(x);node=nodes[pc]
            if node['op']=='end':break
            evaluations+=1;pc=node['yes'] if x&node['mask']==node['value'] else node['no']
        paths.append(dict(input=x,path=path,terminal=nodes[pc]['label']))
    return relation,paths,dict(predicate_evaluations=evaluations)
def analyze(program,method):
    nodes=program['nodes'];states=[set() for _ in nodes];states[0]=set(range(32));steps=[];work=dict(predicate_evaluations=0,successor_visits=0,truth_mask_evaluations=0,bitset_operations=0,nonempty_transfers=0)
    masks={}
    if method=='bitset':
        for node in nodes:
            if node['op']=='test':
                key=node['mask'],node['value']
                if key not in masks:masks[key]=sum(1<<x for x in range(32) if x&key[0]==key[1]);work['truth_mask_evaluations']+=32
        bitstates=[0]*len(nodes);bitstates[0]=ALL
    for i,node in enumerate(nodes):
        if method=='bitset':states[i]={x for x in range(32) if bitstates[i]&(1<<x)}
        here=states[i]
        if method=='interval' and here:states[i]=here=set(range(min(here),max(here)+1))
        transfer=[]
        if here and node['op']=='test':
            if method=='path-insensitive':outgoing=[set(range(32)),set(range(32))];work['successor_visits']+=2
            elif method=='interval':
                yes={x for x in here if x&node['mask']==node['value']};no=here-yes;work['predicate_evaluations']+=len(here)
                outgoing=[set(range(min(v),max(v)+1)) if v else set() for v in [yes,no]]
            elif method=='bitset':
                truth=masks[node['mask'],node['value']];yes=bitstates[i]&truth;no=bitstates[i]&(ALL^truth);bits=[yes,no];work['bitset_operations']+=4
                outgoing=[{x for x in range(32) if mask&(1<<x)} for mask in bits]
            else:raise ValueError('Unknown method')
            for branch,target,values in zip(['yes','no'],[node['yes'],node['no']],outgoing):
                if values:work['nonempty_transfers']+=1
                if method=='bitset':bitstates[target]|=bits[0 if branch=='yes' else 1]
                else:states[target].update(values)
                transfer.append(dict(branch=branch,target=target,inputs=sorted(values)))
        steps.append(dict(node=i,inputs=sorted(here),transfers=transfer))
    return states,steps,work
def metrics(relation,truth,method):
    false_positive=[[x,n] for n,values in enumerate(relation) for x in sorted(values-truth[n])];false_negative=[[x,n] for n,values in enumerate(relation) for x in sorted(truth[n]-values)]
    active=sum(bool(v) for v in relation)
    return dict(false_positive_pairs=false_positive,false_negative_pairs=false_negative,false_positive_count=len(false_positive),false_negative_count=len(false_negative),false_positive_nodes=[n for n,v in enumerate(relation) if v and not truth[n]],maximum_input_population=max(map(len,relation)),admitted_pairs=sum(map(len,relation)),active_nodes=active,interval_endpoint_count=active*2 if method=='interval' else None,bitset_fixed_storage_bits=32*len(relation) if method=='bitset' else None,bit_population=sum(map(len,relation)) if method=='bitset' else None)
def evaluate(row):
    p=row['program'];validate(p);truth,paths,work=oracle(p);methods={}
    methods['concrete']=dict(relation=[sorted(v) for v in truth],paths=paths,work=work,metrics=metrics(truth,truth,'concrete'))
    for method in METHODS[:-1]:
        values,steps,work=analyze(p,method);methods[method]=dict(relation=[sorted(v) for v in values],steps=steps,work=work,metrics=metrics(values,truth,method))
    return dict(input=row,methods=methods,true_pairs=sum(map(len,truth)),possible_pairs=32*len(p['nodes']))
def main(out):
    started=time.perf_counter();seal=json.loads((ROOT/'SEAL.json').read_text())
    for name,digest in seal['files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
    cohort=json.loads((ROOT/'inputs/programs.json').read_text());records=[]
    for row in cohort:
        rec=evaluate(row);save(out/'cases'/f"{row['id']:04d}.json",rec);records.append(rec)
    differences=[r['methods']['interval']['metrics']['false_positive_count']-r['methods']['bitset']['metrics']['false_positive_count'] for r in records]
    summary=dict(programs=len(records),concrete_executions=32*len(records),possible_pairs=sum(r['possible_pairs'] for r in records),true_pairs=sum(r['true_pairs'] for r in records),primary=dict(reduced=sum(x>0 for x in differences),tied=sum(x==0 for x in differences),worsened=sum(x<0 for x in differences),total_false_positive_pairs_removed=sum(differences),minimum_difference=min(differences),maximum_difference=max(differences)),methods={})
    for method in METHODS:
        summary['methods'][method]=dict(false_positive_pairs=sum(r['methods'][method]['metrics']['false_positive_count'] for r in records),false_negative_pairs=sum(r['methods'][method]['metrics']['false_negative_count'] for r in records),false_positive_nodes=sum(len(r['methods'][method]['metrics']['false_positive_nodes']) for r in records),programs_with_false_positive_pairs=sum(r['methods'][method]['metrics']['false_positive_count']>0 for r in records),work={key:sum(r['methods'][method]['work'].get(key,0) for r in records) for key in ['predicate_evaluations','successor_visits','truth_mask_evaluations','bitset_operations','nonempty_transfers']})
    save(out/'summary.json',summary);save(ROOT/'analysis'/(out.name+'-environment.json'),dict(python=platform.python_version(),platform=platform.platform(),elapsed_seconds=time.perf_counter()-started));print(json.dumps(summary,indent=2))
if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--out',type=Path,default=ROOT/'results');main(parser.parse_args().out)
