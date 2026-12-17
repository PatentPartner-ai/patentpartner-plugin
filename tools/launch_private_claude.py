#!/usr/bin/env python3
"""Start a fresh Claude Code session only after local, interactive consent."""

import argparse
import os
from pathlib import Path
import shutil
import sys


SCOPES = {
    "disclosure": (
        "patentpartner-disclosure",
        "source files, local Git history, design records, and dates and ownership facts",
        "~/patentpartner-disclosures/",
    ),
    "filing": (
        "patentpartner-provisional-filing",
        "filing drafts and records, and bibliographic, inventor, applicant, and eligibility facts",
        "~/patentpartner-filings/",
    ),
}


def enter_target(target):
    flags = os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW
    directory = os.open(target.anchor, flags)
    try:
        for part in target.parts[1:]:
            child = os.open(part, flags, dir_fd=directory)
            os.close(directory)
            directory = child
        os.fchdir(directory)
    finally:
        os.close(directory)


def read_notice(skill):
    """The skill's "Who sees what" notice, so Claude can show it before any tool call."""
    lines = skill.read_text(encoding="utf-8").splitlines()
    if "## Who sees what" not in lines:
        return None
    for line in lines[lines.index("## Who sees what") + 1:]:
        if line.startswith("## "):
            break
        if line.startswith("> "):
            return line[2:]
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("workflow", choices=SCOPES)
    parser.add_argument("target", type=Path, help="absolute physical path to the approved working folder")
    args = parser.parse_args()
    if not args.target.is_absolute() or ".." in args.target.parts or len(args.target.parts) < 2:
        parser.error("supply a specific absolute folder path without parent traversal")

    if not sys.stdin.isatty() or not sys.stdout.isatty():
        print("Stopped. Consent must come from a local interactive terminal.", file=sys.stderr)
        return 1

    skill_name, scope, output_folder = SCOPES[args.workflow]
    print(f"Proposed workspace: {str(args.target)!r}")
    print(f"Claude Code may read {scope} for this workflow.")
    print("Once started, Claude Code may also load workspace filenames and Git metadata.")
    print("The coding-agent provider may process that material and your replies under the active account settings.")
    print("This launcher is not a sandbox: Claude's tools can still reach other files and the network.")
    print("Managed settings and managed-plugin hooks may still apply.")
    print("This approval cannot undo anything another session or the host has already loaded.")
    print("Confirm you are authorized to share this scope and that the Claude account and workspace are approved.")
    try:
        consent = input("Type Y to start Claude, or press Enter to stop: ")
    except (EOFError, KeyboardInterrupt):
        consent = ""
    if consent != "Y":
        print("\nStopped before opening the workspace or starting Claude.")
        return 1

    executable = shutil.which("claude")
    skill = Path(__file__).resolve().parents[1] / "plugin" / "skills" / skill_name / "SKILL.md"
    if executable is None or not skill.is_file():
        print("Stopped. Claude Code and the bundled skill must both be available.", file=sys.stderr)
        return 1
    notice = read_notice(skill)
    if notice is None:
        print("Stopped. The bundled skill's privacy notice could not be read.", file=sys.stderr)
        return 1

    executable = os.path.abspath(executable)
    approval_context = (
        "The user has just seen the local intake notice and typed Y in the trusted launcher, "
        "confirming their authority and the approved Claude account and workspace for this folder. "
        f"That confirmation covers {scope} in this working folder, processed by the approved Claude "
        "service under the active account settings. Your first user-visible message, before any tool call "
        "(including reading the skill or the repository), must be this notice, word for word: "
        f"{notice} "
        "Do not say it was already shown; the user has not seen it in this chat. "
        f"You may read the bundled skill folder at {skill.parent}; it holds instructions, not matter material. "
        "Ask the user separately before reading any other material outside this working folder, and before "
        f"writing outside it, including to the skill's default output folder {output_folder}. "
        "The confirmation does not cover access to material the skill excludes, or any other transfer: "
        "do not send matter material to another service, connector, website or tool destination."
    )
    try:
        enter_target(args.target)
        os.execv(executable, [
            executable, "--safe-mode", "--strict-mcp-config", "--mcp-config",
            '{"mcpServers":{}}', "--add-dir", str(skill.parent),
            "--append-system-prompt", approval_context, "--",
            f"Follow the bundled {skill_name} skill at {skill} and start the approved workflow.",
        ])
    except OSError:
        print("Stopped. Use an existing physical folder without symlinks and an installed Claude CLI.", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
