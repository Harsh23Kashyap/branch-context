from pathlib import Path
import copy,json
from run import evaluate,validate
end={'op':'end','label':'done'}
fixtures=[{'domain':list(range(32)),'nodes':[end]}]
for mask in [1,3,5,7,15,31]:fixtures.append({'domain':list(range(32)),'nodes':[{'op':'test','mask':mask,'value':0,'yes':1,'no':2},end,end]})
for i,p in enumerate(fixtures):
 r=evaluate({'id':i,'program':p});bit=r['methods']['bitset'];con=r['methods']['concrete'];assert bit['relation']==con['relation'] and bit['metrics']['false_positive_count']==0 and bit['metrics']['false_negative_count']==0
 if len(p['nodes'])==1:assert con['relation']==[list(range(32))]
 else:
  mask=p['nodes'][0]['mask'];yes=[x for x in range(32) if all(x//(2**b)%2==0 for b in range(5) if mask//(2**b)%2)];no=[x for x in range(32) if x not in yes];assert con['relation']==[list(range(32)),yes,no]
  intervals=[list(range(32)),list(range(min(yes),max(yes)+1)),list(range(min(no),max(no)+1))];assert r['methods']['interval']['relation']==intervals
base=fixtures[1];bad=[]
for field,value in [('mask',0),('mask',32),('mask',True),('mask',1.0),('value',32),('value',False),('yes',0),('no',3),('yes',1.0),('op','write')]:
 p=copy.deepcopy(base);p['nodes'][0][field]=value;bad.append(p)
p=copy.deepcopy(base);p['domain']=[0,1];bad.append(p)
p=copy.deepcopy(base);p['nodes'][1]['label']='';bad.append(p)
for p in bad:
 try:validate(p)
 except ValueError:pass
 else:raise AssertionError('Invalid program accepted')
a=Path(__file__).resolve().parents[1]/'analysis';a.mkdir(exist_ok=True);r={'analytic_fixtures':len(fixtures),'invalid_inputs_rejected':len(bad)};(a/'controls.json').write_text(json.dumps(r,indent=2)+'\n');print(r)
