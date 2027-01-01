"""Read and validate configuration exclusively from the staged Git index."""
from __future__ import annotations

import json
import os
import re
import subprocess

GIT_COMMAND = ("git", "--no-replace-objects", "-c", "protocol.allow=never")
CONFIG_PATH = "tools/repoGraph/config.json"
REGISTRY_PATH = "sources/registry.json"
REGISTRY_LIMIT = 2 * 1024 * 1024
SOURCE_ID = re.compile(r"S[0-9]+(?:N[0-9]+)?")
CONFIG_LIMIT = 128 * 1024
SCHEMA = {"version", "include", "exclude", "topic_keywords", "infer_related", "english_stemming"}


def git_env():
    """Use the chosen worktree and index, not inherited Git redirection."""
    env = {key: value for key, value in os.environ.items() if not key.upper().startswith("GIT_")}
    env["GIT_OPTIONAL_LOCKS"] = "0"
    env["GIT_NO_LAZY_FETCH"] = "1"
    env["GIT_ALLOW_PROTOCOL"] = ""
    return env


def _object(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate JSON key")
    return obj


def _paths(values, label, *, require=False):
    if not isinstance(values, list) or (require and not values):
        raise ValueError(f"{label} must be {'a nonempty' if require else 'an'} array of paths")
    paths = set()
    for raw in values:
        if not isinstance(raw, str) or not raw.strip() or raw != raw.strip():
            raise ValueError(f"invalid {label} path: {raw!r}")
        try:
            raw.encode("utf-8")
        except UnicodeEncodeError as exc:
            raise ValueError(f"invalid Unicode in {label} path: {raw!r}") from exc
        path = raw.removesuffix("/")
        if any(c in path for c in '\\:*?"<>|') or any(ord(c) < 32 or ord(c) == 127 for c in path):
            raise ValueError(f"invalid {label} path: {raw!r}")
        parts = path.split("/")
        if (any(p in {"", ".", ".."} or p != p.strip() or p.endswith(".") for p in parts) or
                (require and any(p.startswith(".") for p in parts))):
            raise ValueError(f"{label} needs explicit relative paths (no root or traversal): {raw!r}")
        paths.add(path)
    return sorted(paths)


def _staged_json(root, file, maximum, *, optional=False):
    args = GIT_COMMAND
    env = git_env()
    raw = subprocess.check_output([*args, "ls-files", "--stage", "-z", "--", file],
                                  cwd=root, env=env)
    rows = [line for line in raw.split(b"\0") if line]
    if not rows:
        if optional:
            return None
        raise ValueError(f"stage {file} before using repoGraph")
    if len(rows) != 1:
        raise ValueError(f"resolve staged conflict in {file}")
    info, path = rows[0].split(b"\t", 1)
    mode, blob, stage = info.decode("ascii").split()
    if path != file.encode() or stage != "0" or mode not in {"100644", "100755"}:
        raise ValueError(f"{file} must be a regular, non-conflicted staged file")
    try:
        size = int(subprocess.check_output([*args, "cat-file", "-s", blob], cwd=root, env=env,
                                           stderr=subprocess.PIPE))
    except subprocess.CalledProcessError as exc:
        raise ValueError(f"staged blob unavailable locally: {file}") from exc
    if size > maximum:
        raise ValueError(f"{file} exceeds {maximum} bytes")
    data = subprocess.check_output([*args, "cat-file", "blob", blob], cwd=root, env=env)
    try:
        decoded = json.loads(data, object_pairs_hook=_object)
        if optional and decoded is None:
            raise ValueError("must not be null")
        return decoded
    except (ValueError, RecursionError) as exc:
        raise ValueError(f"invalid JSON in {file}") from exc


def load_source_ids(root, items):
    """Use only ID/path fields for staged, approved files; never index the registry."""
    approved = {path for path, _ in items}
    if not approved:
        return {}
    rows = _staged_json(root, REGISTRY_PATH, REGISTRY_LIMIT, optional=True)
    if rows is None:
        return {}
    if not isinstance(rows, list):
        raise ValueError(f"{REGISTRY_PATH} must be a JSON array")
    ids, used = {}, set()
    for row in rows:
        if not isinstance(row, dict) or not isinstance(row.get("path"), str):
            continue
        path = row["path"]
        if path not in approved:
            continue
        if row.get("kind") == "owner":
            raise ValueError("owner evidence cannot be included in repoGraph")
        source_id = row.get("id")
        if (not isinstance(source_id, str) or len(source_id) > 80
                or not SOURCE_ID.fullmatch(source_id)):
            raise ValueError(f"invalid scoped source ID for {path!r}")
        if path in ids or source_id.lower() in used:
            raise ValueError(f"duplicate scoped registry path or source ID for {path!r}")
        ids[path] = source_id
        used.add(source_id.lower())
    return ids


def load_config(root):
    cfg = _staged_json(root, CONFIG_PATH, CONFIG_LIMIT)
    if not isinstance(cfg, dict) or type(cfg.get("version")) is not int or cfg["version"] != 1:
        raise ValueError(f"{CONFIG_PATH} must contain a JSON object with version 1")
    if cfg.keys() - SCHEMA:
        raise ValueError(f"unknown config keys: {', '.join(sorted(cfg.keys() - SCHEMA))}")
    includes = _paths(cfg.get("include"), "include", require=True)
    excludes = _paths(cfg.get("exclude", []), "exclude")
    rules = cfg.get("topic_keywords", {})
    if not isinstance(rules, dict):
        raise ValueError("topic_keywords must map topics to arrays of literal phrases")
    # Load lazily to keep settings independent of graph initialization.
    from graph import slug
    keywords = {}
    for name, phrases in rules.items():
        topic = slug(name)
        if not topic or topic in keywords:
            raise ValueError(f"empty or duplicate normalized topic: {name!r}")
        if (not isinstance(phrases, list) or not phrases or
                any(not isinstance(p, str) or not p.strip() for p in phrases)):
            raise ValueError(f"topic_keywords[{name!r}] must be a nonempty array of literal phrases")
        normalized = sorted(set(" ".join(p.casefold().split()) for p in phrases))
        try:
            for phrase in normalized:
                phrase.encode("utf-8")
        except UnicodeEncodeError as exc:
            raise ValueError(f"invalid Unicode in topic_keywords[{name!r}]") from exc
        keywords[topic] = normalized
    inferred = cfg.get("infer_related", True)
    stemming = cfg.get("english_stemming", False)
    if type(inferred) is not bool or type(stemming) is not bool:
        raise ValueError("infer_related and english_stemming must be booleans")
    return {"version": 1, "include": includes, "exclude": excludes, "topic_keywords": keywords,
            "infer_related": inferred, "english_stemming": stemming}
