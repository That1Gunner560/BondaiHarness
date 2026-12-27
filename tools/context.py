"""Read-only instruction selection. Run from a trusted current Bonsai snapshot."""
import argparse
import hashlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"duplicate route {key}")
        result[key] = value
    return result


def catalog(root=ROOT):
    routes = json.loads((root / "docs/routes.json").read_text(encoding="utf-8"),
                        object_pairs_hook=unique)
    if not isinstance(routes, dict) or not routes:
        raise ValueError("empty or invalid catalog")
    for name, items in routes.items():
        if not re.fullmatch(r"[a-z][A-Za-z0-9]*", name) or not isinstance(items, list) or not items:
            raise ValueError(f"invalid route {name}")
        if any(not isinstance(item, str) or not item.strip() for item in items):
            raise ValueError(f"invalid item in {name}")
    return routes


def section(source, name):
    """Select one ATX section with children. Ignore headings inside code examples."""
    lines = source.splitlines()
    headings = []
    fence = None
    for i, line in enumerate(lines):
        if fence:
            if re.fullmatch(r" {0,3}" + fence[0] + "{" + str(len(fence)) + r",}\s*", line):
                fence = None
        elif match := re.match(r" {0,3}(`{3,}|~{3,})", line):
            fence = match[1]
        elif match := re.fullmatch(r"(#{1,6})\s+(.+)", line):
            headings.append((i, len(match[1]), match[2].strip()))
    hits = [(i, level) for i, level, title in headings if title == name]
    if len(hits) != 1 or fence:
        raise ValueError(f"missing, ambiguous or malformed section: {name}")
    start, level = hits[0]
    end = next((i for i, depth, _ in headings if i > start and depth <= level), len(lines))
    if not any(line.strip() for line in lines[start+1:end]):
        raise ValueError(f"empty section: {name}")
    return "\n".join(lines[start:end]).strip()


def assemble(names, root=ROOT, routes=None):
    routes = catalog(root) if routes is None else routes
    blocks = {"AGENTS.md": (root / "AGENTS.md").read_text(encoding="utf-8").strip()}
    if not blocks["AGENTS.md"]:
        raise ValueError("empty entry instructions")
    seen, sources = set(), {}

    def visit(name, stack):
        if name in stack or name not in routes:
            raise ValueError(f"cyclic or unknown route: {name}")
        if name in seen:
            return
        for index, item in enumerate(routes[name]):
            if item.startswith("@"):
                visit(item[1:], stack + (name,))
            elif item.startswith("!"):
                if not item[1:].strip():
                    raise ValueError(f"empty instruction in {name}")
                blocks[f"{name}.{index}"] = item[1:]
            elif item not in blocks:
                path, _, title = item.partition("#")
                file = root / path
                if (not re.fullmatch(r"(docs|collaboration)/([a-zA-Z0-9]+/)*[a-zA-Z0-9]+\.md", path)
                        or file.resolve() != file or not title):
                    raise ValueError(f"invalid section reference: {item}")
                if path not in sources:
                    sources[path] = file.read_text(encoding="utf-8")
                blocks[item] = section(sources[path], title)
        seen.add(name)

    for name in names:
        visit(name, ())
    return blocks


def render(blocks, have=()):
    out = ["Refresh live checks in AGENTS.md every interaction. Static instructions only."]
    for key, body in blocks.items():
        version = hashlib.sha256((key + "\0" + body).encode()).hexdigest()[:20]
        if version not in have:
            out.append(f"[{key} {version}]\n{body}")
    return "\n\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("routes", nargs="*")
    parser.add_argument("--have", action="append", default=[], help="comma-separated visible block IDs")
    parser.add_argument("--stats", action="store_true", help="UTF-8 bytes and block counts by route")
    args = parser.parse_args()
    try:
        routes = catalog()
        have = set(",".join(args.have).split(","))
        if args.stats:
            print("route blocks bytes")
            for name in args.routes or routes:
                blocks = assemble([name], routes=routes)
                print(name, len(blocks), len(render(blocks, have).encode()))
        elif not args.routes:
            print("Choose one or more:", *routes)
        else:
            print(render(assemble(args.routes, routes=routes), have), end="")
    except (ValueError, OSError) as error:
        parser.error(f"{error}. Consult the affected source procedure on trusted main.")


if __name__ == "__main__":
    main()
