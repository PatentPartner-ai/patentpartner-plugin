"""Tests for .github/scripts/check_wording.py, the directory-scan wording check.

Run: python3 -m unittest discover -s tests -v
"""

from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / ".github" / "scripts" / "check_wording.py"

FLAGGED = {
    "install step": "Then install it.",
    "download": "Downloaded from the release page.",
    "claude plugin phrase": "Formatting the Claude plugin directory would not accept.",
    "package manager": "Use npm for this.",
    "shell command": "Make it private with chmod 700.",
    "hash command": "Compare with shasum -a 256.",
    "variable": "Set $TOKEN first.",
    "braced variable": "Read ${HOME} here.",
    "math variable": "let $O$ denote the root",
    "home path": "Write to `~/filings/` by default.",
    "env file": "Never copy values from .env files.",
    "mcp settings file": "Edit .mcp.json to add it.",
    "agent file": "Add a line to CLAUDE.md.",
    "hook name": "It runs on SessionStart.",
    "cli option": "Start it with --allowedTools.",
    "plugin option": "Use ${user_config.name} here.",
    "character code": "It&#39;s here.",
    "url escape": "(mailto:support@patentpartner.ai?subject=A%20B)",
    "code address": "It reads window.top first.",
    "link with space": "[text](some target.md)",
    "text fence": "```text\nhello\n```",
    "tilde fence": "~~~\nhello\n~~~",
    "fence in a quote": "> ```\n> hello\n> ```",
    "uninstall": "Uninstall the old one.",
}

CLEAN = (
    "# Skill\n\nWrite to a folder named `filings/<project>` in the user's home folder.\n"
    "The fee is USD 325. See [the guide](references/GUIDE.md).\n\n"
    "| a | b |\n| --- | --- |\n| 1 | 2 |\n\n"
    "```json\n{\"k\": \"v\"}\n```\n"
)


def run(root):
    return subprocess.run([sys.executable, "-I", str(CHECK), str(root)],
                          capture_output=True, text=True, timeout=30)


class WordingCheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        (self.tmp / "skills" / "s").mkdir(parents=True)

    def write(self, text, name="SKILL.md"):
        (self.tmp / "skills" / "s" / name).write_text(text)

    def test_clean_text_passes(self):
        self.write(CLEAN)
        result = run(self.tmp)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_each_flagged_phrase_fails(self):
        for label, text in FLAGGED.items():
            with self.subTest(label):
                self.write(CLEAN + "\n" + text + "\n")
                result = run(self.tmp)
                self.assertEqual(result.returncode, 1, result.stdout)
                self.assertIn("SKILL.md:", result.stdout)

    def test_json_manifest_is_checked(self):
        self.write(CLEAN)
        (self.tmp / "plugin.json").write_text('{"description": "Run npm first"}')
        result = run(self.tmp)
        self.assertEqual(result.returncode, 1, result.stdout)
        self.assertIn("plugin.json:1: package manager", result.stdout)

    def test_png_is_not_read(self):
        self.write(CLEAN)
        (self.tmp / "icon.png").write_bytes(b"\x89PNG install npm")
        self.assertEqual(run(self.tmp).returncode, 0)

    def test_missing_folder_exits_2(self):
        self.assertEqual(run(self.tmp / "nope").returncode, 2)

    def test_this_repository_plugin_folder(self):
        result = run(ROOT / "plugin")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


class SkillDescriptionTest(unittest.TestCase):
    """The skill format allows a description of at most 1024 characters."""

    def test_descriptions_fit(self):
        for skill in sorted((ROOT / "plugin" / "skills").glob("*/SKILL.md")):
            with self.subTest(skill.parent.name):
                head = skill.read_text(encoding="utf-8").split("---")[1]
                line = next(l for l in head.splitlines() if l.startswith("description:"))
                text = line[len("description:"):].strip().strip('"')
                self.assertLessEqual(len(text), 1024)


if __name__ == "__main__":
    unittest.main()
