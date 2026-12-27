"""Check a proposed lead or list open research leads in priority order. Read only."""
import argparse
import json
import re
import subprocess
import sys

if __package__:
    from .team import REPO
else:
    from team import REPO

PREFIX = '[researchLead]'
LEVELS = ('high', 'normal', 'low')
# Accept the older body-only form as well as Markdown bold or code field names.
FIELD = re.compile(r'^\s*(?:[-*]\s+)?(?:\*\*priority\*\*|`priority`|priority)\s*'
                   r'(?:—|:|-)\s*(.*)$', re.I)
VALUE = re.compile(r'(high|normal|low)\s*(?:—|,|:|-)\s*(\S.*)', re.I)


def priority(issue, *, draft=False):
    title = issue['title']
    if not title.startswith(PREFIX + ' '):
        raise ValueError('expected [researchLead] title')
    rest = title[len(PREFIX):].strip()
    tag = re.match(r'^\[([^\]]*)\]\s*', rest)
    if draft and not tag:
        raise ValueError('include the priority tag in the title')
    question = rest[tag.end():].strip() if tag else rest
    if re.match(r'^\[(high|normal|low)\]', question, re.I):
        raise ValueError('use only one priority tag in the title')
    if not question:
        raise ValueError('missing question')
    fields = [m[1] for line in (issue.get('body') or '').splitlines()
              if (m := FIELD.match(line))]
    if len(fields) != 1 or not (match := VALUE.fullmatch(fields[0])):
        raise ValueError('supply one priority with high, normal or low and a reason')
    level = match[1].lower()
    if tag and tag[1].lower() != level:
        raise ValueError('title and body priorities disagree')
    return level


def ranked(issues):
    """Order candidates for human/agent intake. Eligibility is checked separately."""
    ordered, errors, seen = [], [], set()
    for issue in issues:
        if ('pull_request' in issue or issue['state'].lower() != 'open'
                or not issue['title'].startswith(PREFIX)):
            continue
        number = issue['number']
        if type(number) is not int or number <= 0 or number in seen:
            raise ValueError('invalid or repeated issue number, refresh the queue')
        seen.add(number)
        try:
            level = priority(issue)
        except ValueError as exc:
            errors.append(f'#{number} needs triage — {exc}')
            continue
        ordered.append((level, number, issue['title']))
    ordered.sort(key=lambda row: (LEVELS.index(row[0]), row[1]))
    return ordered, errors


def fetch():
    pages = json.loads(subprocess.check_output([
        'gh', 'api', '--method', 'GET', '--paginate', '--slurp',
        f'repos/{REPO}/issues?state=open&per_page=100&sort=created&direction=asc'
    ]))
    if not isinstance(pages, list) or not all(isinstance(page, list) for page in pages):
        raise ValueError('unexpected GitHub issue pages')
    return [issue for page in pages for issue in page]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group()
    source.add_argument('--stdin', action='store_true', help='read an array of GitHub issues')
    source.add_argument('--draft', action='store_true', help='check a JSON title and body on stdin')
    args = parser.parse_args()
    if args.draft:
        print(priority(json.load(sys.stdin), draft=True))
        return 0
    issues = json.load(sys.stdin) if args.stdin else fetch()
    if not isinstance(issues, list):
        raise ValueError('expected an issue array')
    ordered, errors = ranked(issues)
    for error in errors:
        print(error, file=sys.stderr)
    print('Priority order only. Check authorization, budget, holds and claims before selection.')
    for level, number, title in ordered:
        print(f'{level:6}  #{number}  {ascii(title)}')
    return 1 if errors else 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (ValueError, KeyError, TypeError, AttributeError, OSError, subprocess.CalledProcessError) as exc:
        sys.exit(f'Queue unavailable — {exc}')
