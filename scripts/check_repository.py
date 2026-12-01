"""Read-only repository maintenance checks; not a model or Markdown renderer."""
import argparse
from collections import Counter
import html
import json
from pathlib import Path
import re
import subprocess
import sys
import unicodedata
from urllib.parse import unquote

SKILLS = '.agents/skills/'
ROUTE = SKILLS + 'short-video-supervisor/references/execution-plan.md'
CASES = SKILLS + 'short-video-supervisor/references/h3-regression-cases.md'
H3_TESTS = SKILLS + 'h3-visual-prompting/scripts'
ROUTED = tuple(SKILLS + x + '/SKILL.md' for x in (
    'short-video-supervisor', 'video-scene-direction', 'h3-visual-prompting'))
REQUIRED = ('AGENTS.md', 'MAINTENANCE.md', 'PROJECT_STATUS.md', 'README.md',
            SKILLS + 'README.md', ROUTE, CASES, *ROUTED,
            SKILLS + 'short-video-production/SKILL.md',
            SKILLS + 'directordesk-h3-previs/SKILL.md',
            H3_TESTS + '/check_h3_prompt.py', H3_TESTS + '/compare_h3_prompts.py',
            H3_TESTS + '/test_check_h3_prompt.py', H3_TESTS + '/test_compare_h3_prompts.py')
SENTINELS = {'S02', 'F01', 'V01', 'V02', 'V04'}
LINK = re.compile(r'(?<!\\)\[[^\]\n]*\]\(\s*(?:<([^>\n]+)>|([^\s()]+?))(?:\s+["\'][^\n]*?["\'])?\s*\)')
INLINE_CODE = re.compile(r'(`+).*?\1')
FENCE = re.compile(r'^ {0,3}(`{3,}|~{3,})(.*)$')
HEADING = re.compile(r'^ {0,3}#{1,6}\s+(.+?)\s*$')
CASE = re.compile(r'^\s*\|\s*([A-Z][0-9]{2})\s+')


def visible_lines(text):
    """Ignore fenced code and HTML comments, preserve source line numbers."""
    text = re.sub(r'<!--.*?(?:-->|\Z)', lambda m: '\n' * m[0].count('\n'), text, flags=re.S)
    fence = None
    for number, line in enumerate(text.splitlines(), 1):
        match = FENCE.match(line)
        if fence:
            if match and match[1][0] == fence[0] and len(match[1]) >= len(fence) and not match[2].strip():
                fence = None
            continue
        if match:
            fence = match[1]
            continue
        if line.startswith(('    ', '\t')):
            continue
        yield number, line


def slug(heading):
    heading = re.sub(r'\s+#+\s*$', '', heading)
    heading = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', heading)
    heading = html.unescape(re.sub(r'<[^>]+>', '', heading)).lower()
    return ''.join('-' if c.isspace() else c for c in heading.strip()
                   if c.isspace() or c in '-_' or unicodedata.category(c)[0] in 'LNM')


def anchors(lines):
    used = set()
    for _, line in lines:
        match = HEADING.match(line)
        if match:
            base = slug(match[1])
            name, suffix = base, 0
            while name in used:
                suffix += 1
                name = f'{base}-{suffix}'
            used.add(name)
    return used


def inspect(root, paths):
    root = Path(root).resolve()
    present = set()
    issues, docs, route_links = [], {}, set()
    counts = {'markdown_files': 0, 'local_links': 0, 'heading_links': 0, 'regression_cases': 0}

    def issue(code, path, line=0, target=''):
        issues.append(dict(code=code, path=path, line=line, target=target))

    for name in sorted(set(paths)):
        path = root / name
        if not path.resolve().is_relative_to(root):
            issue('outside_repository', name)
            continue
        if path.is_file():
            present.add(name)
            if path.suffix.lower() == '.md':
                try:
                    docs[name] = list(visible_lines(path.read_text(encoding='utf-8')))
                except (OSError, UnicodeError):
                    issue('unreadable_markdown', name)
    for name in REQUIRED:
        if name not in present:
            issue('missing_required_file', name)
    headings = {name: anchors(lines) for name, lines in docs.items()}
    counts['markdown_files'] = len(docs)
    for name, lines in docs.items():
        for number, line in lines:
            for match in LINK.finditer(INLINE_CODE.sub('', line)):
                raw = match[1] or match[2]
                if re.match(r'^[a-zA-Z][a-zA-Z0-9+.-]*:|^//', raw):
                    continue
                counts['local_links'] += 1
                rel, _, fragment = raw.partition('#')
                rel, fragment = unquote(rel), unquote(fragment)
                target = ((root / rel.lstrip('/')) if rel.startswith('/') else
                          (root / name).parent / rel if rel else root / name).resolve()
                if not target.is_relative_to(root):
                    issue('outside_link', name, number, raw)
                    continue
                dest = target.relative_to(root).as_posix()
                if dest not in present and not any(p.startswith(dest + '/') for p in present) and dest != '.':
                    issue('missing_link', name, number, raw)
                    continue
                if fragment and dest in headings:
                    counts['heading_links'] += 1
                    if fragment not in headings[dest]:
                        issue('missing_heading', name, number, raw)
                        continue
                if dest == ROUTE:
                    route_links.add(name)
    for name in ROUTED:
        if name in docs and name not in route_links:
            issue('missing_route_link', name, target=ROUTE)
    ids = []
    for number, line in docs.get(CASES, []):
        match = CASE.match(line)
        if match:
            ids.append((match[1], number))
    counts['regression_cases'] = len(ids)
    frequencies = Counter(x for x, _ in ids)
    for case, number in ids:
        if frequencies[case] > 1:
            issue('duplicate_case', CASES, number, case)
    for case in sorted(SENTINELS - frequencies.keys()):
        issue('missing_sentinel', CASES, target=case)
    return {'counts': counts, 'issues': issues}


def git_paths(root):
    top = subprocess.run(['git', 'rev-parse', '--show-toplevel'], cwd=root,
                         check=True, capture_output=True, text=True).stdout.strip()
    if Path(top).resolve() != root:
        raise ValueError('--root must be the Git repository root')
    raw = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
                         cwd=root, check=True, capture_output=True).stdout
    return [p.decode('utf-8') for p in raw.split(b'\0') if p]


def run_tests(root):
    results = []
    for directory in ('scripts', H3_TESTS):
        cmd = [sys.executable, '-B', '-m', 'unittest', 'discover', '-s', directory, '-p', 'test_*.py', '-v']
        try:
            r = subprocess.run(cmd, cwd=root, capture_output=True, text=True, timeout=120)
            output = r.stdout + r.stderr
            count = re.search(r'^Ran (\d+) tests? in ', output, re.M)
            results.append(dict(directory=directory, status='passed' if r.returncode == 0 and count and int(count[1]) else 'failed',
                                returncode=r.returncode, output=output))
        except (OSError, subprocess.TimeoutExpired) as e:
            results.append(dict(directory=directory, status='failed', output=str(e)))
    return results


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root', type=Path, default=Path.cwd())
    parser.add_argument('--run-tests', action='store_true', help='Explicitly execute trusted local unit tests')
    args = parser.parse_args(argv)
    root = args.root.resolve()
    try:
        report = inspect(root, git_paths(root))
    except (OSError, ValueError, RuntimeError, subprocess.CalledProcessError) as e:
        print(json.dumps({'status': 'input_error', 'error': str(e)}, ensure_ascii=False))
        return 2
    report['tests'] = run_tests(root) if args.run_tests and not report['issues'] else []
    report['test_status'] = ('not_requested' if not args.run_tests else 'blocked_by_static' if report['issues'] else
                             'passed' if all(t['status'] == 'passed' for t in report['tests']) else 'failed')
    failed = bool(report['issues']) or report['test_status'] == 'failed'
    report['status'] = 'failed' if failed else 'passed'
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())
