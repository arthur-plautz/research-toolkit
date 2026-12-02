#!/usr/bin/env python3
"""Copy or update the toolkit's canonical files into a project for one vendor.

Mechanical only: it copies files and rewrites canonical `.agents/...` paths to
the vendor directories passed in, and tags each installed SKILL.md with
`metadata: {source: research-toolkit}` so agents can tell toolkit skills from
the project's own. Vendor knowledge (which directories, which
wording) lives in INSTALL.md, which the installing agent follows. Python 3.8+,
standard library only.

    sync.py copy   --target DIR --vendor NAME --skills-dir REL
                   [--agents-dir REL [--agents-ext .md]] [--rules-dir REL]
                   [--force] [--prune] [--dry-run]
    sync.py record --target DIR

`copy` never overwrites a file that was edited after the last `record`, or one
the toolkit did not install, unless --force. `record` stores the hashes of the
installed files after tailoring, so the next `copy` can tell edits apart.
"""
import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

SOURCE = Path(__file__).resolve().parent.parent
CANON = SOURCE / ".agents"
MANIFEST = ".research-toolkit.json"
MARKER = "research-toolkit"
TEXT_SUFFIXES = {".md", ".txt", ".yaml", ".yml", ".json", ".toml"}


def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def source_commit():
    try:
        return subprocess.run(
            ["git", "-C", str(SOURCE), "rev-parse", "HEAD"],
            capture_output=True, text=True, check=True,
        ).stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def plan(args):
    """Yield (source file, destination relative to target, create_only)."""
    for skill in sorted(p for p in (CANON / "skills").iterdir() if (p / "SKILL.md").is_file()):
        for f in sorted(p for p in skill.rglob("*") if p.is_file()):
            yield f, Path(args.skills_dir) / skill.name / f.relative_to(skill), False
    if args.agents_dir:
        for f in sorted((CANON / "agents").glob("*.md")):
            yield f, Path(args.agents_dir) / (f.stem + args.agents_ext), False
    if args.rules_dir:
        for f in sorted((CANON / "rules").glob("*.md")):
            yield f, Path(args.rules_dir) / f.name, False
    for f in sorted((SOURCE / "docs" / "project").glob("*.md")):
        yield f, Path("docs/project") / f.name, True


def rewrite(text, args):
    """Point canonical `.agents/...` paths at the vendor directories."""
    text = text.replace(".agents/skills/", args.skills_dir.rstrip("/") + "/")
    if args.agents_dir:
        text = re.sub(
            r"\.agents/agents/([\w-]+)\.md",
            lambda m: f"{args.agents_dir.rstrip('/')}/{m.group(1)}{args.agents_ext}",
            text,
        )
    if args.rules_dir:
        text = text.replace(".agents/rules/", args.rules_dir.rstrip("/") + "/")
    return text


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
        at = lines.index("metadata:", 1) + 1
        lines.insert(at, f"  source: {MARKER}")
    else:
        lines[end:end] = ["metadata:", f"  source: {MARKER}"]
    return "\n".join(lines)


def load_manifest(target):
    path = target / MANIFEST
    return json.loads(path.read_text()) if path.is_file() else {"files": {}}


def cmd_copy(args):
    target = Path(args.target).resolve()
    manifest = load_manifest(target)
    known = manifest["files"]
    written, kept, wanted = [], [], set()

    for src, rel, create_only in plan(args):
        dest = target / rel
        key = rel.as_posix()
        wanted.add(key)
        if dest.resolve() == src.resolve():
            if create_only:
                continue
            sys.exit(f"error: {key} is the canonical source; choose a vendor directory, not .agents/")
        if dest.exists() and not args.force:
            if create_only:
                continue
            if key not in known:
                kept.append(f"{key} (exists, not installed by the toolkit)")
                continue
            if known[key] != sha256(dest):
                kept.append(f"{key} (edited since last record)")
                continue
        data = src.read_bytes()
        if src.suffix in TEXT_SUFFIXES:
            text = rewrite(data.decode(), args)
            if rel.name == "SKILL.md" and rel.parent.parent == Path(args.skills_dir):
                text = mark(text)
            data = text.encode()
        if not args.dry_run:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
            known[key] = sha256(dest)
        written.append(key)

    stale, pruned = [], []
    for key in sorted(k for k in known if k not in wanted):
        path = target / key
        if not path.exists():
            if not args.dry_run:
                del known[key]
            continue
        unedited = sha256(path) == known[key]
        if args.prune and unedited and not args.dry_run:
            path.unlink()
            del known[key]
            pruned.append(key)
        else:
            stale.append(key if unedited else f"{key} (edited, not pruned)")

    if not args.dry_run:
        manifest.update(vendor=args.vendor, source_commit=source_commit())
        (target / MANIFEST).write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")

    prefix = "would write" if args.dry_run else "written"
    for key in written:
        print(f"{prefix}: {key}")
    for line in kept:
        print(f"kept: {line}")
    for key in pruned:
        print(f"pruned: {key}")
    for key in stale:
        print(f"stale: {key}")


def cmd_record(args):
    target = Path(args.target).resolve()
    manifest = load_manifest(target)
    for key in list(manifest["files"]):
        path = target / key
        if path.is_file():
            manifest["files"][key] = sha256(path)
        else:
            print(f"missing: {key}")
            del manifest["files"][key]
    (target / MANIFEST).write_text(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(f"recorded {len(manifest['files'])} files in {MANIFEST}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest="command", required=True)

    copy = sub.add_parser("copy", help="copy or update canonical files into the target")
    copy.add_argument("--target", required=True, help="project root to install into")
    copy.add_argument("--vendor", required=True, help="vendor name, stored in the manifest")
    copy.add_argument("--skills-dir", required=True, help="skills directory, relative to target")
    copy.add_argument("--agents-dir", help="subagents directory; omit if the vendor has none or needs another format")
    copy.add_argument("--agents-ext", default=".md", help="subagent file suffix (default .md)")
    copy.add_argument("--rules-dir", help="rules directory; omit to inline rules into the instructions file")
    copy.add_argument("--force", action="store_true", help="overwrite edited or foreign files")
    copy.add_argument("--prune", action="store_true", help="delete unedited files no longer in the toolkit")
    copy.add_argument("--dry-run", action="store_true", help="list what would change, write nothing")
    copy.set_defaults(func=cmd_copy)

    record = sub.add_parser("record", help="record installed file hashes after tailoring")
    record.add_argument("--target", required=True, help="project root that was installed into")
    record.set_defaults(func=cmd_record)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
