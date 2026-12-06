"""Validate handoff shape and semantic gates; never grants permissions."""
import argparse,json,sys
from pathlib import Path
from jsonschema import Draft202012Validator
ROOT=Path(__file__).resolve().parents[1]
def validate(data):
    schema=json.loads((ROOT/'integration/handoff.schema.json').read_text()); errors=[e.message for e in Draft202012Validator(schema).iter_errors(data)]
    if errors:return errors
    if not (ROOT/'skills'/data['skill']/'SKILL.md').is_file():errors.append('Unknown skill')
    ids=[c['id'] for c in data['checks']]
    if len(ids)!=len(set(ids)):errors.append('Duplicate check IDs')
    if data['outcome']=='verified' and (not any(c['required'] for c in data['checks']) or any(c['required'] and c['status']!='pass' for c in data['checks'])):errors.append('Verified outcome requires passing required checks')
    if data['authorization']=='read-only' and any(a['state'] in ('created','updated') for a in data['artifacts']):errors.append('Read-only handoff cannot claim written artifacts')
    return errors
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('file',type=Path);a=p.parse_args();errors=validate(json.loads(a.file.read_text()));print('\n'.join(errors) if errors else 'Handoff contract valid (not proof of authorization or evidence authenticity)');sys.exit(bool(errors))
