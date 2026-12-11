#!/usr/bin/env python3
"""Leak pattern check for this public repository.

Blocks (exit 1): X-CASE aliases, docket numbers, absolute user paths,
email addresses outside the allowlist, and any term from the private
LEAK_BLOCKLIST secret. Warns only: internal ticket IDs and commit
author or committer emails that are not a noreply or patentpartner.ai
address (when COMMIT_RANGE is set).

Findings print as file:line plus a rule name. Matched text is never
printed, so a run log cannot leak what it found.

LEAK_BLOCKLIST: one entry per line, matched case-insensitively as a
whole word. An entry starting with "re:" is a regular expression.
Lines starting with "#" are ignored.

A line containing "leak-check: allow" is skipped.
"""

from __future__ import annotations

import os
import re
import subprocess
import sys

SELF = ".github/scripts/leak_patterns.py"
ALLOW_MARK = "leak-check: allow"

EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@([A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)+)")
ALLOWED_EMAIL_DOMAINS = (
    "patentpartner.ai",
    "noreply.github.com",
    "users.noreply.github.com",
    "anthropic.com",
    "example.com",
    "example.org",
    "example.net",
)

BLOCK_RULES = [
    ("case-alias", re.compile(r"\bX-CASE[-_A-Za-z0-9]*", re.I)),
    (
        "docket-number",
        re.compile(
            r"\bdocket\s*(?:no\.?|number|#)?\s*[:#]?\s*(?=[A-Z0-9./-]*\d)[A-Z0-9][A-Z0-9./-]{4,}",
            re.I,
        ),
    ),
    ("user-path", re.compile(r"/Users/[A-Za-z][\w.-]*/|[A-Za-z]:\\Users\\[A-Za-z]")),
]
WARN_RULES = [
    ("ticket-id", re.compile(r"\b(?:PAT|GTM|SKIL|BENCH|ART|PAOS|CLMS)-\d+\b")),
]


def domain_allowed(domain: str) -> bool:
    d = domain.lower()
    return any(d == a or d.endswith("." + a) for a in ALLOWED_EMAIL_DOMAINS)


def private_rules() -> list[re.Pattern]:
    rules = []
    for raw in os.environ.get("LEAK_BLOCKLIST", "").splitlines():
        entry = raw.strip()
        if not entry or entry.startswith("#"):
            continue
        if entry.startswith("re:"):
            rules.append(re.compile(entry[3:], re.I))
        else:
            rules.append(re.compile(r"(?<!\w)" + re.escape(entry) + r"(?!\w)", re.I))
    return rules


def tracked_files() -> list[str]:
    out = subprocess.run(["git", "ls-files", "-z"], capture_output=True, check=True).stdout
    return [p for p in out.decode().split("\0") if p and p != SELF]


def scan_text(path: str, text: str, privates: list[re.Pattern]):
    for n, line in enumerate(text.splitlines(), 1):
        if ALLOW_MARK in line:
            continue
        for name, rx in BLOCK_RULES:
            if rx.search(line):
                yield "error", path, n, name
        for m in EMAIL.finditer(line):
            if not domain_allowed(m.group(1)):
                yield "error", path, n, "email-address"
                break
        for i, rx in enumerate(privates, 1):
            if rx.search(line):
                yield "error", path, n, f"private-term-{i}"
        for name, rx in WARN_RULES:
            if rx.search(line):
                yield "warning", path, n, name


def scan_commits(rng: str):
    out = subprocess.run(
        ["git", "log", "--format=%h%x00%ae%x00%ce", rng], capture_output=True, text=True
    )
    if out.returncode != 0:
        yield "warning", None, None, f"commit range unreadable: {rng}"
        return
    for row in out.stdout.splitlines():
        sha, author, committer = row.split("\0")
        for who, email in (("author", author), ("committer", committer)):
            domain = email.rsplit("@", 1)[-1]
            if not domain_allowed(domain):
                yield "warning", None, None, f"commit {sha} {who} email is not noreply or patentpartner.ai"


def main() -> int:
    privates = private_rules()
    findings = []
    for path in tracked_files():
        try:
            data = open(path, "rb").read()
        except OSError:
            continue
        if b"\0" in data:
            continue
        findings += scan_text(path, data.decode("utf-8", "replace"), privates)
    rng = os.environ.get("COMMIT_RANGE", "").strip()
    if rng:
        findings += scan_commits(rng)

    errors = 0
    for level, path, line, rule in findings:
        loc = f" file={path},line={line}" if path else ""
        print(f"::{level}{loc}::leak-check {rule}")
        errors += level == "error"
    warnings = len(findings) - errors
    print(f"leak-check: {errors} blocking, {warnings} warnings, {len(privates)} private terms loaded")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
