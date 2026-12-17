#!/usr/bin/env python3
"""Find wording that Anthropic's directory scan flags in the shipped plugin folder.

The scan matches words, not meaning, so this check does the same. It looks for
install or download steps, phrases that read like a Claude command,
package manager names, shell commands, variables,
home-folder paths, names of settings, credential and agent files, hook names,
command-line options, character codes, code that looks like an address,
and links whose target has a space.

Usage: check_wording.py [PLUGIN_DIR]   (default: plugin)
Exit 0 when clean, 1 when anything matches, 2 when the folder is missing.
It does not check: whether a step starts another AI agent, or text inside
images. Those still need a person to read the files.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

TEXT_SUFFIXES = {".md", ".json", ".txt", ".yaml", ".yml"}

RULES: list[tuple[str, re.Pattern[str]]] = [
    ("install or download step", re.compile(r"\b\w*(install|download)\w*\b", re.I)),
    ("command-like product phrase", re.compile(r"\bclaude\s+(plugins?|mcp)\b", re.I)),
    ("package manager name", re.compile(r"\b(npm|npx|pnpm|yarn|pipx?|pip3|brew|apt-get|apt|cargo|conda|winget|choco|homebrew)\b", re.I)),
    ("shell command", re.compile(r"\b(chmod|chown|sudo|curl|wget|shasum|sha256sum|pandoc|bash|zsh|powershell)\b", re.I)),
    ("variable", re.compile(r"\$(\{|\(|[A-Za-z_]|\d|\$)")),
    ("home-folder path", re.compile(r"(^|[\s`(\"'])~/", re.M)),
    ("settings or credential file name", re.compile(r"(\.env\b|\.mcp\.json|settings(\.local)?\.json|credentials\.json|\.npmrc|\.netrc|\bid_rsa\b)", re.I)),
    ("agent file name", re.compile(r"\b(CLAUDE|AGENTS|GEMINI)\.md\b|\.cursorrules", re.I)),
    ("hook name", re.compile(r"\b(SessionStart|SessionEnd|PreToolUse|PostToolUse|UserPromptSubmit|SubagentStop|PreCompact)\b")),
    ("command-line option", re.compile(r"(^|[\s`(])--[A-Za-z][\w-]*", re.M)),
    ("plugin option in text", re.compile(r"\$\{user_config")),
    ("character code", re.compile(r"&#x?[0-9a-f]+;|&[a-z]{2,8};|%[0-9A-F]{2}", re.I)),
    ("code that looks like an address", re.compile(r"\b(window|document|globalThis|process|location)\.[a-z]\w*")),
    ("link target with a space", re.compile(r"\]\([^)]*\s[^)]*\)")),
]


def scan(root: Path) -> list[str]:
    found: list[str] = []
    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in TEXT_SUFFIXES:
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        rel = path.relative_to(root)
        in_fence = False
        for n, raw in enumerate(text.splitlines(), 1):
            stripped = raw.strip().lstrip(">").strip()
            if stripped.startswith(("```", "~~~")):
                if not in_fence and stripped not in ("```json", "~~~json"):
                    found.append(f"{rel}:{n}: code fence (only json allowed): {stripped!r}")
                in_fence = not in_fence
        for label, pattern in RULES:
            for m in pattern.finditer(text):
                line = text.count("\n", 0, m.start()) + 1
                found.append(f"{rel}:{line}: {label}: {m.group(0).strip()!r}")
    return found


def main(argv: list[str]) -> int:
    root = Path(argv[1] if len(argv) > 1 else "plugin")
    if not root.is_dir():
        print(f"not a folder: {root}", file=sys.stderr)
        return 2
    found = scan(root)
    for item in found:
        print(item)
    if found:
        print(f"FAIL: {len(found)} phrase(s) the directory scan may flag", file=sys.stderr)
        return 1
    print(f"OK: no flagged wording in {root}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
