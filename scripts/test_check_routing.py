"""Synthetic evaluator fixtures, not observed Agent runs."""
import contextlib
import io
import json
import unittest

from check_routing import DEPTH, evaluate, load_cases, main


class RoutingTests(unittest.TestCase):
    def setUp(self):
        self.cases = load_cases()
        self.records = []
        for cid, c in self.cases.items():
            level = c['levels'][0]
            output = '\n'.join(c['literals'] + list(c['checks'].values()))
            self.records.append(dict(case_id=cid, level=level, depth=DEPTH[level],
                                     plan_count=0 if level is None else 1, delivery=c['delivery'],
                                     reads=c['topics'][:], output=output, evidence=c['checks'].copy()))

    def codes(self):
        return {i['code'] for i in evaluate(self.cases, self.records)['issues']}

    def test_positive_is_not_semantic_pass(self):
        r = evaluate(self.cases, self.records)
        self.assertEqual(r['status'], 'record_checks_passed')
        self.assertEqual(r['observed'], 10)
        self.assertTrue(r['semantic_review_required'])
        self.assertFalse(r['agent_execution_verified'])

    def test_missing_duplicate_unknown(self):
        self.records.pop()
        self.records.append(self.records[0])
        self.records.append(dict(case_id='unknown'))
        self.assertEqual(self.codes(), {'missing_case', 'unknown_or_duplicate_case'})

    def test_over_and_under_routing(self):
        self.records[2].update(level='L3', depth='project')
        self.records[4].update(level='L1', depth='compact')
        self.assertEqual(self.codes(), {'wrong_level'})

    def test_wrong_depth_and_repeated_plan(self):
        self.records[2].update(depth='full', plan_count=2)
        self.assertEqual(self.codes(), {'wrong_depth', 'wrong_plan_count'})

    def test_missing_specialty_and_unnecessary_read(self):
        self.records[1]['reads'] = ['technique-findings.md']
        self.assertEqual(self.codes(), {'missing_topic', 'unnecessary_maintenance_read'})

    def test_missing_literal_and_invented_evidence(self):
        self.records[0]['output'] = 'changed'
        self.assertEqual(self.codes(), {'missing_literal', 'missing_or_unlocated_evidence'})

    def test_wrong_delivery_and_compilation(self):
        self.records[3]['delivery'] = 'h3'
        self.records[3]['output'] += '\n===H3_PROMPT==='
        self.assertEqual(self.codes(), {'wrong_delivery', 'unexpected_h3_compilation'})

    def test_allowed_alternative_level(self):
        self.records[8].update(level='L3', depth='project')
        self.assertFalse(self.codes())

    def test_invalid_record(self):
        self.records[0]['reads'] = 'not a list'
        with self.assertRaises(ValueError):
            evaluate(self.cases, self.records)

    def test_export_omits_expectations(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            self.assertEqual(main(['--case', 'R03']), 0)
        self.assertEqual(set(json.loads(out.getvalue())[0]), {'id', 'entry', 'input'})


if __name__ == '__main__':
    unittest.main()
