"""Entry-point tests for the Bonsai staged Git repository graph adapter."""
import json
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess
import sys
import tempfile
import unittest


TOOLS = Path(__file__).resolve().parents[1] / "tools" / "repoGraph"
if not TOOLS.is_dir():  # Also allow testing the standalone adapter before install.
    TOOLS = Path(__file__).resolve().parent
SOURCE = "sources/research/start.md"
OTHER = "docs/experiments/next.md"
OWNER = "sources/owner/private.md"
REGISTRY = "sources/registry.json"
CONFIG = "tools/repoGraph/config.json"
CACHE = ".git/repo-graph-v1-index.sqlite3"


class RepoGraphTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.run_git("init", "-q")
        installed = self.root / "tools/repoGraph"
        installed.mkdir(parents=True)
        for name in ("repoGraph.py", "settings.py", "graph.py", "catalog.py",
                     "navigation.py", "auditNavigation.py", "guide.md", "config.json"):
            shutil.copyfile(TOOLS / name, installed / name)
        self.config = json.loads((self.root / CONFIG).read_text())
        self.config.update(include=["sources/research", "docs/experiments"], exclude=[],
                           infer_related=False, topic_keywords={})
        self.write_json(CONFIG, self.config)
        self.write(SOURCE, "# Start\n\nalphaToken original.\n")
        self.write(OTHER, "# Next\n\nbetaToken original.\n")
        self.write(OWNER, "# Owner\n\nneverIndexOwner.\n")
        self.write("docs/experiments/AGENTS.md", "neverIndexGovernance\n")
        self.write("docs/experiments/.shadow.md", "neverIndexDotfile\n")
        self.write("governance/decisions.json", "immutable ledger\n")
        self.write_registry()
        self.run_git("add", ".")

    def run_git(self, *args):
        return subprocess.run(["git", "-C", str(self.root), *args],
                              text=True, capture_output=True, check=True).stdout

    def write(self, name, data):
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(data, encoding="utf-8")

    def write_json(self, name, data):
        self.write(name, json.dumps(data, ensure_ascii=False) + "\n")

    def write_registry(self, extra=(), *, source=SOURCE, source_id="S0123", next_id="S0456N01"):
        self.write_json(REGISTRY, [
            {"path": source, "id": source_id, "title": "neverIndexRegistryTitle"},
            {"path": OTHER, "id": next_id},
            {"path": OWNER, "id": "S0777", "kind": "owner"},
            {"path": "https://example.com/", "id": "S0778"},
            *extra,
        ])

    def note(self, file, data, content):
        self.write(file, "<!-- repo-graph\n" + json.dumps(data, ensure_ascii=False)
                   + "\n-->\n" + content + "\n")

    def cli(self, *args, script="repoGraph.py", code=0, external=False):
        entry = ((TOOLS if external else self.root / "tools/repoGraph") / script)
        selector = ["--repo", str(self.root)] if external else []
        result = subprocess.run([sys.executable, "-E", "-s", str(entry), *selector, *args],
                                cwd=self.root.parent, text=True, capture_output=True)
        self.assertEqual(result.returncode, code, result.stdout + result.stderr)
        return result.stdout + result.stderr

    def records(self):
        lines = (self.root / "repoGraph/graph.jsonl").read_text(encoding="utf-8").splitlines()
        self.assertEqual(json.loads(lines[0]), {"format": "repo-graph-v1"})
        return {v["path"]: v for v in map(json.loads, lines[1:])}

    def require_fts(self):
        with sqlite3.connect(":memory:") as db:
            try:
                db.execute("CREATE VIRTUAL TABLE probe USING fts5(x)")
            except sqlite3.OperationalError:
                self.skipTest("SQLite FTS5 unavailable in this Python")

    def test_layout_regions_routes_and_exact_closure(self):
        self.require_fts()
        topics = ["plain", "cross-topic", "con", "résumé", "123",
                  "topichash" + "a" * 24, *[f"facet{i}" for i in range(15)]]
        self.note(SOURCE, {"topics": topics, "links": {"requires": ["s0456n01"]}}, "# Start\nalphaToken")
        self.note(OTHER, {"topics": ["boundary"]}, "# Next\nbetaToken")
        self.run_git("add", SOURCE, OTHER)
        before = {p: (self.root / p).read_bytes()
                  for p in (SOURCE, OTHER, OWNER, REGISTRY, "governance/decisions.json")}
        index = self.run_git("ls-files", "--stage")
        self.cli("build")
        graph = self.root / "repoGraph"
        self.assertTrue((graph / "topics/plain.md").is_file())
        self.assertTrue(list((graph / "routes").glob("group*.md")))
        self.assertGreaterEqual(len(list((graph / "topics").glob("topicHash*.md"))), 4)
        for path in graph.rglob("*"):
            self.assertRegex(path.stem, r"^[a-z][a-zA-Z0-9]*$")
        for path in graph.rglob("*.md"):
            for url in re.findall(r"\]\(([^()]+)\)", path.read_text(encoding="utf-8")):
                self.assertTrue((path.parent / url).is_file(), (path, url))
        self.assertIn("0 changed outputs", self.cli("check", external=True))
        audit = json.loads(self.cli(script="auditNavigation.py"))
        self.assertEqual(audit["regions"], len(topics) + 1)
        self.assertEqual(audit["records"], 2)
        self.assertEqual(self.records()[SOURCE]["links"], [["requires", "s0456n01"]])
        region = [json.loads(line) for line in self.cli("region", "cross-topic").splitlines()]
        self.assertIn("s0456n01", [row.get("portal") for row in region])
        show = self.cli("show", "S0123")
        self.assertIn("alphaToken", show)
        self.assertIn("betaToken", show)
        self.assertIn("Global matches (direct bypass)", self.cli("route", "alphaToken"))
        self.assertEqual(before, {p: (self.root / p).read_bytes() for p in before})
        self.assertEqual(index, self.run_git("ls-files", "--stage"))

    def test_registry_scope_staging_stability_and_explicit_ids(self):
        self.require_fts()
        self.note(OTHER, {"id": "explicit-next", "aliases": ["original name"]}, "# Explicit")
        self.run_git("add", OTHER)
        self.cli("build")
        original = self.records()
        self.assertEqual(set(original), {SOURCE, OTHER})
        self.assertEqual(original[SOURCE]["id"], "s0123")
        self.assertEqual(original[SOURCE]["aliases"], ["S0123"])
        self.assertEqual(original[OTHER]["id"], "explicit-next")
        self.assertEqual(original[OTHER]["aliases"], ["S0456N01", "original name"])
        self.assertIn("explicit-next", self.cli("show", "S0456N01"))
        self.assertIn("s0123", self.cli("find", "S0123"))
        for query in ("neverIndexOwner", "neverIndexRegistryTitle", "unstagedReplacement"):
            self.assertIn("No matches found", self.cli("find", query))
        self.write(SOURCE, "# Start\n\nunstagedReplacement")
        self.write_registry(source_id="S0999")
        self.assertIn("0 changed outputs", self.cli("check"))
        self.assertIn("alphaToken", self.cli("show", "S0123"))
        self.write_registry(extra=[{"path": "sources/owner/unindexed.md", "id": "not in scope"}])
        self.run_git("add", REGISTRY)
        self.assertIn("0 changed outputs", self.cli("check"))
        new_source = "sources/research/moved.md"
        (self.root / SOURCE).rename(self.root / new_source)
        self.write_registry(source=new_source)
        self.run_git("add", "-A")
        self.cli("build")
        self.assertEqual(self.records()[new_source]["id"], "s0123")
        self.assertIn("unstagedReplacement", self.cli("show", "S0123"))

    def test_reject_collisions_and_invalid_paths_without_outputs(self):
        self.note(OTHER, {"id": "s0123"}, "# Conflicting explicit ID")
        self.run_git("add", OTHER)
        self.assertIn("duplicate ID", self.cli("build", code=1))
        self.assertFalse((self.root / "repoGraph").exists())
        for bad_path in ("../owner", "/sources", "docs//experiments", "docs/*"):
            with self.subTest(bad_path=bad_path):
                self.config["include"] = [bad_path]
                self.write_json(CONFIG, self.config)
                self.run_git("add", CONFIG)
                self.assertRegex(self.cli("build", code=1), "invalid include path|explicit relative paths")

    def test_safe_cache_and_rebuild(self):
        self.require_fts()
        self.cli("find", "alphaToken")
        cache = self.root / CACHE
        old = cache.read_bytes()
        self.write_registry(source_id="S0987")
        self.run_git("add", REGISTRY)
        self.assertIn("s0987", self.cli("find", "alphaToken"))
        self.assertNotEqual(old, cache.read_bytes())
        cache.unlink()
        owner = self.root / OWNER
        value = owner.read_bytes()
        cache.symlink_to(owner)
        self.assertIn("unsafe cache file", self.cli("find", "alphaToken", code=1))
        self.assertEqual(owner.read_bytes(), value)
        cache.unlink()
        cache.write_bytes(b"not our SQLite cache")
        self.assertIn("left untouched", self.cli("find", "alphaToken", code=1))
        self.assertEqual(cache.read_bytes(), b"not our SQLite cache")
        self.write("repoGraph/index.md", "Unmarked file.\n")
        self.assertIn("unmarked file", self.cli("build", code=1))
        self.assertEqual((self.root / "repoGraph/index.md").read_text(), "Unmarked file.\n")

    def test_registry_symlink_and_duplicate_mapping_fail_closed(self):
        registry = self.root / REGISTRY
        registry.unlink()
        registry.symlink_to(self.root / OWNER)
        self.run_git("add", REGISTRY)
        self.assertIn("regular, non-conflicted staged file", self.cli("build", code=1))
        registry.unlink()
        self.write_registry(extra=[{"path": SOURCE, "id": "S0998"}])
        self.run_git("add", REGISTRY)
        self.assertIn("duplicate scoped", self.cli("build", code=1))


if __name__ == "__main__":
    unittest.main()
