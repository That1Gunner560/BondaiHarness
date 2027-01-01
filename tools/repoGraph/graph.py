"""Format-independent graph construction. Inputs are data, never executable."""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass, field
from functools import lru_cache
from hashlib import sha256
from itertools import combinations
from math import log, sqrt
from pathlib import PurePosixPath
import json
import posixpath
import re
import unicodedata
from urllib.parse import unquote, urlsplit


TEXT = {".md", ".mdx", ".markdown", ".txt", ".rst", ".org", ".adoc", ".tex",
        ".json", ".jsonl", ".csv", ".tsv", ".yaml", ".yml", ".html", ".htm"}
LIMIT = 2 * 1024 * 1024
RELATIONS = {"supportedBy", "requires", "exceptWhen", "contradicts", "supersedes",
             "evaluatedBy", "reports", "relatedTo", "cites"}
STATES = {"active", "proposed", "unverified", "retired", "withdrawn"}
ID = re.compile(r"[a-z0-9][a-z0-9_-]{0,79}")
WORD = re.compile(r"[^\W_]+", re.UNICODE)
STOP = set("""the and for has have was with that this are from were can may one two all its
not into when also will these than use using used their you your both each out over any what
how who why they then such same which only without more other some our about but new between
should there does under instead through here very had been after before those just most make
https http www com org github markdown html before any them him her has its which another
those just every change check doing compare thing whether already these results they could both""".split())
THRESHOLD, MAX_NEIGHBORS, MAX_POSTINGS = .24, 3, 64


def tokens(s):
    return WORD.findall(unicodedata.normalize("NFC", s.casefold()))


def slug(s):
    return "-".join(tokens(s))[:64].encode("utf-8")[:230].decode("utf-8", "ignore").strip("-")


def valid_string(value):
    return (isinstance(value, str) and bool(value.strip()) and
            "\x00" not in value and
            not re.search(r"[\ud800-\udfff]", value))


def strings(value, key):
    if not isinstance(value, list) or not all(valid_string(x) for x in value):
        raise ValueError(f"{key} must be a list of nonempty strings")
    return sorted({x.strip() for x in value})


def unique_object(items):
    obj = dict(items)
    if len(obj) != len(items):
        raise ValueError("duplicate metadata key")
    return obj


@dataclass
class Note:
    id: str
    path: str
    blob: str
    title: str
    topics: list[str]
    aliases: list[str]
    scope: str
    status: str
    body: str
    line: int
    mode: str
    declared: dict[str, list[str]]
    links: set[tuple[str, str]] = field(default_factory=set)
    incoming: set[tuple[str, str]] = field(default_factory=set)
    nearby: dict[str, float] = field(default_factory=dict)
    warnings: set[str] = field(default_factory=set)

    @property
    def live(self):
        return self.status not in {"retired", "withdrawn"}


@lru_cache(maxsize=2048)
def _literal_phrase(phrase):
    return re.compile(r"(?<!\w)" + re.escape(phrase) + r"(?!\w)")


def classify(path, title, body, config):
    # Folder names are a generic fallback. Explicit authored topics override
    # all guesses, including literal rules supplied in the staged config.
    parts = PurePosixPath(path).parts
    folders = {"notes", "sources", "data", "inbox", "content", "assets", "docs", "documents"}
    folder = next((slug(p) for p in reversed(parts[:-1])
                   if p.casefold() not in folders and not re.fullmatch("[0-9a-f]{2}", p)
                   and slug(p)), None)
    head = " ".join(title.casefold().split())
    # Bonsai reports share administrative completion footers and linked experiment IDs.
    # Classify substantive content; the full original body remains searchable.
    substantive = re.split(r"(?im)^\s*(?:researchStatus|stopReason|budgetUsed|remainingWork|experimentProposals|followUpLeads|allocationRequests)\s*:", body, maxsplit=1)[0]
    sample = " ".join(substantive[:12000].casefold().split())
    scores = {}
    for topic, phrases in config.get("topic_keywords", {}).items():
        patterns = [_literal_phrase(phrase) for phrase in phrases]
        points = 8 * sum(bool(pat.search(head)) for pat in patterns)
        points += min(3, sum(bool(pat.search(sample)) for pat in patterns))
        if points:
            scores[topic] = points
    result = sorted(scores, key=lambda t: (-scores[t], t))[:3]
    if folder:
        result.append(folder)
    if not result and len(parts) > 1 and slug(parts[-2]):
        result.append(slug(parts[-2]))
    return sorted(set(result)) or ["general"]


def parse(path, blob, data, config=None):
    p = PurePosixPath(path)
    mode, body, line, meta = "text", "", 1, {}
    if data is None:
        mode = "metadata-only"
    else:
        try:
            body = data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")
        except UnicodeDecodeError:
            mode = "metadata-only"
        if "\x00" in body or body.startswith("version https://git-lfs.github.com/spec/"):
            mode, body = "metadata-only", ""
    if re.match(r"\s*<!--\s*(?:repo-graph|archive)\s", body):
        header, end, rest = body.partition("-->")
        if not end:
            raise ValueError("unterminated repo-graph metadata header")
        try:
            meta = json.loads(re.sub(r"^\s*<!--\s*(?:repo-graph|archive)\s+", "", header),
                              object_pairs_hook=unique_object)
        except RecursionError as exc:
            raise ValueError("repo-graph metadata is nested too deeply") from exc
        if not isinstance(meta, dict):
            raise ValueError("repo-graph metadata header must contain a JSON object")
        extra = set(meta) - {"id", "title", "topics", "scope", "aliases", "status", "links"}
        if extra:
            raise ValueError(f"unknown metadata fields: {sorted(extra)}")
        line += header.count("\n") + int(rest.startswith("\n"))
        body = rest.removeprefix("\n")
    for k in ("id", "title", "scope", "status"):
        if k in meta and not valid_string(meta[k]):
            raise ValueError(f"invalid {k}")
    source_id = (config or {}).get("source_ids", {}).get(path)
    default_id = source_id.lower() if source_id else "n-" + sha256(path.encode()).hexdigest()[:16]
    key = meta.get("id", default_id)
    if not ID.fullmatch(key):
        raise ValueError(f"invalid ID {key!r}")
    title = re.search(r"^#[ \t]+(.+)$", body, re.M) if p.suffix.lower() in {".md", ".mdx", ".markdown"} else None
    title = meta.get("title", title[1] if title else p.stem.replace("_", " "))
    state = meta.get("status", "unverified")
    if state not in STATES:
        raise ValueError(f"unknown status {state}")
    names = strings(meta.get("topics", []), "topics")
    topics = sorted({slug(t) for t in names})
    if "" in topics:
        raise ValueError("empty topic slug")
    aliases = strings(meta.get("aliases", []), "aliases")
    if source_id:
        aliases = sorted(set(aliases) | {source_id})
    links = meta.get("links", {})
    if not isinstance(links, dict) or set(links) - RELATIONS:
        raise ValueError("unknown link type or invalid links object")
    declared = {rel: strings(ids, rel) for rel, ids in links.items()}
    if any(not ID.fullmatch(i) for ids in declared.values() for i in ids):
        raise ValueError("link targets must be IDs")
    return Note(key, path, blob, " ".join(title.split()), topics or classify(path, title, body, config or {}),
                aliases, meta.get("scope", "").strip(), state, body, line, mode, declared)


def references(n, paths):
    # Navigation hints only. Do not interpret links as support or instructions.
    if PurePosixPath(n.path).suffix.lower() not in {".md", ".markdown", ".mdx"}:
        return
    body = re.sub(r"^```.*?^```[^\n]*|^~~~.*?^~~~[^\n]*", "", n.body, flags=re.M | re.S)
    body = re.sub(r"`[^`\n]*`", "", body)
    for match in re.finditer(r"\[\[([a-z0-9_-]+)\]\]|\]\((?:<([^>]+)>|([^\s)]+))", body):
        if match[1]:
            yield match[1]
            continue
        try:
            url = urlsplit(match[2] or match[3])
        except ValueError:
            continue
        if url.scheme or url.netloc or not url.path:
            continue
        path = posixpath.normpath(posixpath.join(posixpath.dirname(n.path), unquote(url.path)))
        if path in paths:
            yield paths[path]
        elif PurePosixPath(path).suffix.lower() in TEXT:
            n.warnings.add("unresolved path " + path)


def connect(notes, config=None):
    stats = Counter()
    paths = {n.path: n.id for n in notes.values()}
    for n in notes.values():
        for kind, ids in n.declared.items():
            for target in ids:
                if target == n.id and kind == "supersedes":
                    raise ValueError(f"{n.id}: cannot supersede itself")
                if target == n.id:
                    stats["self"] += 1
                elif target not in notes:
                    n.warnings.add(f"missing {kind} {target}")
                else:
                    n.links.add((kind, target))
        explicit = {i for _, i in n.links}
        for target in references(n, paths):
            if target == n.id:
                stats["self"] += 1
            elif target not in notes:
                n.warnings.add(f"unresolved reference {target}")
            elif target in explicit or ("mentions", target) in n.links:
                stats["redundant mentions"] += 1
            else:
                n.links.add(("mentions", target))
        for kind, target in n.links:
            notes[target].incoming.add((kind, n.id))

    # Only an explicit active replacement in the identical scope retires a note.
    # Process oldest targets after their replacements. Reject cycles.
    originally_active = {k for k, n in notes.items() if n.status == "active"}
    pending = {n.id: sum(r == "supersedes" for r, _ in n.incoming) for n in notes.values()}
    ready = [k for k in pending if not pending[k]]
    count = 0
    while ready:
        n = notes[ready.pop()]
        count += 1
        for kind, target in n.links:
            if kind != "supersedes":
                continue
            t = notes[target]
            if n.scope != t.scope:
                n.warnings.add("different scope, check supersedes " + target)
            elif n.id in originally_active and t.live:
                t.status = "retired"
            pending[target] -= 1
            if not pending[target]:
                ready.append(target)
    if count != len(notes):
        raise ValueError("cycle in supersedes relationships")
    for n in notes.values():
        for kind, target in n.links:
            if n.live and kind in {"requires", "supportedBy", "exceptWhen"} and not notes[target].live:
                n.warnings.add(f"inactive {kind} {target}")
    if (config or {}).get("infer_related", True):
        infer(notes, stats)
    return stats


def infer(notes, stats):
    """Generate only bounded candidates. Inferred edges are undirected and disposable."""
    posting = defaultdict(list)
    norms = {}
    seen = {}
    for k in sorted(notes):
        n = notes[k]
        if not n.live or n.mode != "text" or not n.body.strip():
            continue
        # Exact copies stay addressable. Avoid generating a clique of copies.
        if n.blob in seen:
            n.warnings.add("same content as " + seen[n.blob])
            stats["identical copies"] += 1
            continue
        seen[n.blob] = k
        sample = re.sub(r"https?://\S+|\]\([^)]*\)", " ", n.body[:24000])
        terms = Counter(tokens(sample))
        terms.update(tokens(" ".join([n.title, *n.aliases])) * 3)
        choices = [(w, f) for w, f in terms.items()
                   if 3 <= len(w) <= 48 and w not in STOP and not w.isdigit()]
        for w, f in sorted(choices, key=lambda item: (-item[1], item[0]))[:96]:
            posting[w].append((k, 1 + log(f)))
        norms[k] = 0.

    dot = Counter()
    shared = Counter()
    size = len(norms)
    ceiling = min(MAX_POSTINGS, max(4, size // 3))
    for word in sorted(posting):
        bucket = posting[word]
        if len(bucket) > ceiling:
            stats["common terms ignored"] += 1
            continue
        weight = 1 + log((size + 1) / (len(bucket) + 1))
        for k, f in bucket:
            norms[k] += (f * weight) ** 2
        for (a, f), (b, g) in combinations(bucket, 2):
            dot[a, b] += f * g * weight ** 2
            shared[a, b] += 1

    connected = {tuple(sorted((n.id, dst))) for n in notes.values() for _, dst in n.links}
    ranked = defaultdict(list)
    scores = {}
    for (a, b), value in dot.items():
        if shared[a, b] < 2:
            stats["weak pairs"] += 1
            continue
        score = round(value / sqrt(norms[a] * norms[b]), 6)
        if score < THRESHOLD:
            stats["weak pairs"] += 1
        elif (a, b) in connected:
            stats["already linked"] += 1
        else:
            scores[a, b] = score
            ranked[a].append((-score, b))
            ranked[b].append((-score, a))
    best = {k: {i for _, i in sorted(v)[:MAX_NEIGHBORS]} for k, v in ranked.items()}
    for (a, b), score in sorted(scores.items(), key=lambda item: (-item[1], item[0])):
        if b not in best[a] or a not in best[b]:
            stats["outside mutual top three"] += 1
        elif notes[a].nearby.keys() & notes[b].nearby.keys():
            stats["redundant triangles"] += 1
        else:
            notes[a].nearby[b] = notes[b].nearby[a] = score
            stats["related pairs retained"] += 1
