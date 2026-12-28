"""Generate compact *historical* demonstration input from verified public rehearsal dossiers."""
import json,base64,hashlib,sys
from pathlib import Path
src=Path(sys.argv[1]); out=Path(sys.argv[2])
inv=json.loads((src/'inventory.json').read_text())
raw=(src/'followup.json.gz').read_bytes()
assert hashlib.sha256(raw).hexdigest()==inv['compressed_sha256']=='144a1e50f48290816045cc8104543903ac70d3c873fd9f217465b852a22b3ce1'
cases=[]
for f in sorted((src/'dossiers').glob('*.json')):
 d=json.loads(f.read_text()); r=d['raw_historical_row']; v=d['review']; a=[]
 for role,k in [('source_original','source'),('emitted_original','emitted')]:
  if r.get(k):
   z=r[k]; a.append(dict(role=role,format='QPY',edition=inv['versions']['qiskit'],b64=z['qpy_base64'],sha256=z['sha256'],size_bytes=len(base64.b64decode(z['qpy_base64']))))
 for i,k in enumerate(['source','emitted']):
  if r.get('projection'):
   z=r['projection'][k].encode(); a.append(dict(role=k+'_projection',format='OpenQASM 2',edition='2.0',b64=base64.b64encode(z).decode(),sha256=r['projection']['refs'][i].removeprefix('sha256:'),size_bytes=len(z)))
 cases.append(dict(id=r['id'],artifacts=a,domain=dict(source_qubits=r.get('source',{}).get('width'),emitted_qubits=r.get('emitted',{}).get('width'),source_ops=None,emitted_ops=None,recorded_outside=r['status']=='BLOCKED'), transform=r.get('transpile_options'),mapping=r.get('mapping'),semantic=dict(oracle=v['recorded_oracle'],direct=v['recorded_B'],wrapped=v['recorded_C'],criterion=inv['criterion']['id'],raw_available=bool(r.get('oracle') and r.get('B',{}).get('raw') and r.get('C',{}).get('raw'))),observation={k:r[k] for k in ('counts','shots','seed_simulator','parameters','baseline_console','baseline_seconds','score') if k in r},recorded=dict(disposition=v['historical_disposition'],outcome=v['review_outcome'],score=v['recorded_score'],published=v['recorded_score_published'],row_sha256=v['row_canonical_sha256'],reason=v['reason'])))
assert [c['id'] for c in cases]==inv['selected_ids']
obj=dict(schema='e7q.demo.intake.v1',engagement_id='public-rehearsal-2026-12-28',expected_case_ids=inv['selected_ids'],commitments=dict(request=None,completion=None),cases=cases,source=dict(commit=inv['source_commit'],path=inv['source_path'],compressed_sha256=inv['compressed_sha256'],versions=inv['versions'],limits=inv['limits']))
out.write_text(json.dumps(obj,separators=(',',':'),ensure_ascii=True)+'\n')
print(out.stat().st_size)
