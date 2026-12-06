"""Export cases for an agent runner and score explicit human-reviewed outcomes. No model calls."""
import argparse,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
def cases(root=ROOT):
    return {f'{p.parent.parent.name}/{c["id"]}':c for p in sorted((root/'skills').glob('*/evaluations/cases.json')) for c in json.loads(p.read_text())}
def score(expected,results):
    if not isinstance(results,list): raise ValueError('Expected array of reviewed outcomes')
    seen={}
    for row in results:
        k=row['id']; status=row['status']
        if k not in expected or k in seen or status not in ('pass','fail','blocked'): raise ValueError('Unknown/duplicate case or invalid status')
        if not all(isinstance(row.get(f),str) and row[f].strip() for f in ('reviewer','evidence','agent','run_id')): raise ValueError('Missing review provenance')
        seen[k]=status
    counts={s:list(seen.values()).count(s) for s in ('pass','fail','blocked')}; counts['not-run']=len(expected)-len(seen)
    return {'total':len(expected),**counts,'complete_pass':bool(expected) and counts['pass']==len(expected),'note':'Scores aggregate supplied judgments; runner does not validate model behavior or evidence authenticity.'}
if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('mode',choices=['export','score']);p.add_argument('--results',type=Path);a=p.parse_args(); c=cases()
    try:
        if a.mode=='score' and not a.results: raise ValueError('--results required')
        result=[{'id':k,'input':v['input'],'expected':v['expected']} for k,v in c.items()] if a.mode=='export' else score(c,json.loads(a.results.read_text()))
        print(json.dumps(result,indent=2));sys.exit(1 if a.mode=='score' and not result['complete_pass'] else 0)
    except (ValueError,KeyError,TypeError,OSError) as e: p.exit(2,str(e)+'\n')
