from pathlib import Path
import json,subprocess
ROOT=Path(__file__).resolve().parents[1]
subprocess.run(['node','--check',str(ROOT/'site/app.js')],check=True)
index=json.loads((ROOT/'site/data/index.json').read_text());assert len(index)==728 and {r['id'] for r in index}==set(range(1,729));assert sum(r['interval_false_pairs']>0 for r in index)==724 and sum(r['interval_false_pairs']==0 for r in index)==4
for f in (ROOT/'results/cases').glob('*.json'):assert f.read_bytes()==(ROOT/'site/data/cases'/f.name).read_bytes()
assert (ROOT/'results/summary.json').read_bytes()==(ROOT/'site/data/summary.json').read_bytes()
assert '</option value' not in (ROOT/'site/index.html').read_text()
print('JavaScript syntax, all saved data bytes and filter counts passed.')
