"""Read the Git index without following links. Generate small GitHub views."""
from __future__ import annotations

from collections import defaultdict
from hashlib import sha256
from pathlib import Path, PurePosixPath
import html
import json
import posixpath
import re
import subprocess
import unicodedata
from urllib.parse import quote

from graph import LIMIT, TEXT, connect, parse
from navigation import REGION_HEADER, navigation_views, topic_filename
from settings import GIT_COMMAND, REGISTRY_PATH, git_env

GENERATED = "<!-- repo-graph-generated v1 -->"
GRAPH_HEADER = '{"format":"repo-graph-v1"}'
OUTPUT = "repoGraph"
SKIP_DIRS = {
    "node_modules", "vendor", "vendors", "third_party", "third-party",
    "__pycache__", "venv", "bower_components", "site-packages",
}
SKIP_ROOT_DIRS = {OUTPUT.casefold(), "build", "dist", "cache", "caches", "coverage"}
GOVERNANCE = {
    "readme", "agents", "agents.override", "claude", "gemini", "governance",
    "contributing", "security", "code_of_conduct", "code-of-conduct", "codeowners",
    "support", "development", "instructions", "maintainers", "license", "licence", "changelog",
    "copilot-instructions",
}
GOVERNANCE_EXT = {
    ".md", ".markdown", ".mdx", ".mdown", ".mkd", ".txt", ".rst", ".org", ".adoc",
    ".asciidoc", ".tex", ".html", ".htm", ".yaml", ".yml", ".json", ".jsonl", ".csv", ".tsv",
}
SECRET_STEMS = {
    "secret", "secrets", "credentials", "credential", "password", "passwords",
    "passwd", "keystore", "private-key", "private_key", "privatekey",
    "api-key", "api-keys", "api_key", "api_keys", "apikey", "apikeys",
    "access_token", "access-token", "token", "tokens", "oauth-token", "oauth_token",
    "service-account", "service_account", "id_rsa", "id_dsa", "id_ecdsa", "id_ed25519",
    "known_hosts",
}
SECRET_EXT = {
    ".pem", ".key", ".p12", ".pfx", ".ppk", ".jks", ".keystore", ".kdbx",
    ".asc", ".gpg", ".pkcs12", ".secret",
}


def git(root, *args):
    return subprocess.check_output([*GIT_COMMAND, *args], cwd=root, env=git_env())


def _within(path, prefixes):
    return any(path == prefix or path.startswith(prefix + "/") for prefix in prefixes)


def _excluded(path, config):
    if (_within(path, config["exclude"])
            or _within(path.casefold(), {
                "sources/owner", REGISTRY_PATH.casefold(), "governance",
                "collaboration", "tools/repograph",
            })):
        return True
    pieces = path.casefold().split("/")
    if any(part.startswith(".") for part in pieces) or any(part in SKIP_DIRS for part in pieces[:-1]):
        return True
    basename = pieces[-1]
    stem, suffix = posixpath.splitext(basename)
    return (
        (len(pieces) > 1 and pieces[0] in SKIP_ROOT_DIRS)
        or pieces[0] == OUTPUT.casefold()
        or basename in GOVERNANCE
        or (suffix in GOVERNANCE_EXT and stem in GOVERNANCE)
        or basename in SECRET_STEMS
        or stem in SECRET_STEMS
        or suffix in SECRET_EXT
    )


def inventory(root, config):
    items = []
    for raw in git(root, "ls-files", "--stage", "-z").split(b"\0"):
        if not raw:
            continue
        info, raw_path = raw.split(b"\t", 1)
        path = raw_path.decode("utf-8", errors="surrogateescape")
        if not _within(path, config["include"]) or _excluded(path, config):
            continue
        mode, blob, stage = info.decode("ascii").split()
        if stage != "0":
            raise ValueError(f"resolve Git conflict before indexing: {path!r}")
        if mode not in {"100644", "100755"}:
            continue
        try:
            path.encode("utf-8")
        except UnicodeEncodeError as exc:
            raise ValueError("included paths must be UTF-8") from exc
        if any(ord(c) < 32 or ord(c) == 127 for c in path):
            raise ValueError(f"invalid control character in included path: {path!r}")
        items.append((path, blob))
    return sorted(items)


def snapshot(items, config):
    digest = sha256(json.dumps({"items": sorted(items), "config": config},
                               ensure_ascii=True, sort_keys=True, separators=(",", ":")).encode())
    for name in ("repoGraph.py", "settings.py", "graph.py", "catalog.py", "navigation.py"):
        source = Path(__file__).with_name(name)
        if source.is_file():
            digest.update(name.encode() + b"\0" + sha256(source.read_bytes()).digest())
    return digest.hexdigest()


def read_notes(root, items, config):
    # Batch Git reads. A size check happens before loading any large object.
    notes = {}
    wanted = [(path, blob) for path, blob in items if PurePosixPath(path).suffix.lower() in TEXT]
    sizes = {}
    env = git_env()
    if wanted:
        unique_blobs = sorted({blob for _, blob in wanted})
        out = subprocess.check_output(
            [*GIT_COMMAND, "cat-file", "--batch-check=%(objectname) %(objecttype) %(objectsize)"],
            input="".join(blob + "\n" for blob in unique_blobs).encode(), cwd=root, env=env,
        )
        for row in out.decode("ascii").splitlines():
            parts = row.split()
            if len(parts) != 3 or parts[1] != "blob":
                raise ValueError(f"staged blob unavailable locally: {parts[0] if parts else 'unknown'}")
            blob, _, size = parts
            sizes[blob] = int(size)
        if sizes.keys() != set(unique_blobs):
            raise ValueError("incomplete response while reading staged blob sizes")
    with subprocess.Popen([*GIT_COMMAND, "cat-file", "--batch"],
                          cwd=root, env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE) as proc:
        try:
            for path, blob in items:
                data = None
                if PurePosixPath(path).suffix.lower() in TEXT and sizes[blob] <= LIMIT:
                    proc.stdin.write(blob.encode() + b"\n")
                    proc.stdin.flush()
                    obj, kind, length = proc.stdout.readline().decode().split()
                    if obj != blob or kind != "blob" or int(length) != sizes[blob]:
                        raise ValueError(f"unexpected Git response for {path}")
                    data = proc.stdout.read(int(length))
                    if proc.stdout.read(1) != b"\n":
                        raise ValueError(f"short Git read for {path}")
                try:
                    n = parse(path, blob, data, config)
                except ValueError as error:
                    raise ValueError(f"{path}: {error}") from error
                if n.id in notes:
                    raise ValueError(f"duplicate ID {n.id}: {notes[n.id].path} and {path}")
                notes[n.id] = n
        finally:
            proc.stdin.close()
    if proc.returncode:
        raise ValueError("git cat-file failed")
    for n in notes.values():
        source_id = config.get("source_ids", {}).get(n.path)
        if source_id and source_id.lower() in notes and notes[source_id.lower()].path != n.path:
            raise ValueError(f"duplicate ID {source_id.lower()}: {n.path} and {notes[source_id.lower()].path}")
    stats = connect(notes, config)
    return notes, stats


def esc(s):
    # Keep untrusted metadata in a plain, single-line navigation label.
    line = " ".join(s.split())
    line = "".join(ch for ch in line if unicodedata.category(ch) not in {"Cc", "Cf"})
    text = html.escape(line, quote=False)
    return re.sub(r"([\\`*_{}\[\]()|~!#])", r"\\\1", text)


def record(n):
    return dict(id=n.id, path=n.path, blob=n.blob, line=n.line, title=n.title,
                scope=n.scope, status=n.status, mode=n.mode, topics=n.topics,
                aliases=n.aliases, links=sorted(n.links), incoming=sorted(n.incoming),
                nearby=dict(sorted(n.nearby.items())), warnings=sorted(n.warnings))


def card(n, notes):
    target = "../../" + quote(n.path, safe="/")
    qualifiers = [n.status]
    if n.scope:
        qualifiers.append(esc(n.scope[:100]))
    if n.mode != "text":
        qualifiers.append(n.mode)
    if n.warnings:
        qualifiers.append("⚠ check report")
    title = esc(n.title[:125]) or n.id
    result = f"- [{title}]({target}) `{n.id}` · " + " · ".join(qualifiers)
    for direction, edges in [("→", n.links), ("←", n.incoming)]:
        # No limit on recorded links in the graph. Keep previews short on topic pages.
        for kind, other in sorted(edges)[:4]:
            result += f" · {direction} {kind} [{other}](../../{quote(notes[other].path, safe='/')})"
        if len(edges) > 4:
            result += f" · +{len(edges) - 4} more in graph"
    if n.nearby:
        result += " · similar " + ", ".join(
            f"[{other}](../../{quote(notes[other].path, safe='/')})"
            for other in sorted(n.nearby, key=lambda i: (-n.nearby[i], i)))
    return result


def views(notes, stats, version):
    """One compact row per membership. Source bodies are never copied into views."""
    files = {}
    topics = defaultdict(list)
    graph = [GRAPH_HEADER]
    records = {}
    issues, history = [], []
    for key in sorted(notes):
        n = notes[key]
        records[key] = record(n)
        graph.append(json.dumps(records[key], ensure_ascii=False, separators=(",", ":")))
        if n.live:
            for topic in n.topics:
                topics[topic].append(key)
        else:
            history.append(f"- [{esc(n.title[:125])}](../{quote(n.path, safe='/')}) · `{n.id}` · {n.status}")
        issues.extend(f"- `{key}` · {esc(message)}" for message in sorted(n.warnings))
    files["graph.jsonl"] = "\n".join(graph) + "\n"
    index = [GENERATED, "# Repository knowledge graph", "",
             f"{len(notes) - len(history)} current entries · {len(topics)} topics · {len(issues)} notices", "",
             "Choose a topic, then follow a source. Similarity is a search hint only. "
             "Check scope, status and exceptions before relying on a claim.", "",
             "[Routing directory](routes/index.md) · [Health and history](report.md) · [Graph records](graph.jsonl) · [Usage and metadata guide](../tools/repoGraph/guide.md)", ""]
    for name in sorted(topics):
        ids = topics[name]
        filename = topic_filename(name)
        index.append(f"- [{name}](topics/{quote(filename)}.md) · {len(ids)}")
        rows = [GENERATED, "# " + name, "", "[Routing directory](../routes/index.md) · [All topics](../index.md) · [Health](../report.md)",
                f"[Complete local graph and boundary portals](../regions/{quote(filename)}.jsonl)", "",
                "→ outgoing · ← incoming · similar = inferred", ""]
        rows.extend(card(notes[key], notes) for key in sorted(ids, key=lambda k: (notes[k].title.casefold(), k)))
        files[f"topics/{filename}.md"] = "\n".join(rows) + "\n"
    if not topics:
        index.append("No current documents. Stage a source under a configured include path to start.")
    files["index.md"] = "\n".join(index) + "\n"
    report = [GENERATED, "# Index health", "", "[Browse](index.md)", "",
              f"Input and builder fingerprint `{version}`", "",
              f"{len(notes)} records · {sum(n.mode != 'text' for n in notes.values())} metadata-only · "
              f"{sum(len(n.links) for n in notes.values())} directed links", "",
              "## Inference and pruning", "",
              "Counts describe this build. Source text and explicit links are never edited.", ""]
    report.extend(f"- {k} · {stats[k]}" for k in sorted(stats))
    if not stats:
        report.append("No candidates.")
    report.extend(["", "## Notices", "", *(issues or ["None."]), "", "## Inactive entries", "",
                   *(history or ["None."])])
    files["report.md"] = "\n".join(report) + "\n"
    files.update(navigation_views(records, GENERATED))
    return files


def _marker_for(key):
    if key == "graph.jsonl":
        return GRAPH_HEADER
    if key.startswith("regions/"):
        return REGION_HEADER
    return GENERATED


def publish(root, files, check=False):
    """Manage only marked outputs. Never traverse a symlink or overwrite a user note."""
    base = root / OUTPUT
    for folder in (base, base / "topics", base / "routes", base / "regions"):
        if folder.is_symlink() or (folder.exists() and not folder.is_dir()):
            raise ValueError(f"unsafe output directory: {folder}")
    for key, data in files.items():
        parts = key.split("/")
        if (
            key not in {"index.md", "report.md", "graph.jsonl"}
            and not (len(parts) == 2 and parts[0] in {"topics", "routes", "regions"}
                     and parts[1] not in {"", ".", ".."} and "\\" not in key and ":" not in key
                     and re.fullmatch(r"[a-z][a-zA-Z0-9]*\.(?:md|jsonl)", parts[1])
                     and key.endswith(".jsonl" if parts[0] == "regions" else ".md"))
        ):
            raise ValueError(f"invalid generated output path: {key!r}")
        expected = _marker_for(key)
        if not isinstance(data, str) or data.split("\n", 1)[0] != expected:
            raise ValueError(f"missing ownership marker: {key}")
    paths = {base / name for name in files}
    paths.update((base / "topics").glob("*.md"))
    paths.update((base / "routes").glob("*.md"))
    paths.update((base / "regions").glob("*.jsonl"))
    changes = []
    for path in sorted(paths):
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise ValueError(f"unsafe output file: {path}")
        key = path.relative_to(base).as_posix()
        previous = path.read_bytes() if path.exists() else None
        if previous is not None and previous.split(b"\n", 1)[0] != _marker_for(key).encode():
            if key in files:
                raise ValueError(f"unmarked file would be overwritten: {key}")
            continue
        current = files[key].encode() if key in files else None
        if current != previous:
            changes.append((path, current))
    if not check:
        import tempfile
        for path, data in changes:
            if data is None:
                path.unlink()
                continue
            path.parent.mkdir(parents=True, exist_ok=True)
            temp_path = None
            try:
                with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
                    temp_path = Path(temp.name)
                    temp.write(data)
                temp_path.chmod(0o644)
                temp_path.replace(path)
            finally:
                if temp_path is not None:
                    temp_path.unlink(missing_ok=True)
    return len(changes)
