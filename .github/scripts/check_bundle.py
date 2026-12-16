#!/usr/bin/env python3
"""Fail when the shipped plugin folder holds a file type the directory scan has not passed.

The Claude plugin directory scans the plugin folder named as `source` in
.claude-plugin/marketplace.json. It blocked 0.7.0 for shipping Python; 0.5.4,
which held only Markdown, JSON, one PNG icon and a license, passed. This check
keeps the shipped folder to those types and names any Python file outright.

Run: python3 .github/scripts/check_bundle.py [--root REPO_ROOT] [--list]
Exit 0: clean. Exit 1: a file outside the allowed types. Exit 2: setup error.
"""

import argparse
import json
from pathlib import Path
import sys

ALLOWED_SUFFIXES = {".md", ".json", ".png"}
ALLOWED_NAMES = {"LICENSE"}
PYTHON_SUFFIXES = {".py", ".pyc", ".pyo", ".pyw", ".pyi", ".pyz"}


def plugin_sources(root):
    manifest = root / ".claude-plugin" / "marketplace.json"
    plugins = json.loads(manifest.read_text(encoding="utf-8"))["plugins"]
    return [(root / p["source"]).resolve() for p in plugins]


def is_python(path):
    if path.suffix.lower() in PYTHON_SUFFIXES or "__pycache__" in path.parts:
        return True
    try:
        with path.open("rb") as handle:
            first = handle.readline(200)
    except OSError:
        return False
    return first.startswith(b"#!") and b"python" in first


def problems(source):
    found = []
    for path in sorted(p for p in source.rglob("*") if p.is_file() or p.is_symlink()):
        rel = path.relative_to(source)
        if path.is_symlink():
            found.append((rel, "symlink"))
        elif is_python(path):
            found.append((rel, "Python file"))
        elif path.suffix.lower() not in ALLOWED_SUFFIXES and path.name not in ALLOWED_NAMES:
            found.append((rel, "file type not in the scanned-and-passed set"))
    return found


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2])
    parser.add_argument("--list", action="store_true", help="print every shipped file")
    args = parser.parse_args()
    try:
        sources = plugin_sources(args.root.resolve())
    except (OSError, KeyError, ValueError) as error:
        print(f"Setup error: cannot read the marketplace manifest ({error}).", file=sys.stderr)
        return 2
    failed = False
    for source in sources:
        if not source.is_dir():
            print(f"Setup error: plugin source {source} is not a folder.", file=sys.stderr)
            return 2
        if args.list:
            for path in sorted(p for p in source.rglob("*") if p.is_file()):
                print(f"{source.name}/{path.relative_to(source)}")
        for rel, reason in problems(source):
            failed = True
            print(f"FAIL {source.name}/{rel}: {reason}")
    if failed:
        print("The shipped plugin folder must hold only Markdown, JSON, PNG and LICENSE files. "
              "Keep scripts outside it (see tools/).")
        return 1
    print("OK: the shipped plugin folder holds no Python and only allowed file types.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
