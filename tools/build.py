from pathlib import Path
import json,shutil
ROOT=Path(__file__).resolve().parents[1];site=ROOT/'site';data=site/'data';data.mkdir(exist_ok=True)
index=[]
for f in sorted((ROOT/'results/cases').glob('*.json')):
 r=json.loads(f.read_text());p=r['input'];index.append({'id':p['id'],'parameters':p['parameters'],'interval_false_pairs':r['methods']['interval']['metrics']['false_positive_count'],'whole_false_nodes':len(r['methods']['interval']['metrics']['false_positive_nodes'])})
(data/'index.json').write_text(json.dumps(index,separators=(',',':'))+'\n');shutil.copytree(ROOT/'results/cases',data/'cases',dirs_exist_ok=True);shutil.copyfile(ROOT/'results/summary.json',data/'summary.json')
for name in ['SOURCE_LEDGER.md','PROTOCOL.md','FINDINGS.md','SEAL.json']:shutil.copyfile(ROOT/name,site/name)
(site/'.nojekyll').touch();(site/'404.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Missing case · Branch Context</title><body style="font:18px system-ui;max-width:40rem;margin:12vh auto;padding:24px;background:#15252c;color:#f0f1e9"><h1>This case address is missing.</h1><p>Open a saved program from the case explorer.</p><a style="color:#d1e77b" href="/branch-context/">Return to Branch Context</a></body></html>')
print('Built',len(index),'saved cases')
