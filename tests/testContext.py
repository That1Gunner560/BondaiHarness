"""Routing contracts for trusted local snapshots. No network or account writes."""
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from tools import context as router


class RoutingTests(unittest.TestCase):
    def test_all_routes_resolve_with_common_rules(self):
        routes = router.catalog()
        required = set("question cli connector offline inbox lead followUp claim edit governance "
                       "scout deepResearch allocation complete experiment review deep".split())
        self.assertTrue(required <= routes.keys())
        for name in routes:
            with self.subTest(name=name):
                blocks = router.assemble([name])
                self.assertEqual(next(iter(blocks)), "AGENTS.md")
                self.assertIn("read-only", blocks["AGENTS.md"])
                self.assertIn("permission", blocks["AGENTS.md"])

    def test_lead_is_complete_and_bounded(self):
        result = router.render(router.assemble(["lead"]))
        for field in ("investigationQuestion topicKeys baseCommit originatorId whyPromising "
                      "sources alreadyChecked nextSteps priority budgetUsed acceptanceCriteria").split():
            self.assertIn(f"`{field}`", result)
        for text in ("duplicate", "[researchLead] [high]", "--draft", "holds", "claims"):
            self.assertIn(text, result)
        for unrelated in ("## Append decisions", "## Research completion and stopping report",
                          "## Deep agent intake", "## Additional research allocation requests"):
            self.assertNotIn(unrelated, result)
        self.assertLess(len(result.encode()), 8000)

    def test_question_does_not_open_protocols(self):
        observed = []
        read = Path.read_text
        def trace(path, **kw):
            observed.append(path.name)
            return read(path, **kw)
        with patch.object(Path, "read_text", trace):
            router.assemble(["question"])
        self.assertEqual(sorted(observed), ["AGENTS.md", "routes.json"])

    def test_combination_deduplicates_and_adds_gates(self):
        text = router.render(router.assemble(["lead", "followUp", "inbox"]))
        self.assertEqual(text.count("## Shared lead queue"), 1)
        self.assertIn("awaitingOwnerPermission", text)
        self.assertIn("## Check new follow-ups and request permission", text)
        self.assertIn("## Select the next lead", text)

    def test_distinct_permissions_and_roles(self):
        view = lambda name: router.render(router.assemble([name]))
        self.assertIn("## Authorit", view("governance"))
        self.assertIn("## Team notices", view("governance"))
        self.assertIn("## Reserve work", view("scout"))
        self.assertNotIn("## Deep agent intake", view("scout"))
        self.assertIn("## Deep agent intake", view("deepResearch"))
        self.assertIn("deepAutoApproveAdditionalResearchRequests", view("allocation"))
        self.assertIn("allocationRequests", view("complete"))
        self.assertIn("explicit", view("connector"))
        self.assertIn("Independent".lower(), view("review").lower())

    def test_bad_routes_and_paths_fail_closed(self):
        for rules in ({"a":["@b"],"b":["@a"]}, {"a":["@missing"]},
                      {"a":["../private.md#x"]}, {"a":["docs/protocol.md#absent"]},
                      {"a":["/etc/passwd#x"]}, {"a":["! "]}):
            with self.assertRaises(ValueError):
                router.assemble(["a"], routes=rules)
        with self.assertRaises(ValueError):
            json.loads('{"a":["!first"],"a":["!shadow"]}', object_pairs_hook=router.unique)

    def test_headings_respect_fences_and_boundaries(self):
        text = "## Start\n~~~\n## Example\n~~~\n### Sub\nkeep\n## Next\nexclude"
        self.assertIn("keep", router.section(text, "Start"))
        self.assertNotIn("exclude", router.section(text, "Start"))
        for extra in ("\n## Start\nother", "\n~~~"):
            with self.assertRaises(ValueError):
                router.section(text + extra, "Start")

    def test_reuse_and_invalidation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            (root / "docs").mkdir()
            (root / "AGENTS.md").write_text("shared")
            src = root / "docs/rules.md"
            src.write_text("## Rule\nold\n## Other\nseparate")
            data = {"a":["docs/rules.md#Rule","!steady"]}
            def assemble():
                return router.assemble(["a"], root, data)
            before = router.render(assemble())
            have = re.findall(r" ([a-f0-9]{20})[]]", before)
            self.assertEqual(len(have), 3)
            self.assertNotIn("steady", router.render(assemble(), have))
            src.write_text("## Rule\nnew\n## Other\nseparate")
            after = router.render(assemble(), have)
            self.assertIn("new", after)
            self.assertIn("Refresh live checks", after)
            self.assertNotIn("steady", after)
            self.assertIn("steady", router.render(assemble()))

    def test_unknown_route_no_partial_instructions(self):
        result = subprocess.run([sys.executable, "tools/context.py", "lead", "unknown"],
                                cwd=router.ROOT, capture_output=True)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(result.stdout)
