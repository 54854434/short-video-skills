"""Check recorded routing observations, never infer routing from user keywords."""
import argparse
import json
from pathlib import Path
import sys

CASES = Path(__file__).with_name('routing_cases.json')
DEPTH = {'L0': 'local', 'L1': 'compact', 'L2': 'full', 'L3': 'project', None: 'none'}


def load_cases(path=CASES):
    rows = json.loads(Path(path).read_text(encoding='utf-8'))
    if not isinstance(rows, list) or not rows:
        raise ValueError('empty case set')
    cases = {}
    for c in rows:
        if c['id'] in cases or not c['levels'] or any(x not in DEPTH for x in c['levels']):
            raise ValueError('duplicate case or invalid level')
        cases[c['id']] = c
    return cases


def evaluate(cases, records):
    if not isinstance(records, list):
        raise ValueError('observations must be a list')
    seen, issues = set(), []

    def fail(case_id, code, detail=''):
        issues.append(dict(case_id=case_id, code=code, detail=detail))

    for r in records:
        if not isinstance(r, dict) or not isinstance(r.get('case_id'), str):
            raise ValueError('invalid observation')
        cid = r['case_id']
        if cid not in cases or cid in seen:
            fail(cid, 'unknown_or_duplicate_case')
            continue
        seen.add(cid)
        c = cases[cid]
        level = r.get('level', 'missing')
        if level not in c['levels']:
            fail(cid, 'wrong_level')
        if level not in DEPTH or r.get('depth') != DEPTH[level]:
            fail(cid, 'wrong_depth')
        if type(r.get('plan_count')) is not int or r['plan_count'] != (0 if level is None else 1):
            fail(cid, 'wrong_plan_count')
        if r.get('delivery') != c['delivery']:
            fail(cid, 'wrong_delivery')
        reads = r.get('reads')
        if not isinstance(reads, list) or any(not isinstance(x, str) for x in reads):
            raise ValueError('reads must be a list of filenames')
        for topic in sorted(set(c['topics']) - set(reads)):
            fail(cid, 'missing_topic', topic)
        if level in ('L0', 'L1'):
            for topic in sorted(set(reads) & {'h3-regression-cases.md', 'technique-findings.md', 'h3-batch-production.md'}):
                fail(cid, 'unnecessary_maintenance_read', topic)
        output, evidence = r.get('output'), r.get('evidence')
        if not isinstance(output, str) or not output.strip() or not isinstance(evidence, dict):
            raise ValueError('output and evidence are required')
        for literal in c['literals']:
            if literal not in output:
                fail(cid, 'missing_literal', literal)
        if c['delivery'] == 'director' and ('===H3_PROMPT===' in output or 'integrated_multimodal_description:' in output):
            fail(cid, 'unexpected_h3_compilation')
        for key in c['checks']:
            quote = evidence.get(key)
            if not isinstance(quote, str) or not quote.strip() or quote not in output:
                fail(cid, 'missing_or_unlocated_evidence', key)
    for cid in sorted(set(cases) - seen):
        fail(cid, 'missing_case')
    return dict(status='failed' if issues else 'record_checks_passed', expected=len(cases),
                observed=len(seen), issues=issues, semantic_review_required=True,
                agent_execution_verified=False, media_validation='not_performed')


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--case', action='append')
    parser.add_argument('--observations', type=Path)
    args = parser.parse_args(argv)
    try:
        cases = load_cases()
        if args.case:
            cases = {cid: cases[cid] for cid in args.case}
        if args.observations is None:
            print(json.dumps([{k: c[k] for k in ('id', 'entry', 'input')} for c in cases.values()], ensure_ascii=False, indent=2))
            return 0
        report = evaluate(cases, json.loads(args.observations.read_text(encoding='utf-8')))
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps(dict(status='input_error', error=str(exc)), ensure_ascii=False))
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(bool(report['issues']))


if __name__ == '__main__':
    sys.exit(main())
