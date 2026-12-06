#!/usr/bin/env python3
"""Fail-closed comparison of declared checks; does not execute or authenticate tests."""
import argparse
import json
import sys
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def id_set(value, name):
    require(isinstance(value, list) and all(nonempty(v) for v in value), f'{name}: invalid IDs')
    require(len(value) == len(set(value)), f'{name}: duplicate IDs')
    return set(value)


def validate(doc, label):
    require(isinstance(doc, dict) and nonempty(doc.get('environment_id')), f'{label}: missing environment ID')
    checks = doc.get('checks')
    require(isinstance(checks, list) and checks, f'{label}: missing checks')
    indexed = {}
    test_checks = 0
    for check in checks:
        require(isinstance(check, dict), f'{label}: invalid check')
        cid = check.get('id')
        require(nonempty(cid) and cid not in indexed, f'{label}: invalid or duplicate check ID')
        require(nonempty(check.get('command')) and nonempty(check.get('evidence')), f'{label}/{cid}: missing command or evidence reference')
        require(check.get('status') == 'pass' and type(check.get('exit_code')) is int and check['exit_code'] == 0, f'{label}/{cid}: check did not pass')
        test = check.get('tests')
        if 'tests' in check:
            test_checks += 1
            require(isinstance(test, dict), f'{label}/{cid}: invalid tests')
            for k in ('total', 'passed', 'failed', 'skipped'):
                require(type(test.get(k)) is int and test[k] >= 0, f'{label}/{cid}: invalid {k}')
            require(test['total'] == test['passed'] + test['failed'] + test['skipped'] and test['passed'] > 0 and test['failed'] == 0, f'{label}/{cid}: invalid or unsuccessful test totals')
            ids = id_set(test.get('ids'), f'{label}/{cid}/ids')
            skips = id_set(test.get('skipped_ids'), f'{label}/{cid}/skipped_ids')
            require(len(ids) == test['total'] and len(skips) == test['skipped'] and skips <= ids, f'{label}/{cid}: test identity/count mismatch')
        indexed[cid] = check
    require(test_checks > 0, f'{label}: no test check with identity evidence')
    return indexed


def compare(before, after):
    a, b = validate(before, 'baseline'), validate(after, 'current')
    require(before['environment_id'] == after['environment_id'], 'environment changed')
    require(a.keys() == b.keys(), 'check selection changed')
    for cid in a:
        x, y = a[cid], b[cid]
        require(x['command'] == y['command'], f'{cid}: command changed')
        require(('tests' in x) == ('tests' in y), f'{cid}: test evidence changed')
        if 'tests' in x:
            t, u = x['tests'], y['tests']
            require(set(t['ids']) == set(u['ids']), f'{cid}: test identities changed')
            require(set(u['skipped_ids']) <= set(t['skipped_ids']), f'{cid}: new skipped tests')
    return {'result': 'match', 'checks': len(a), 'limitation': 'Manifest comparison only. Review actual logs, contracts, coverage, authorization and rollback evidence independently.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('baseline', type=Path)
    parser.add_argument('current', type=Path)
    args = parser.parse_args()
    try:
        docs = [json.loads(path.read_text(encoding='utf-8')) for path in (args.baseline, args.current)]
        print(json.dumps(compare(*docs), indent=2))
        return 0
    except (OSError, ValueError) as e:
        print(json.dumps({'result': 'blocked', 'reason': str(e)}), file=sys.stderr)
        return 1


if __name__ == '__main__':
    sys.exit(main())
