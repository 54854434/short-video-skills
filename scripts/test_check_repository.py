"""Positive and negative fixtures; no external access or model generation."""
import contextlib
import io
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

from check_repository import CASES, H3_TESTS, REQUIRED, ROUTE, ROUTED, SENTINELS, inspect, main, run_tests


class RepositoryChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        for path in REQUIRED:
            self.write(path, '# Entry\n')
        for path in ROUTED:
            self.write(path, '[route](/' + ROUTE + ')\n')
        self.write(CASES, ''.join(f'| {case} Title | Task |\n' for case in sorted(SENTINELS)))

    def write(self, path, text):
        dest = self.root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(text, encoding='utf-8')

    def report(self):
        return inspect(self.root, [p.relative_to(self.root).as_posix() for p in self.root.rglob('*') if p.is_file()])

    def codes(self):
        return [x['code'] for x in self.report()['issues']]

    def test_valid_repository(self):
        self.assertEqual(self.report()['issues'], [])

    def test_relative_encoded_and_duplicate_heading(self):
        self.write('a/角色 图.md', '# 角色，设计\n## Repeat\n## Repeat\n')
        self.write('README.md', '[a](a/%E8%A7%92%E8%89%B2%20%E5%9B%BE.md#角色设计) [b](<a/角色 图.md#repeat-1>)\n')
        self.assertEqual(self.codes(), [])
        self.assertEqual(self.report()['counts']['heading_links'], 2)

    def test_broken_path_and_anchor(self):
        self.write('README.md', '# Home\n[x](gone.md) [y](#not-there)\n')
        self.assertCountEqual(self.codes(), ['missing_link', 'missing_heading'])

    def test_ignores_examples_and_external_urls(self):
        self.write('README.md', '```text\n[x](missing.md)\n```\n~~~\n[x](missing.md)\n~~~\n`[x](missing.md)`\n<!-- [x](missing.md) -->\n[x](https://example.com)\n')
        self.assertEqual(self.codes(), [])

    def test_deleted_target_breaks_unchanged_incoming_link(self):
        self.write('README.md', '[a](a.md)\n')
        self.write('a.md', '# A\n')
        self.assertEqual(self.codes(), [])
        (self.root / 'a.md').unlink()
        self.assertIn('missing_link', self.codes())

    def test_required_and_route(self):
        (self.root / 'MAINTENANCE.md').unlink()
        self.write(ROUTED[0], '# Missing route\n')
        self.assertCountEqual(self.codes(), ['missing_required_file', 'missing_route_link'])

    def test_cases(self):
        self.write(CASES, '| S02 Title |\n| S02 Again |\n')
        codes = self.codes()
        self.assertEqual(codes.count('duplicate_case'), 2)
        self.assertEqual(codes.count('missing_sentinel'), len(SENTINELS) - 1)

    def test_outside_link(self):
        self.write('README.md', '[x](../outside.md)\n')
        self.assertEqual(self.codes(), ['outside_link'])

    def test_runner_pass_fail_and_empty(self):
        passing = 'import unittest\nclass T(unittest.TestCase):\n    def test_ok(self): self.assertTrue(True)\n'
        self.write('scripts/test_sample.py', passing)
        self.write(H3_TESTS + '/test_check_h3_prompt.py', passing)
        self.assertEqual([x['status'] for x in run_tests(self.root)], ['passed', 'passed'])
        self.write('scripts/test_sample.py', passing.replace('True)', 'False)'))
        self.assertEqual([x['status'] for x in run_tests(self.root)], ['failed', 'passed'])
        self.write('scripts/test_sample.py', '# no tests\n')
        self.assertEqual(run_tests(self.root)[0]['status'], 'failed')

    def test_cli_invalid_root(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = main(['--root', str(self.root)])
        self.assertEqual(code, 2)
        self.assertEqual(json.loads(out.getvalue())['status'], 'input_error')

    def test_cli_static_exit_and_test_status(self):
        subprocess.run(['git', 'init', '-q', str(self.root)], check=True)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = main(['--root', str(self.root)])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(out.getvalue())['test_status'], 'not_requested')
        self.write('README.md', '[x](missing.md)\n')
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = main(['--root', str(self.root), '--run-tests'])
        self.assertEqual(code, 1)
        self.assertEqual(json.loads(out.getvalue())['test_status'], 'blocked_by_static')


if __name__ == '__main__':
    unittest.main()
