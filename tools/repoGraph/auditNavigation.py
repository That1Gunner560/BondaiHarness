#!/usr/bin/env python3
"""Audit generated local views against the canonical graph without loading source bodies."""
import argparse
from collections import Counter, defaultdict
import json
import re
from statistics import median
import subprocess
import sys
from urllib.parse import unquote

sys.dont_write_bytecode = True

from catalog import GENERATED, GRAPH_HEADER, OUTPUT
from graph import slug
from navigation import GROUP_LIMIT, REGION_HEADER, ROOT_LIMIT, topic_filename
from repoGraph import add_repo_argument, repo_root

HEADER = json.loads(REGION_HEADER)


def read(path):
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"missing or unsafe generated file: {path}")
    return path.read_text(encoding="utf-8")


def audit(root):
    base = root / OUTPUT
    for directory in (base, base / "topics", base / "regions", base / "routes"):
        if directory.is_symlink() or (directory.exists() and not directory.is_dir()):
            raise ValueError(f"unsafe navigation directory: {directory}")
    graph_path = base / "graph.jsonl"
    graph = [json.loads(line) for line in read(graph_path).splitlines()]
    if not graph or graph.pop(0) != json.loads(GRAPH_HEADER):
        raise ValueError("invalid canonical graph header")
    records = {n["id"]: n for n in graph}
    if len(records) != len(graph):
        raise ValueError("duplicate canonical graph ID")
    topics = defaultdict(set)
    for n in graph:
        if n["status"] not in {"retired", "withdrawn"}:
            for topic in n["topics"]:
                if not isinstance(topic, str) or not topic or slug(topic) != topic:
                    raise ValueError("invalid canonical topic slug")
                topics[topic].add(n["id"])
    filenames = {topic_filename(t) for t in topics}
    if len({t.casefold() for t in filenames}) != len(topics):
        raise ValueError("topic filename collision")
    if topics and not (base / "regions").is_dir():
        raise ValueError("missing region directory")
    if not (base / "routes").is_dir():
        raise ValueError("missing routing directory")
    sizes, memberships, portals, adjacency = [], 0, 0, 0
    for topic, ids in sorted(topics.items()):
        path = base / "regions" / (topic_filename(topic) + ".jsonl")
        data = [json.loads(s) for s in read(path).splitlines()]
        if len(data) < 2 or data[0] != HEADER:
            raise ValueError(f"invalid region header: {topic}")
        meta, body = data[1], data[2:]
        local = {r["id"]: r for r in body if "id" in r}
        remote = {r["portal"]: r for r in body if "portal" in r}
        if len(local) + len(remote) != len(body) or set(local) != ids:
            raise ValueError(f"wrong or duplicate membership: {topic}")
        expected = set()
        for key in ids:
            n = records[key]
            expected |= {target for _, target in n["links"] + n["incoming"]} | set(n["nearby"])
            row = local[key]
            for field in ("path", "blob", "line", "title", "status", "mode", "topics"):
                if row.get(field) != n[field]:
                    raise ValueError(f"local identity mismatch: {topic}/{key}/{field}")
            for field, empty in (("scope", ""), ("links", []), ("incoming", []), ("nearby", {}), ("warnings", [])):
                if row.get(field, empty) != n[field]:
                    raise ValueError(f"local adjacency or metadata mismatch: {topic}/{key}/{field}")
            adjacency += len(n["links"]) + len(n["incoming"]) + len(n["nearby"])
        expected -= ids
        if set(remote) != expected:
            raise ValueError(f"missing or spurious boundary portals: {topic}")
        for key, row in remote.items():
            n = records[key]
            for field in ("path", "blob", "line", "status", "mode", "topics"):
                if row.get(field) != n[field]:
                    raise ValueError(f"portal metadata mismatch: {topic}/{key}/{field}")
        if (meta.get("topic") != topic or meta.get("members") != len(ids)
                or meta.get("returned") != len(ids) or meta.get("offset") != 0
                or meta.get("next_offset") is not None or meta.get("portals") != len(expected)):
            raise ValueError(f"bad region counts: {topic}")
        sizes.append(path.stat().st_size)
        memberships += len(local)
        portals += len(remote)
    for path in (base / "regions").glob("*.jsonl"):
        if path.is_symlink():
            raise ValueError(f"unsafe region file: {path}")
        if path.stem not in filenames and read(path).splitlines()[:1] == [REGION_HEADER]:
            raise ValueError(f"stale generated region: {path}")

    # Traverse only generated directory links; every topic must be reachable
    # exactly once. Group membership is navigation, never a fact filter.
    route_dir = base / "routes"
    seen, leaves, route_sizes = set(), Counter(), []
    queue = ["index.md"]
    while queue:
        name = queue.pop()
        if name in seen:
            raise ValueError(f"repeated or cyclic routing group: {name}")
        seen.add(name)
        path = route_dir / name
        text = read(path)
        if not text.startswith(GENERATED + "\n"):
            raise ValueError(f"unmarked route: {name}")
        children = re.findall(r"^\s*- \[[^\n]+?\]\((group[0-9a-f]{16}\.md)\)", text, re.M)
        leaf_names = [unquote(t) for t in re.findall(r"^\s*- \[[^\n]+?\]\(\.\./topics/([^/\n]+)\.md\)", text, re.M)]
        if len(children) + len(leaf_names) > (ROOT_LIMIT if name == "index.md" else GROUP_LIMIT):
            raise ValueError(f"routing fan-out exceeds its bound: {name}")
        queue.extend(children)
        leaves.update(leaf_names)
        route_sizes.append(path.stat().st_size)
    if leaves != Counter({t: 1 for t in filenames}):
        raise ValueError("routing directory omits or duplicates topics")
    topic_dir = base / "topics"
    for topic in topics:
        if not read(topic_dir / (topic_filename(topic) + ".md")).startswith(GENERATED + "\n"):
            raise ValueError(f"unmarked topic page: {topic}")
    for path in topic_dir.glob("*.md"):
        if path.is_symlink():
            raise ValueError(f"unsafe topic file: {path}")
        if path.stem not in filenames and read(path).startswith(GENERATED + "\n"):
            raise ValueError(f"stale generated topic: {path}")
    for path in route_dir.glob("*.md"):
        if path.is_symlink():
            raise ValueError(f"unsafe route file: {path}")
        if path.name not in seen and read(path).startswith(GENERATED + "\n"):
            raise ValueError(f"stale generated route: {path}")
    return dict(records=len(records), regions=len(topics), memberships=memberships, portals=portals,
                adjacency=adjacency, graph_bytes=graph_path.stat().st_size,
                median_region_bytes=int(median(sizes)) if sizes else 0,
                max_region_bytes=max(sizes, default=0), region_bytes=sum(sizes),
                routes=len(seen), root_bytes=(route_dir / "index.md").stat().st_size,
                max_route_bytes=max(route_sizes), route_bytes=sum(route_sizes))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    add_repo_argument(parser)
    args = parser.parse_args()
    print(json.dumps(audit(repo_root(args.repo)), indent=2))


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, KeyError, TypeError, subprocess.CalledProcessError) as error:
        sys.exit(f"Navigation audit failed: {error}")
