#!/usr/bin/env python3
"""Build the toolkit as a local plugin for one vendor, and seed a project.

Mechanical only: it copies files and rewrites canonical `.agents/...` paths.
Vendor knowledge (manifests, wording, registration) lives in INSTALL.md, which
the installing agent follows. Python 3.8+, standard library only.

    sync.py build   --vendor NAME [--agents-ext .md]
    sync.py project --target DIR

`build` regenerates dist/<vendor>/research-toolkit/ (the plugin root) from
`.agents/`: skills/, agents/, rules/ and AGENTS.example.md, with every
canonical path rewritten to an absolute path inside that plugin and each
SKILL.md tagged `metadata: {source: research-toolkit}` so agents can tell
toolkit skills from a project's own. dist/<vendor>/ is the marketplace root.
The plugin root's build.json records the vendor, this clone's path and the
commit built, so an installed plugin can find its way back here to update.

`project` creates the project-knowledge docs a project needs, never
overwriting one that exists.
"""
import argparse
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
CANON = SOURCE / ".agents"
PLUGIN = "research-toolkit"
MARKER = "research-toolkit"
TEXT_SUFFIXES = {".md", ".txt", ".yaml", ".yml", ".json", ".toml"}


def source_commit():
    try:
        return subprocess.run(
            ["git", "-C", str(SOURCE), "rev-parse", "HEAD"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def plan(ext):
    """Yield (source file, destination relative to the plugin root)."""
    for skill in sorted(p for p in (CANON / "skills").iterdir() if (p / "SKILL.md").is_file()):
        for f in sorted(p for p in skill.rglob("*") if p.is_file()):
            yield f, Path("skills") / skill.name / f.relative_to(skill)
    for f in sorted((CANON / "agents").glob("*.md")):
        yield f, Path("agents") / (f.stem + ext)
    for f in sorted((CANON / "rules").glob("*.md")):
        yield f, Path("rules") / f.name
    yield CANON / "AGENTS.example.md", Path("AGENTS.example.md")


def rewrite(text, root, ext):
    """Point canonical `.agents/...` paths at the built plugin."""
    text = text.replace(".agents/skills/", f"{root}/skills/")
    text = re.sub(r"\.agents/agents/([\w-]+)\.md", lambda m: f"{root}/agents/{m.group(1)}{ext}", text)
    return text.replace(".agents/rules/", f"{root}/rules/")


def mark(text):
    """Tag a SKILL.md as toolkit-owned via the spec's `metadata` field."""
    lines = text.split("\n")
    if lines[0] != "---" or "---" not in lines[1:]:
        return text
    end = lines.index("---", 1)
    block = lines[1:end]
    if any(line.strip() == f"source: {MARKER}" for line in block):
        return text
    if "metadata:" in block:
        lines.insert(lines.index("metadata:", 1) + 1, f"  source: {MARKER}")
    else:
        lines[end:end] = ["metadata:", f"  source: {MARKER}"]
    return "\n".join(lines)


def cmd_build(args):
    if not re.fullmatch(r"[a-z0-9-]+", args.vendor):
        sys.exit("error: --vendor must be lowercase letters, digits and dashes")
    market = SOURCE / "dist" / args.vendor
    root = market / PLUGIN
    if market.exists():
        shutil.rmtree(market)
    for src, rel in plan(args.agents_ext):
        data = src.read_bytes()
        if src.suffix in TEXT_SUFFIXES:
            text = rewrite(data.decode(), root.as_posix(), args.agents_ext)
            if rel.name == "SKILL.md" and len(rel.parts) == 3:
                text = mark(text)
            data = text.encode()
        dest = root / rel
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(data)
        print(f"written: {dest.relative_to(SOURCE).as_posix()}")
    build = {"vendor": args.vendor, "source": SOURCE.as_posix(), "source_commit": source_commit()}
    (root / "build.json").write_text(json.dumps(build, indent=2) + "\n")
    print(f"plugin root: {root}")
    print(f"marketplace root: {market}")


def cmd_project(args):
    target = Path(args.target).resolve()
    for src in sorted((SOURCE / "docs" / "project").glob("*.md")):
        dest = target / "docs" / "project" / src.name
        if dest.exists():
            print(f"kept: docs/project/{src.name}")
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
        print(f"created: docs/project/{src.name}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    build = sub.add_parser("build", help="regenerate dist/<vendor>/research-toolkit/ from .agents/")
    build.add_argument("--vendor", required=True, help="vendor name, used as the dist/ folder name")
    build.add_argument("--agents-ext", default=".md", help="subagent file suffix (default .md)")
    build.set_defaults(func=cmd_build)

    project = sub.add_parser("project", help="create missing project-knowledge docs in a project")
    project.add_argument("--target", required=True, help="project root")
    project.set_defaults(func=cmd_project)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
