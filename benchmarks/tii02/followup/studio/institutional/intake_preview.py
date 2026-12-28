"""Read-only historical intake preview, NOT a production admission gate.
Input: previously verified E7Q rehearsal dossiers. No circuit parsing or execution.
"""
import argparse,json
from pathlib import Path
from collections import Counter

OBS=('counts','shots','seed_simulator','parameters','baseline_console','baseline_seconds','score')
SEM=('source','emitted','projection','mapping','oracle','B','C','transpile_options')
def preview(d):
    row=d['raw_historical_row']
    missing_obs=[k for k in OBS if row.get(k) is None]
    missing_sem=[k for k in SEM if row.get(k) is None]
    # Blocked placeholders in B/C are not raw checker observations.
    if row.get('status')=='BLOCKED':
        missing_sem.extend(k for k in ('B_raw','C_raw') if row.get(k) is not None)
    integrity='INTEGRITY_MISMATCH' if d['review']['mismatches'] else 'AVAILABLE_CHECKS_MATCH'
    return {'id':row['id'],'integrity':integrity,'missing_observation_fields':missing_obs,
            'missing_semantic_fields':missing_sem,'domain':'RECORDED_OUT_OF_DOMAIN' if row.get('status')=='BLOCKED' else 'OP_CEILING_NOT_INDEPENDENTLY_RECOMPUTED',
            'authority':'AUTHORITY_BLOCKED','new_claim':'WITHHELD',
            'historical_disposition':d['review']['historical_disposition']}
def main():
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('dossiers',type=Path);args=parser.parse_args()
    rows=[preview(json.loads(f.read_text())) for f in sorted(args.dossiers.glob('*.json'))]
    if not rows or len({r['id'] for r in rows})!=len(rows):raise SystemExit('empty or duplicate case IDs')
    print(json.dumps({'scope':'historical field presence only; NOT schema/semantic/authority verification',
        'cases':len(rows),'observation_gaps':sum(bool(r['missing_observation_fields']) for r in rows),
        'semantic_field_gaps':sum(bool(r['missing_semantic_fields']) for r in rows),
        'domain':dict(Counter(r['domain'] for r in rows)), 'new_claims':dict(Counter(r['new_claim'] for r in rows)), 'rows':rows},indent=2))
if __name__=='__main__':main()
