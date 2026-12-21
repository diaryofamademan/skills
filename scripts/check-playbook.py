#!/usr/bin/env python3
"""Verify repository metadata without running skill instructions or calling services."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
STAGES = ("Gate", "Understand", "Decide", "Position", "Plan", "Write", "Video", "Support", "Entry")
ROW = re.compile(r"^\| (\w+) \| `([a-z0-9-]+)` \|$", re.M)
CATALOG = re.compile(r"^\| \[[^\n]+\]\(\./([a-z0-9-]+)/\)[^\n]*\*\*v(\d+\.\d+\.\d+)\*\*", re.M)

def read(root, path):
    return (root / path).read_text(encoding="utf-8")

def roster(root=ROOT):
    return ROW.findall(read(root, "playbook/references/roster.md"))

def check(root=ROOT):
    errors = []
    versions = {}
    for spec in sorted(root.glob("*/SKILL.md")):
        slug = spec.parent.name
        front = re.match(r"\A---\n(.*?)\n---(?:\n|$)", spec.read_text(encoding="utf-8"), re.S)
        if not front:
            errors.append(f"{slug}: missing frontmatter")
            continue
        name = re.search(r"^name:\s*([a-z0-9-]+)\s*$", front[1], re.M)
        version = re.search(r"^version:\s*(\d+\.\d+\.\d+)\s*$", front[1], re.M)
        if not name or name[1] != slug or not version:
            errors.append(f"{slug}: mismatched name or missing version")
            continue
        versions[slug] = version[1]
        if not (spec.parent / "README.md").is_file():
            errors.append(f"{slug}: missing README")
        history = read(root, f"{slug}/CHANGELOG.md") if (spec.parent / "CHANGELOG.md").is_file() else ""
        latest = re.search(r"^##\s+\[?v?(\d+\.\d+\.\d+)", history, re.M)
        if not latest or latest[1] != version[1]:
            errors.append(f"{slug}: latest changelog must match {version[1]}")

    rows = roster(root)
    names = [name for _, name in rows]
    if len(names) != len(set(names)) or set(names) != set(versions):
        errors.append(f"roster coverage: missing {sorted(set(versions)-set(names))}, unknown {sorted(set(names)-set(versions))}, or duplicate rows")
    indexes = [STAGES.index(stage) if stage in STAGES else -1 for stage, _ in rows]
    if -1 in indexes or indexes != sorted(indexes):
        errors.append("roster stages must be known and in canonical order")
    if [name for stage, name in rows if stage == "Entry"] != ["playbook"]:
        errors.append("only playbook may occupy Entry")
    if [name for stage, name in rows if stage == "Support"] != ["work-humanizer", "writing-styles"]:
        errors.append("writing support must follow its contracted order")

    details = re.findall(r"^### ([a-z0-9-]+)\s*$", read(root, "playbook/references/roster.md"), re.M)
    if len(details) != len(set(details)) or set(details) != set(names):
        errors.append("roster detail headings must match ordered rows exactly once")

    badges = CATALOG.findall(read(root, "README.md"))
    if len(badges) != len(versions) or dict(badges) != versions:
        errors.append("root README must list all skills once with matching versions")

    plugins = json.loads(read(root, ".claude-plugin/marketplace.json"))["plugins"]
    seen = set()
    for plugin in plugins:
        name = plugin["name"]
        if name in seen or name not in versions or plugin.get("version") != versions.get(name) or plugin.get("source") != "./" or plugin.get("skills") != [f"./{name}"]:
            errors.append(f"{name}: duplicate or invalid marketplace entry/version/path")
        seen.add(name)
    return errors

if __name__ == "__main__":
    errors = check()
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Catalog, changelogs, marketplace and roster agree ({len(roster())} entries).")
