"""Separate set-based checker; no imports from the producer."""
from pathlib import Path
import copy,hashlib,json,sys
ROOT=Path(__file__).resolve().parents[1]
METHODS=['path-insensitive','interval','bitset','concrete']
def predicate(x,node):
    return sum((x//(2**i)%2)*(2**i) for i in range(5) if node['mask']//(2**i)%2)==node['value']
def hull(values):
    return set() if not values else {x for x in range(32) if min(values)<=x<=max(values)}
def truth_for(program):
    nodes=program['nodes'];truth=[set() for _ in nodes];paths=[]
    for x in range(32):
        visits=[0]
        while nodes[visits[-1]]['op']!='end':
            node=nodes[visits[-1]];visits.append(node['yes'] if predicate(x,node) else node['no'])
            assert len(visits)<=len(nodes)
        for pc in visits:truth[pc].add(x)
        paths.append({'input':x,'path':visits,'terminal':nodes[visits[-1]]['label']})
    return truth,paths
def expected_relation(program,method):
    nodes=program['nodes'];values=[set() for _ in nodes];values[0]=set(range(32));steps=[];work=dict(predicate_evaluations=0,successor_visits=0,truth_mask_evaluations=0,bitset_operations=0,nonempty_transfers=0)
    if method=='bitset':work['truth_mask_evaluations']=32*len({(n['mask'],n['value']) for n in nodes if n['op']=='test'})
    for pc,node in enumerate(nodes):
        if method=='interval':values[pc]=hull(values[pc])
        here=values[pc];out=[]
        if here and node['op']=='test':
            if method=='path-insensitive':parts=[set(range(32))]*2;work['successor_visits']+=2
            else:
                yes={x for x in here if predicate(x,node)};parts=[yes,here-yes]
                if method=='interval':work['predicate_evaluations']+=len(here)
                if method=='bitset':work['bitset_operations']+=4
            for label,target,part in zip(['yes','no'],[node['yes'],node['no']],parts):
                if part:work['nonempty_transfers']+=1
                values[target]|=part
                out.append({'branch':label,'target':target,'inputs':sorted(hull(part) if method=='interval' else part)})
        steps.append({'node':pc,'inputs':sorted(here),'transfers':out})
    return values,steps,work
def check_record(rec):
    program=rec['input']['program'];nodes=program['nodes'];truth,paths=truth_for(program)
    assert rec['possible_pairs']==32*len(nodes) and rec['true_pairs']==sum(map(len,truth))
    assert rec['methods']['concrete']['paths']==paths
    assert rec['methods']['concrete']['work']=={'predicate_evaluations':sum(len(p['path'])-1 for p in paths)}
    for method in METHODS:
        data=rec['methods'][method]
        if method=='concrete':values=truth
        else:
            values,steps,work=expected_relation(program,method);assert data['steps']==steps;assert data['work']==work
        assert data['relation']==[sorted(v) for v in values]
        false_positive=[];false_negative=[]
        for pc in range(len(nodes)):
            for x in range(32):
                if x in values[pc] and x not in truth[pc]:false_positive.append([x,pc])
                if x in truth[pc] and x not in values[pc]:false_negative.append([x,pc])
        m=data['metrics'];assert m['false_positive_pairs']==false_positive and m['false_negative_pairs']==false_negative
        expected={'false_positive_count':len(false_positive),'false_negative_count':len(false_negative),'false_positive_nodes':[pc for pc in range(len(nodes)) if values[pc] and not truth[pc]],'maximum_input_population':max(map(len,values)),'admitted_pairs':sum(map(len,values)),'active_nodes':sum(bool(v) for v in values),'interval_endpoint_count':2*sum(bool(v) for v in values) if method=='interval' else None,'bitset_fixed_storage_bits':32*len(nodes) if method=='bitset' else None,'bit_population':sum(map(len,values)) if method=='bitset' else None}
        for key,value in expected.items():assert m[key]==value,(method,key)
def main(folder):
    cohort=json.loads((ROOT/'inputs/programs.json').read_text());assert len(cohort)==728;records=[]
    for row in cohort:
        digest=hashlib.sha256(json.dumps(row['program'],sort_keys=True,separators=(',',':')).encode()).hexdigest();assert digest==row['program_sha256']
        rec=json.loads((folder/'cases'/f"{row['id']:04d}.json").read_text());assert rec['input']==row;check_record(rec);records.append(rec)
    s=json.loads((folder/'summary.json').read_text());assert s['programs']==len(cohort) and s['concrete_executions']==32*len(cohort)
    assert s['possible_pairs']==sum(r['possible_pairs'] for r in records) and s['true_pairs']==sum(r['true_pairs'] for r in records)
    delta=[r['methods']['interval']['metrics']['false_positive_count']-r['methods']['bitset']['metrics']['false_positive_count'] for r in records]
    assert s['primary']=={'reduced':sum(x>0 for x in delta),'tied':sum(x==0 for x in delta),'worsened':sum(x<0 for x in delta),'total_false_positive_pairs_removed':sum(delta),'minimum_difference':min(delta),'maximum_difference':max(delta)}
    for method in METHODS:
        expected={'false_positive_pairs':sum(r['methods'][method]['metrics']['false_positive_count'] for r in records),'false_negative_pairs':sum(r['methods'][method]['metrics']['false_negative_count'] for r in records),'false_positive_nodes':sum(len(r['methods'][method]['metrics']['false_positive_nodes']) for r in records),'programs_with_false_positive_pairs':sum(r['methods'][method]['metrics']['false_positive_count']>0 for r in records),'work':{k:sum(r['methods'][method]['work'].get(k,0) for r in records) for k in ['predicate_evaluations','successor_visits','truth_mask_evaluations','bitset_operations','nonempty_transfers']}}
        assert s['methods'][method]==expected
    mutations=[];base=records[0]
    for key in ['false_positive_count','false_negative_count','maximum_input_population']:
        r=copy.deepcopy(base);r['methods']['bitset']['metrics'][key]+=1;mutations.append((key,r))
    r=copy.deepcopy(base);r['methods']['bitset']['relation'][0]=[];mutations.append(('relation',r))
    r=copy.deepcopy(base);r['methods']['interval']['steps'][0]['transfers'][0]['inputs']=[];mutations.append(('transfer',r))
    r=copy.deepcopy(base);r['methods']['bitset']['work']['bitset_operations']+=1;mutations.append(('work',r))
    r=copy.deepcopy(base);r['methods']['concrete']['paths'][0]['path']=[0];mutations.append(('concrete-path',r))
    r=copy.deepcopy(base);r['true_pairs']+=1;mutations.append(('denominator',r))
    rejected=[]
    for name,r in mutations:
        try:check_record(r)
        except AssertionError:rejected.append(name)
        else:raise AssertionError('Undetected corruption '+name)
    report={'programs_checked':len(records),'concrete_paths_checked':len(records)*32,'possible_input_node_pairs':s['possible_pairs'],'corruptions_rejected':rejected,'independence':'Separate ordinary-set propagation and arithmetic-bit predicates; no producer import. Shared Python runtime and declared language semantics.'}
    (ROOT/'analysis').mkdir(exist_ok=True);(ROOT/'analysis'/(folder.name+'-independent.json')).write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
if __name__=='__main__':main(Path(sys.argv[1]) if len(sys.argv)>1 else ROOT/'results')
