"""Tests for .github/scripts/check_bundle.py, the shipped-bundle file-type check.

Run: python3 -m unittest discover -s tests -v
"""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
CHECK = ROOT / ".github" / "scripts" / "check_bundle.py"


def run(root):
    return subprocess.run([sys.executable, "-I", str(CHECK), "--root", str(root)],
                          capture_output=True, text=True, timeout=30)


class BundleCheckTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)
        (self.tmp / ".claude-plugin").mkdir()
        (self.tmp / ".claude-plugin" / "marketplace.json").write_text(
            json.dumps({"plugins": [{"name": "p", "source": "./plugin"}]}))
        skill = self.tmp / "plugin" / "skills" / "s"
        skill.mkdir(parents=True)
        (skill / "SKILL.md").write_text("# s\n")
        (self.tmp / "plugin" / "LICENSE").write_text("license\n")
        (self.tmp / "plugin" / "icon.png").write_bytes(b"\x89PNG")

    def test_this_repository_bundle_is_clean(self):
        result = run(ROOT)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_clean_bundle_passes(self):
        self.assertEqual(run(self.tmp).returncode, 0)

    def test_python_file_fails(self):
        (self.tmp / "plugin" / "scripts").mkdir()
        (self.tmp / "plugin" / "scripts" / "tool.py").write_text("print(1)\n")
        result = run(self.tmp)
        self.assertEqual(result.returncode, 1)
        self.assertIn("plugin/scripts/tool.py: Python file", result.stdout)

    def test_python_shebang_without_suffix_fails(self):
        (self.tmp / "plugin" / "tool").write_text("#!/usr/bin/env python3\nprint(1)\n")
        result = run(self.tmp)
        self.assertEqual(result.returncode, 1)
        self.assertIn("plugin/tool: Python file", result.stdout)

    def test_bytecode_cache_fails(self):
        (self.tmp / "plugin" / "__pycache__").mkdir()
        (self.tmp / "plugin" / "__pycache__" / "x.cpython-313.pyc").write_bytes(b"\0")
        self.assertEqual(run(self.tmp).returncode, 1)

    def test_other_script_type_fails(self):
        (self.tmp / "plugin" / "run.sh").write_text("#!/bin/sh\n")
        result = run(self.tmp)
        self.assertEqual(result.returncode, 1)
        self.assertIn("not in the scanned-and-passed set", result.stdout)

    def test_license_below_top_level_fails(self):
        (self.tmp / "plugin" / "skills" / "s" / "LICENSE").write_text("print(1)\n")
        self.assertEqual(run(self.tmp).returncode, 1)

    def test_non_path_source_is_a_setup_error(self):
        (self.tmp / ".claude-plugin" / "marketplace.json").write_text(
            json.dumps({"plugins": [{"name": "p", "source": {"source": "github", "repo": "o/r"}}]}))
        self.assertEqual(run(self.tmp).returncode, 2)

    def test_empty_plugin_list_is_a_setup_error(self):
        (self.tmp / ".claude-plugin" / "marketplace.json").write_text(json.dumps({"plugins": []}))
        self.assertEqual(run(self.tmp).returncode, 2)

    def test_missing_manifest_is_a_setup_error(self):
        (self.tmp / ".claude-plugin" / "marketplace.json").unlink()
        self.assertEqual(run(self.tmp).returncode, 2)


if __name__ == "__main__":
    unittest.main()
