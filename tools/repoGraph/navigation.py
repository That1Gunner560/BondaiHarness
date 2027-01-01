"""Disposable topic routing and localized adjacency views of canonical graph records.

No source bodies are duplicated. Routes are navigation hints, not evidence or access
control. A portal always identifies the canonical record outside a region.
"""
from __future__ import annotations

from collections import Counter, defaultdict
from hashlib import sha256
from heapq import heapify, heappop
from itertools import combinations
from math import sqrt
import json
import re
from urllib.parse import quote


REGION_HEADER = '{"format":"repo-graph-region-v1"}'
ROOT_LIMIT = 16
GROUP_LIMIT = 8
ROUTE_TAG_LIMIT = 16
NEIGHBOR_LIMIT = 4
INACTIVE = {"retired", "withdrawn"}
# Windows reserves these base filenames even with an extension.
DEVICE_NAMES = {"con", "prn", "aux", "nul"} | {
    prefix + digit for prefix in ("com", "lpt") for digit in "123456789¹²³"
}


def topic_filename(topic):
    # Reserve the hash namespace even on case-insensitive worktrees.
    if (topic not in DEVICE_NAMES and re.fullmatch(r"[a-z][a-z0-9]*", topic)
            and not re.fullmatch(r"topichash[0-9a-f]{24}", topic)):
        return topic
    return "topicHash" + sha256(topic.encode()).hexdigest()[:24]


def group_filename(key):
    if not re.fullmatch(r"g-[0-9a-f]{16}", key):
        raise ValueError("invalid routing group ID")
    return "group" + key[2:]


def compact(data):
    return json.dumps(data, ensure_ascii=False, separators=(",", ":"))


def live(record):
    return record["status"] not in INACTIVE


def endpoints(record):
    return {other for _, other in record["links"] + record["incoming"]} | set(record["nearby"])


def local_record(record):
    """Keep identity/version, scope and complete adjacency; omit empty optional fields.

    Unlike a canonical record this projection omits aliases: they remain in the
    global graph/search index. Absent links/incoming/nearby/warnings mean empty.
    """
    required = ("id", "path", "blob", "line", "title", "status", "mode", "topics")
    optional = ("scope", "links", "incoming", "nearby", "warnings")
    return {**{k: record[k] for k in required},
            **{k: record[k] for k in optional if record[k]}}


def portal_record(record):
    return {"portal": record["id"], **{k: record[k] for k in
            ("path", "blob", "line", "status", "mode", "topics")}}


def region_lines(topic, visible, records, *, total=None, offset=0, neighbors=()):
    """A page of a region. Fetch every distinct external endpoint by exact ID.

    `visible` are local records, in the requested order. `records` contains
    visible rows and any required canonical endpoint records. A portal may
    point to another page of this same region, or to a different region.
    """
    visible = list(visible)
    ids = {n["id"] for n in visible}
    external = set().union(*(endpoints(n) for n in visible)) - ids if visible else set()
    missing = external - records.keys()
    if missing:
        raise ValueError(f"missing portal records: {sorted(missing)}")
    total = len(visible) if total is None else total
    page_end = min(total, offset + len(visible))
    meta = {"topic": topic, "members": total, "offset": offset, "returned": len(visible),
            "portals": len(external), "next_offset": page_end if page_end < total else None}
    if neighbors:
        meta["related_topics"] = list(neighbors)
    return [REGION_HEADER, compact(meta),
            *(compact(local_record(n)) for n in visible),
            *(compact(portal_record(records[k])) for k in sorted(external))]


def membership(records):
    topics = defaultdict(set)
    for key, record in records.items():
        if live(record):
            for topic in record["topics"]:
                topics[topic].add(key)
    return dict(sorted(topics.items()))


def topic_affinities(records, members):
    """Co-membership and cross-record links inform routing, not asserted facts.

    Cap tags in this *hint construction only* to avoid quadratic work on a
    record with unusually many tags. All memberships/edges stay in the views.
    """
    counts = Counter()
    tags = {key: sorted(n["topics"])[:ROUTE_TAG_LIMIT] for key, n in records.items() if live(n)}
    for names in tags.values():
        for a, b in combinations(names, 2):
            counts[a, b] += 2
    seen = set()
    for key in sorted(tags):
        for other in sorted(endpoints(records[key])):
            if other == key or other not in tags:
                continue
            edge = tuple(sorted((key, other)))
            if edge in seen:
                continue
            seen.add(edge)
            for a in tags[key]:
                for b in tags[other]:
                    if a != b:
                        counts[tuple(sorted((a, b)))] += 1
    # Normalize to reduce the influence of very common topics.
    return {pair: value / sqrt(len(members[pair[0]]) * len(members[pair[1]]))
            for pair, value in sorted(counts.items())}


def group_level(nodes, weights):
    """Partition one routing level deterministically into small sibling groups.

    Prefer weighted neighbors, falling back to a size/ID ordered heap for
    disconnected components. No all-pairs similarity search is necessary.
    """
    remaining = set(nodes)
    heap = [(-len(nodes[key]["members"]), key) for key in nodes]
    heapify(heap)
    adj = defaultdict(dict)
    for (a, b), weight in weights.items():
        if a in nodes and b in nodes and a != b:
            adj[a][b] = adj[b][a] = weight

    def seed():
        while heap and heap[0][1] not in remaining:
            heappop(heap)
        return heap[0][1]

    parents, owner = {}, {}
    while remaining:
        child = seed()
        children, candidate_weights = [], Counter()
        while len(children) < GROUP_LIMIT and remaining:
            remaining.remove(child)
            children.append(child)
            for other, weight in adj[child].items():
                if other in remaining:
                    candidate_weights[other] += weight
            if not remaining or len(children) == GROUP_LIMIT:
                break
            options = [k for k in candidate_weights if k in remaining]
            child = (min(options, key=lambda k: (-candidate_weights[k], k))
                     if options else seed())
        children.sort()
        key = "g-" + sha256(compact(children).encode()).hexdigest()[:16]
        if key in parents:
            raise ValueError("routing group ID collision")
        parents[key] = {"children": children,
                        "topics": sorted({t for k in children for t in nodes[k]["topics"]}),
                        "members": set().union(*(nodes[k]["members"] for k in children))}
        owner.update((child, key) for child in children)
    new_weights = Counter()
    for (a, b), weight in sorted(weights.items()):
        if a in owner and b in owner and owner[a] != owner[b]:
            new_weights[tuple(sorted((owner[a], owner[b])))] += weight
    return parents, dict(new_weights)


def hierarchy(members, affinities):
    leaves = {"t:" + topic: {"topics": [topic], "members": ids, "children": []}
              for topic, ids in members.items()}
    nodes, level = dict(leaves), leaves
    weights = {("t:" + a, "t:" + b): w for (a, b), w in affinities.items()}
    depth = 1
    while len(level) > ROOT_LIMIT:
        level, weights = group_level(level, weights)
        if nodes.keys() & level.keys():
            raise ValueError("routing level ID collision")
        nodes.update(level)
        depth += 1
    return nodes, sorted(level), depth


def label(node, members):
    if len(node["topics"]) == 1:
        return node["topics"][0]
    names = sorted(node["topics"], key=lambda topic: (-len(members[topic]), topic))
    # Bound route labels even if topics are very long.
    title = " / ".join(t[:24] for t in names[:3])
    return title + (f" (+{len(names) - 3} topics)" if len(names) > 3 else "")


def navigation_views(records, marker):
    """Generate optional bounded route pages and complete topic-local graph views."""
    members = membership(records)
    if len({topic_filename(t).casefold() for t in members}) != len(members):
        raise ValueError("topic filename collision")
    affinity = topic_affinities(records, members)
    nodes, roots, depth = hierarchy(members, affinity)
    files, neighbors = {}, defaultdict(dict)
    for (a, b), weight in affinity.items():
        neighbors[a][b] = neighbors[b][a] = weight
    def child_line(key):
        node = nodes[key]
        if key.startswith("t:"):
            topic = key[2:]
            filename = quote(topic_filename(topic))
            return (f"- [{topic}](../topics/{filename}.md) · {len(node['members'])} records · "
                    f"[local graph](../regions/{filename}.jsonl)")
        return f"- [{label(node, members)}]({group_filename(key)}.md) · {len(node['topics'])} topics · {len(node['members'])} records"
    root = [marker, "# Routing directory", "", f"{len(members)} topic views · {depth} routing level(s)", "",
            "Optional shortcuts; direct topic lookup and global search remain available. "
            "Overlap is intentional; a route does not establish relevance or authority.", "",
            "[All topics](../index.md) · [Canonical graph](../graph.jsonl) · [Retrieval guide](../../tools/repoGraph/guide.md)", ""]
    root.extend(child_line(k) for k in roots)
    files["routes/index.md"] = "\n".join(root) + "\n"
    for key, node in sorted(nodes.items()):
        if key.startswith("t:"):
            continue
        page = [marker, "# " + label(node, members), "",
                f"{len(node['topics'])} topics · {len(node['members'])} unique records", "",
                "[Routing directory](index.md) · [All topics](../index.md)", "",
                *(child_line(k) for k in node["children"])]
        files[f"routes/{group_filename(key)}.md"] = "\n".join(page) + "\n"
    for topic, ids in members.items():
        hints = sorted(neighbors[topic], key=lambda other: (-neighbors[topic][other], other))[:NEIGHBOR_LIMIT]
        lines = region_lines(topic, (records[k] for k in sorted(ids)), records, neighbors=hints)
        files[f"regions/{topic_filename(topic)}.jsonl"] = "\n".join(lines) + "\n"
    return files
