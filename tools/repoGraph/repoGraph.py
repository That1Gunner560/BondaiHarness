#!/usr/bin/env python3
"""Build or explore a portable repository graph from the staged Git snapshot."""
from __future__ import annotations

import argparse
from collections import Counter, deque
import json
import os
from pathlib import Path
import sqlite3
import stat
import subprocess
import sys
import tempfile

# Build/check must never generate bytecode inside the target worktree.
sys.dont_write_bytecode = True

from catalog import git, inventory, publish, read_notes, record, snapshot, views
from graph import slug, tokens
from navigation import endpoints, region_lines
from settings import load_config, load_source_ids

DEFAULT_ROOT = Path(__file__).resolve().parents[2]
CACHE_NAME = "repo-graph-v1-index.sqlite3"
CACHE_APPLICATION_ID = 0x52475048  # RGPH
CACHE_SCHEMA_VERSION = 1
CACHE_SCHEMA = (
    "CREATE TABLE state(version TEXT NOT NULL)",
    "CREATE TABLE docs(id TEXT PRIMARY KEY, title TEXT, live INTEGER, data TEXT, body TEXT)",
    "CREATE TABLE topics(topic TEXT, id TEXT, PRIMARY KEY(topic,id)) WITHOUT ROWID",
    "CREATE TABLE edges(src TEXT, kind TEXT, dst TEXT, PRIMARY KEY(src,kind,dst)) WITHOUT ROWID",
    "CREATE INDEX reverse_edge ON edges(dst,kind,src)",
)
FTS_TABLES = {"terms", "terms_config", "terms_data", "terms_docsize", "terms_idx"}
FTS_HELP = ("this Python's SQLite lacks FTS5; use Python 3 with FTS5-enabled SQLite "
            "for queries, or browse repoGraph/index.md after build")


def add_repo_argument(parser):
    parser.add_argument("--repo", metavar="ROOT", type=Path, default=DEFAULT_ROOT,
                        help="Git worktree root (default: repository containing tools/repoGraph)")


def repo_root(path):
    root = path.expanduser().resolve(strict=True)
    if not root.is_dir():
        raise ValueError(f"not a repository directory: {root}")
    try:
        actual = Path(os.fsdecode(git(root, "rev-parse", "--show-toplevel").rstrip(b"\r\n"))).resolve(strict=True)
    except subprocess.CalledProcessError as error:
        raise ValueError(f"not a Git worktree root: {root}") from error
    if actual != root:
        raise ValueError(f"--repo must point to the Git worktree root: {actual}")
    return root


def regular_cache(path):
    try:
        info = path.lstat()
    except FileNotFoundError:
        return None
    if not stat.S_ISREG(info.st_mode) or info.st_nlink != 1:
        raise ValueError(f"unsafe cache file (not a private regular file): {path}")
    # Ignore access time: opening a cache read-only can still update atime.
    return (info.st_dev, info.st_ino, info.st_mode, info.st_size, info.st_mtime_ns, info.st_ctime_ns)


def assert_no_sidecars(path):
    for suffix in ("-journal", "-wal", "-shm"):
        sidecar = path.with_name(path.name + suffix)
        if os.path.lexists(sidecar):
            raise ValueError(f"unexpected cache sidecar; left untouched: {sidecar}")


def open_cache(path):
    assert_no_sidecars(path)
    if regular_cache(path) is None:
        return None, None
    db = sqlite3.connect(path.as_uri() + "?mode=ro&immutable=1", uri=True)
    db.row_factory = sqlite3.Row
    try:
        if (db.execute("PRAGMA application_id").fetchone()[0] != CACHE_APPLICATION_ID
                or db.execute("PRAGMA user_version").fetchone()[0] != CACHE_SCHEMA_VERSION):
            raise ValueError(f"unrecognized cache DB; left untouched: {path}")
        schema = {name: sql for name, sql in db.execute(
            "SELECT name,sql FROM sqlite_master WHERE sql IS NOT NULL"
        )}
        expected = dict(zip(("state", "docs", "topics", "edges", "reverse_edge"), CACHE_SCHEMA))
        if (set(schema) != set(expected) | FTS_TABLES
                or any(schema[key] != value for key, value in expected.items())
                or schema["terms"] not in {fts_sql(False), fts_sql(True)}):
            raise ValueError(f"unexpected cache schema; left untouched: {path}")
        versions = db.execute("SELECT version FROM state LIMIT 2").fetchall()
        if len(versions) != 1:
            raise ValueError(f"unexpected cache state; left untouched: {path}")
        return db, versions[0][0]
    except sqlite3.Error as error:
        db.close()
        raise ValueError(f"unreadable cache DB; left untouched: {path}: {error}") from error
    except BaseException:
        db.close()
        raise


def fts_sql(stemming):
    tokenizer = "porter unicode61" if stemming else "unicode61"
    return ("CREATE VIRTUAL TABLE terms USING fts5("
            f"title, aliases, topics, body, tokenize='{tokenizer}', content='')")


def build_cache(path, notes, version, stemming):
    db = sqlite3.connect(path)
    try:
        with db:
            for statement in CACHE_SCHEMA:
                db.execute(statement)
            try:
                db.execute(fts_sql(stemming))
            except sqlite3.OperationalError as error:
                if "no such module: fts5" in str(error).lower():
                    raise ValueError(FTS_HELP) from error
                raise
            db.execute(f"PRAGMA application_id={CACHE_APPLICATION_ID}")
            db.execute(f"PRAGMA user_version={CACHE_SCHEMA_VERSION}")
            for key in sorted(notes):
                note = notes[key]
                row = db.execute("INSERT INTO docs VALUES (?,?,?,?,?)",
                                 (key, note.title, note.live, json.dumps(record(note)), note.body))
                db.execute("INSERT INTO terms(rowid,title,aliases,topics,body) VALUES(?,?,?,?,?)",
                           (row.lastrowid, note.title, " ".join(note.aliases), " ".join(note.topics), note.body))
                db.executemany("INSERT INTO topics VALUES (?,?)", [(topic, key) for topic in note.topics])
                db.executemany("INSERT INTO edges VALUES (?,?,?)", [(key, rel, dst) for rel, dst in note.links])
            db.execute("INSERT INTO state VALUES (?)", (version,))
    finally:
        db.close()


def cache(root, items, version, config):
    """Read an owned immutable cache or build a replacement without editing any existing DB."""
    directory = Path(os.fsdecode(git(root, "rev-parse", "--absolute-git-dir").rstrip(b"\r\n")))
    if directory.is_symlink() or not directory.is_dir():
        raise ValueError(f"unsafe Git metadata directory for cache: {directory}")
    path = directory / CACHE_NAME
    original = regular_cache(path)
    db, cached = open_cache(path)
    if db is not None:
        if cached == version:
            return db
        db.close()
    notes, _ = read_notes(root, items, config)
    fd, temporary = tempfile.mkstemp(prefix=".repo-graph-cache-", suffix=".sqlite3", dir=directory)
    os.close(fd)
    temporary = Path(temporary)
    try:
        build_cache(temporary, notes, version, config["english_stemming"])
        # Don't replace a file that appeared or changed while this snapshot was built.
        latest = regular_cache(path)
        assert_no_sidecars(path)
        if latest != original:
            current, cached = open_cache(path)
            if current is not None:
                if cached == version:
                    return current
                current.close()
            raise ValueError("query cache changed during refresh; retry the query")
        temporary.replace(path)
    finally:
        temporary.unlink(missing_ok=True)
    db, cached = open_cache(path)
    if db is not None:
        if cached == version:
            return db
        db.close()
    raise ValueError("query cache changed during refresh; retry the query")


def find(db, query, topics, limit, history, regions=()):
    words = list(dict.fromkeys(tokens(query)))[:32]
    sql = "SELECT d.data FROM docs d"
    params, conditions = [], []
    if query.strip() and not words:
        return []
    if words:
        sql += " JOIN terms ON terms.rowid=d.rowid"
        conditions.append("terms MATCH ?")
        params.append(" OR ".join(f'"{word}"' for word in words))
    if not history:
        conditions.append("d.live=1")
    for topic in sorted(set(topics)):
        conditions.append("d.id IN (SELECT id FROM topics WHERE topic=?)")
        params.append(slug(topic))
    if regions:
        names = sorted({slug(region) for region in regions})
        for name in names:
            if not any_region(db, name, history):
                raise ValueError(f"unknown or inactive region {name!r}; omit --region for global search")
        placeholders = ",".join("?" for _ in names)
        conditions.append(f"d.id IN (SELECT id FROM topics WHERE topic IN ({placeholders}))")
        params.extend(names)
    if conditions:
        sql += " WHERE " + " AND ".join(conditions)
    if words:
        sql += " ORDER BY bm25(terms,3,4,2,1), d.id"
    else:
        sql += " ORDER BY d.title COLLATE NOCASE,d.id"
    return [json.loads(row[0]) for row in db.execute(sql + " LIMIT ?", (*params, limit))]



def any_region(db, topic, history):
    where = "" if history else " AND d.live=1"
    sql = "SELECT 1 FROM topics t JOIN docs d ON d.id=t.id WHERE t.topic=?" + where + " LIMIT 1"
    return db.execute(sql, (topic,)).fetchone() is not None


def region_packet(db, args):
    """Read scoped metadata from the local index and resolve boundary IDs exactly."""
    topic = slug(args.topic)
    condition = "" if args.history else " AND d.live=1"
    base = " FROM topics t JOIN docs d ON d.id=t.id WHERE t.topic=?" + condition
    total = db.execute("SELECT count(*)" + base, (topic,)).fetchone()[0]
    if not total:
        raise ValueError(f"unknown or inactive region {topic!r}; use route or global find")
    if not 0 <= args.offset <= total:
        raise ValueError(f"region offset must be between 0 and {total}")
    page = [json.loads(row[0]) for row in db.execute(
        "SELECT d.data" + base + " ORDER BY d.id LIMIT ? OFFSET ?",
        (topic, args.limit, args.offset))]
    records = {n["id"]: n for n in page}
    wanted = sorted((set().union(*(endpoints(n) for n in page)) - records.keys()) if page else set())
    for start in range(0, len(wanted), 400):
        batch = wanted[start:start + 400]
        placeholders = ",".join("?" for _ in batch)
        for row in db.execute(f"SELECT data FROM docs WHERE id IN ({placeholders})", batch):
            n = json.loads(row[0])
            records[n["id"]] = n
    def render(prefix):
        return "\n".join(region_lines(topic, prefix, records, total=total, offset=args.offset))
    full = render(page)
    if len((full + "\n").encode()) <= args.budget or not page:
        return full
    # Keep complete local rows AND all their portals together. The next offset
    # reports the actual page size, so a small byte cap need not lose evidence.
    fitted = None
    for count in range(1, len(page)):
        candidate = render(page[:count])
        if len((candidate + "\n").encode()) > args.budget:
            break
        fitted = candidate
    # If even a single member cannot fit, let the normal INCOMPLETE guard
    # signal that the caller needs a larger budget. Never silently drop edges.
    return fitted if fitted is not None else render(page[:1])


def route_hints(db, args):
    """Use the existing global lexical index for advisory region discovery.

    Do not gate evidence on a topic prediction. Return global matches as a
    direct bypass, and let users explicitly select an optional local scope.
    """
    hits = find(db, args.query, [], args.candidates, args.history)
    lines = ["Region suggestions only; no evidence is excluded. `find` is global unless --region is set."]
    if not hits:
        return "\n".join(lines + ["No global lexical matches. Try different terms or browse the routing directory."])
    scores, matches, examples = Counter(), Counter(), {}
    for rank, n in enumerate(hits, 1):
        for topic in n["topics"]:
            scores[topic] += 1 / rank
            matches[topic] += 1
            examples.setdefault(topic, n["id"])
    condition = "" if args.history else " AND d.live=1"
    lines.append("Suggested regions (ranked from global matches):")
    for topic in sorted(scores, key=lambda t: (-scores[t], t))[:args.limit]:
        size = db.execute("SELECT count(*) FROM topics t JOIN docs d ON d.id=t.id WHERE t.topic=?" + condition,
                          (topic,)).fetchone()[0]
        lines.append(f"{topic} · {matches[topic]} matching candidates · {size} records · e.g. {examples[topic]}")
    lines.append("Global matches (direct bypass):")
    lines.extend(summary(n) for n in hits[:5])
    return "\n".join(lines)

def context(db, key, history=False, related=False):
    """Closure is independent of optional similarity. Visit each ID once."""
    todo = deque([key])
    seen = set()
    while todo:
        i = todo.popleft()
        if i in seen:
            continue
        seen.add(i)
        row = db.execute("SELECT live,data,body FROM docs WHERE id=?", (i,)).fetchone()
        if not row:
            raise ValueError(f"unknown ID {i}")
        n = json.loads(row["data"])
        if not row["live"] and not history:
            if i == key:
                raise ValueError("inactive entry, use --history to inspect it")
            yield n, ""
            continue
        yield n, row["body"]
        for kind, dst in n["links"]:
            if kind in {"requires", "exceptWhen", "supportedBy", "contradicts"}:
                todo.append(dst)
        for kind, src in n["incoming"]:
            if kind == "contradicts":
                todo.append(src)
        if related and i == key:
            todo.extend(n["nearby"])


def summary(n):
    warn = " [check notices]" if n["warnings"] else ""
    return f'{n["id"]} · {n["title"][:140]} · {n["status"]}{warn} · {n["path"]}'


def exact_id(db, supplied, source_ids):
    """Resolve a registered S identifier without accepting fuzzy search aliases."""
    path = next((p for p, source in source_ids.items()
                 if supplied in {source, source.lower()}), None)
    if path is None:
        return supplied
    normalized = supplied.lower()
    if db.execute("SELECT 1 FROM docs WHERE id=?", (normalized,)).fetchone():
        return normalized
    # An explicitly authored canonical ID takes precedence. This lookup uses
    # metadata only and never returns a record outside the approved snapshot.
    for row in db.execute("SELECT id,data FROM docs"):
        if json.loads(row["data"])["path"] == path:
            return row["id"]
    return normalized


def packet(db, args, source_ids):
    """Stream a complete evidence packet without keeping every body in memory."""
    key = exact_id(db, args.id, source_ids)
    for index, (n, body) in enumerate(context(db, key, args.history, args.related)):
        if index:
            yield "\n"
        lines = [summary(n), f'blob {n["blob"]} · line {n["line"]} · {n["mode"]}']
        if n["scope"]:
            lines.append("scope " + n["scope"])
        lines.extend("! " + w for w in n["warnings"])
        for direction, field in (("→", "links"), ("←", "incoming")):
            lines.extend(f"{direction} {r} {i}" for r, i in n[field])
        if n["nearby"]:
            lines.append("similar (inferred) " + ", ".join(n["nearby"]))
        yield "\n".join(lines) + "\n"
        yield body.strip() + "\n"


def emit(chunks, budget, *, closed_only=False):
    """Count UTF-8 bytes, retain a bounded prefix, and flag an incomplete packet."""
    data = bytearray()
    total = 0
    for chunk in chunks:
        encoded = chunk.encode()
        total += len(encoded)
        room = budget - len(data)
        if room:
            data.extend(encoded[:room])
    if total > budget:
        marker = f"\n[INCOMPLETE · {total} bytes needed. Increase --budget before relying on this result.]\n".encode()
        # Region pages must never omit an evidence portal or emit partial JSON.
        prefix = b"" if closed_only else data[:budget - len(marker)].decode(errors="ignore").encode()
        sys.stdout.buffer.write(prefix + marker)
        return 2
    sys.stdout.buffer.write(data)
    return 0


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    add_repo_argument(cli)
    cmd = cli.add_subparsers(dest="command", required=True)
    cmd.add_parser("build", help="refresh repoGraph/ from the staged Git snapshot")
    cmd.add_parser("check", help="fail on stale generated output")
    search = cmd.add_parser("find", help="search globally or within explicit regions and topic intersections")
    search.add_argument("query", nargs="?", default="")
    search.add_argument("--topic", action="append", default=[])
    search.add_argument("--region", action="append", default=[], help="optional union of explicitly selected topic regions")
    search.add_argument("--limit", type=int, default=5)
    route = cmd.add_parser("route", help="suggest topic regions without suppressing global results")
    route.add_argument("query")
    route.add_argument("--candidates", type=int, default=20)
    route.add_argument("--limit", type=int, default=5)
    region = cmd.add_parser("region", help="show localized graph rows and exact boundary portals")
    region.add_argument("topic")
    region.add_argument("--limit", type=int, default=5)
    region.add_argument("--offset", type=int, default=0)
    show = cmd.add_parser("show", help="follow required evidence from an exact ID")
    show.add_argument("id")
    show.add_argument("--related", action="store_true", help="also open inferred neighbors of the seed")
    for action in (search, show, route, region):
        action.add_argument("--history", action="store_true", help="include retired and withdrawn entries")
        action.add_argument("--budget", type=int, default=4096, help="maximum UTF-8 output bytes")
    args = cli.parse_args()
    root = repo_root(args.repo)
    config = load_config(root)
    items = inventory(root, config)
    config["source_ids"] = load_source_ids(root, items)
    version = snapshot(items, config)
    if args.command in {"build", "check"}:
        notes, stats = read_notes(root, items, config)
        files = views(notes, stats, version)
        changes = publish(root, files, check=args.command == "check")
        print(f"{len(notes)} entries, {stats.get('related pairs retained', 0)} inferred pairs, "
              f"{sum(len(n.warnings) for n in notes.values())} notices, {changes} changed outputs")
        return int(args.command == "check" and changes > 0)
    if args.budget < 128:
        cli.error("--budget must be at least 128 bytes")
    if args.command in {"find", "route", "region"} and not 1 <= args.limit <= 1000:
        cli.error("--limit must be 1 to 1000")
    if args.command == "route" and not 1 <= args.candidates <= 1000:
        cli.error("--candidates must be 1 to 1000")
    db = cache(root, items, version, config)
    try:
        if args.command == "find":
            hits = find(db, args.query, args.topic, args.limit, args.history, args.region)
            output = "\n".join(map(summary, hits)) or ("No matches in selected regions. Omit --region to search globally."
                      if args.region else "No matches found.")
        elif args.command == "region":
            output = region_packet(db, args)
        elif args.command == "route":
            output = route_hints(db, args)
        else:
            return emit(packet(db, args, config["source_ids"]), args.budget)
        return emit((output + "\n",), args.budget, closed_only=args.command == "region")
    finally:
        db.close()


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (ValueError, OSError, sqlite3.Error, subprocess.CalledProcessError) as error:
        message = FTS_HELP if "no such module: fts5" in str(error).lower() else str(error)
        sys.exit(f"Repository graph error: {message}")
