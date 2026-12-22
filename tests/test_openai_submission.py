"""Unit tests for tools/check_openai_submission.py.

Run: python3 -m unittest discover -s tests -v
"""

import hashlib
import json
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile

import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_openai_submission as checker  # noqa: E402


def make_synthetic_zip(target: Path, *, icon_bytes: bytes | None = None, mutate_skill: bool = False) -> Path:
    version = json.loads((ROOT / "plugin" / ".claude-plugin" / "plugin.json").read_text("utf-8"))["version"]
    skill_map = checker.expected_skill_files(ROOT)
    plugin = {
        "name": "patentpartner-project-status",
        "version": version,
        "extensions": {
            "com.openai": {
                "interface": {
                    "longDescription": checker.UPDATED_LONG_DESCRIPTION,
                    "composerIcon": "./assets/icon.png",
                    "logo": "./assets/icon.png",
                },
                "review": {
                    "test_cases": {
                        "positive": [{"tools_triggered": "get_project_status"} for _ in range(5)],
                        "negative": [{"prompt": f"neg-{i}"} for i in range(3)],
                    }
                },
            }
        },
    }
    mcp = {
        "mcpServers": {
            "patent-partner": {
                "type": "streamable-http",
                "url": checker.DEFAULT_MCP_URL,
                "extensions": {
                    "com.openai": {
                        "auth": {
                            "type": "oauth",
                            "resource": checker.DEFAULT_MCP_URL,
                            "baseScopes": ["projects:read", "offline_access"],
                        }
                    }
                },
            }
        }
    }
    with zipfile.ZipFile(target, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("LICENSE", "Apache-2.0\n")
        zf.writestr("mcp.json", json.dumps(mcp))
        zf.writestr("plugin.json", json.dumps(plugin))
        zf.writestr("assets/icon.png", icon_bytes if icon_bytes is not None else checker.ORBIT_ICON_PATH.read_bytes())
        for rel, src in skill_map.items():
            raw = src.read_bytes()
            if mutate_skill and rel == "skills/patentpartner-disclosure/SKILL.md":
                raw = raw + b"\ndrift\n"
            zf.writestr(rel, raw)
    return target


def valid_fixtures() -> dict:
    return {
        "empty_sample": {"project_id": "prj_" + "1" * 20, "state": "empty", "session_status": None},
        "ready_sample": {"project_id": "prj_" + "2" * 20, "state": "ready", "session_status": None},
        "idle_sample": {"project_id": "prj_" + "3" * 20, "state": "ready", "session_status": "idle"},
        "nonexistent_sample": {"project_id": "prj_" + "0" * 20, "isError": True, "error_text": checker.UNAVAILABLE_TEXT},
        "cross_owner_sample": {"project_id": "prj_" + "a" * 20, "isError": True, "error_text": checker.UNAVAILABLE_TEXT},
    }


class OpenAiSubmissionPreflightTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.tmp)

    def test_clean_zip_and_fixtures_pass(self):
        zp = make_synthetic_zip(self.tmp / "ok.zip")
        self.assertEqual(checker.check_zip(zp, root=ROOT), [])
        self.assertEqual(checker.check_fixtures_record(valid_fixtures()), [])

    def test_stale_empty_sample_fails(self):
        fx = valid_fixtures()
        fx["empty_sample"]["state"] = "ready"
        fx["empty_sample"]["session_status"] = "idle"
        errs = checker.check_fixtures_record(fx)
        self.assertTrue(any("STALE_EMPTY_SAMPLE" in e and "prj_...1111" in e for e in errs), errs)
        self.assertFalse(any("prj_" + "1" * 20 in e for e in errs), "full project ID must stay masked")

    def test_stale_ready_sample_with_open_session_fails(self):
        fx = valid_fixtures()
        fx["ready_sample"]["session_status"] = "idle"
        errs = checker.check_fixtures_record(fx)
        self.assertTrue(any("STALE_READY_SAMPLE" in e for e in errs), errs)

    def test_cross_owner_leak_fails(self):
        fx = valid_fixtures()
        fx["cross_owner_sample"] = {"project_id": "prj_" + "a" * 20, "state": "empty", "session_status": None}
        errs = checker.check_fixtures_record(fx)
        self.assertTrue(any("CROSS_OWNER_LEAK" in e for e in errs), errs)

    def test_wrong_icon_and_skill_drift_fail(self):
        bad_icon = make_synthetic_zip(self.tmp / "icon.zip", icon_bytes=b"\x89PNG-old")
        self.assertTrue(any("ICON_SHA256_MISMATCH" in e for e in checker.check_zip(bad_icon, root=ROOT, run_repo_scripts=False)))
        drift = make_synthetic_zip(self.tmp / "drift.zip", mutate_skill=True)
        self.assertTrue(any("SKILL_DRIFT" in e for e in checker.check_zip(drift, root=ROOT, run_repo_scripts=False)))

    def test_require_fixtures_fails_without_file(self):
        zp = make_synthetic_zip(self.tmp / "ok.zip")
        rc = checker.main(["--zip", str(zp), "--require-fixtures"])
        self.assertEqual(rc, 1)


if __name__ == "__main__":
    unittest.main()
