"""Exercise research intake without contacting GitHub or running an investigation."""
import io
import json
import unittest
from unittest.mock import patch

from tools import researchQueue as queue


def lead(number, level):
    return dict(number=number, title=f'[researchLead] [{level}] Which control?',
                state='open', body=f'- **priority** — {level} — affects the next decision')


class ResearchQueueTests(unittest.TestCase):
    def test_order_and_ties_ignore_listing_order(self):
        rows = [lead(1, 'low'), lead(15, 'high'), lead(3, 'normal'), lead(8, 'high')]
        for sample in [rows, rows[::-1]]:
            result, errors = queue.ranked(sample)
            self.assertEqual(errors, [])
            self.assertEqual([n for _, n, _ in result], [8, 15, 3, 1])

    def test_legacy_lead_stays_visible_but_new_draft_needs_tag(self):
        old = dict(lead(6, 'high'), title='[researchLead] Which controls?',
                   body='- **priority** — High, unnecessary resets may discard useful progress.')
        self.assertEqual(queue.priority(old), 'high')
        with self.assertRaisesRegex(ValueError, 'tag'):
            queue.priority(old, draft=True)

    def test_draft_and_reprioritization(self):
        for level in queue.LEVELS:
            issue = lead(7, level)
            self.assertEqual(queue.priority(issue, draft=True), level)
        with self.assertRaisesRegex(ValueError, 'disagree'):
            queue.priority(dict(lead(7, 'low'), title=lead(7, 'high')['title']), draft=True)

    def test_duplicate_priority_tags_never_count_as_the_question(self):
        for second in ['high', 'low', 'NORMAL']:
            row = dict(lead(9, 'high'), title=f'[researchLead] [high] [{second}] Which control?')
            with self.subTest(second=second):
                with self.assertRaisesRegex(ValueError, 'only one priority tag'):
                    queue.priority(row, draft=True)
                ordered, errors = queue.ranked([row])
                self.assertEqual(ordered, [])
                self.assertIn('#9 needs triage', errors[0])

    def test_invalid_entries_flagged_without_dropping_valid_leads(self):
        for body in [None, 'priority: high', '- **priority** — urgent — time sensitive',
                     'priority: high — first\npriority: low — second',
                     'some priority: high — text', 'priority: high —   ']:
            with self.subTest(body=body):
                ordered, errors = queue.ranked([dict(lead(1, 'high'), body=body), lead(2, 'low')])
                self.assertEqual([item[1] for item in ordered], [2])
                self.assertIn('#1 needs triage', errors[0])

    def test_only_open_leads(self):
        rows = [dict(lead(1, 'high'), state='closed'), dict(lead(2, 'high'), pull_request={}),
                dict(lead(3, 'high'), title='[experiment] E02'),
                dict(lead(4, 'high'), title='[researchNotifications] Digest')]
        self.assertEqual(queue.ranked(rows), ([], []))

    def test_duplicate_pages_do_not_silently_change_ranking(self):
        with self.assertRaisesRegex(ValueError, 'repeated'):
            queue.ranked([lead(1, 'low'), lead(1, 'high')])

    @patch('tools.researchQueue.subprocess.check_output')
    def test_paginated_get(self, run):
        run.return_value = json.dumps([[lead(1, 'normal')], [lead(7, 'high')]])
        ordered, errors = queue.ranked(queue.fetch())
        self.assertEqual([row[1] for row in ordered], [7, 1])
        self.assertFalse(errors)
        self.assertIn('--paginate', run.call_args.args[0])
        self.assertIn('GET', run.call_args.args[0])

    def test_stdin_is_offline_and_invalid_lead_returns_failure(self):
        issue = dict(lead(2, 'normal'), body='')
        with patch.object(queue, 'fetch', side_effect=AssertionError), \
             patch('sys.argv', ['researchQueue.py', '--stdin']), \
             patch('sys.stdin', io.StringIO(json.dumps([issue]))), \
             patch('sys.stdout', io.StringIO()), patch('sys.stderr', io.StringIO()) as errors:
            self.assertEqual(queue.main(), 1)
            self.assertIn('#2 needs triage', errors.getvalue())
