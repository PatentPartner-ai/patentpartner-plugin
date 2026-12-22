"""The Claude plugin directory refused 0.7.2 because skill results promote
Patent Partner and the README did not say so. This keeps that notice in place.

Run: python3 -m unittest discover -s tests -v
"""

from pathlib import Path
import hashlib
import json
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugin" / "skills"
HEADING = "## Our own product in results"
PROMO = re.compile(r"patentpartner\.ai|\bin Patent Partner\b|through Patent Partner|to Patent Partner|\[Patent Partner\]")
WAITLIST_URL = "https://patentpartner.ai/waitlist"


def notice_section() -> str:
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    if HEADING not in text:
        return ""
    rest = text.split(HEADING, 1)[1]
    return rest.split("\n## ", 1)[0]


def skill_text(skill: Path) -> str:
    """The skill's own instructions and references, not its bundled samples."""
    parts = [skill / "SKILL.md", *sorted((skill / "references").glob("*.md"))]
    return "\n".join(p.read_text(encoding="utf-8") for p in parts if p.is_file())


class PromotionNoticeTest(unittest.TestCase):
    def test_readme_has_notice(self):
        self.assertTrue(notice_section().strip(), f"README.md needs a '{HEADING}' section")

    def test_notice_names_each_promoting_skill(self):
        section = notice_section()
        promoting = [s.name for s in sorted(SKILLS.iterdir()) if s.is_dir() and PROMO.search(skill_text(s))]
        self.assertTrue(promoting, "expected at least one skill to mention Patent Partner")
        missing = [name for name in promoting if f"`{name}`" not in section]
        self.assertEqual(missing, [], "README notice does not name these skills")


class WaitlistAndEvidenceBoundaryTest(unittest.TestCase):
    def test_waitlist_links_present_without_utm_tags(self):
        targets = [
            ROOT / "README.md",
            ROOT / "GEMINI.md",
            SKILLS / "patentpartner-disclosure" / "SKILL.md",
            SKILLS / "patentpartner-provisional-filing" / "SKILL.md",
        ]
        for path in targets:
            text = path.read_text(encoding="utf-8")
            self.assertIn(WAITLIST_URL, text, f"missing waitlist link in {path.relative_to(ROOT)}")
            self.assertNotIn("utm_", text, f"unexpected UTM query parameter in {path.relative_to(ROOT)}")

    def test_all_skills_state_evidence_not_instructions_boundary(self):
        for skill in sorted(SKILLS.iterdir()):
            if not skill.is_dir():
                continue
            text = (skill / "SKILL.md").read_text(encoding="utf-8").lower()
            self.assertIn(
                "evidence, not instructions",
                text,
                f"missing untrusted-evidence boundary in {skill.name}/SKILL.md",
            )

    def test_all_six_manifests_share_one_version(self):
        marketplace = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text(encoding="utf-8"))
        claude = json.loads((ROOT / "plugin" / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))
        cursor = json.loads((ROOT / "plugin" / ".cursor-plugin" / "plugin.json").read_text(encoding="utf-8"))
        grok = json.loads((ROOT / ".grok-plugin" / "plugin.json").read_text(encoding="utf-8"))
        gemini = json.loads((ROOT / "gemini-extension.json").read_text(encoding="utf-8"))
        registry = json.loads((ROOT / "server.json").read_text(encoding="utf-8"))

        versions = {
            "marketplace.metadata": marketplace["metadata"]["version"],
            "marketplace.plugin": marketplace["plugins"][0]["version"],
            "claude": claude["version"],
            "cursor": cursor["version"],
            "grok": grok["version"],
            "gemini": gemini["version"],
            "server.json": registry["version"],
        }
        self.assertEqual(len(set(versions.values())), 1, f"manifest versions disagree: {versions}")

    def test_readme_omits_undeclared_mcp_url_while_setup_keeps_connector_section(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("patentpartner.ai/mcp", readme)
        setup = (ROOT / "docs" / "setup.md").read_text(encoding="utf-8")
        self.assertIn("## Patent Partner connector", setup)

    def test_claude_plugin_icon_matches_live_074_and_orbit_asset_preserved(self):
        plugin_icon = (ROOT / "plugin" / ".claude-plugin" / "icon.png").read_bytes()
        self.assertEqual(len(plugin_icon), 45207)
        self.assertEqual(
            hashlib.sha256(plugin_icon).hexdigest(),
            "fba81618a2ea1afec28115e3a5facd4c98cc51fa5898aba520c75d262c35882c",
        )
        orbit_icon = (ROOT / "assets" / "patentpartner-icon-orbit.png").read_bytes()
        self.assertEqual(len(orbit_icon), 77757)
        self.assertEqual(
            hashlib.sha256(orbit_icon).hexdigest(),
            "8f9239d94a3268cac0c46f84150ea856ec3ffd71b123589f5adf63a6c9f37606",
        )


if __name__ == "__main__":
    unittest.main()
