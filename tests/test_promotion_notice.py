"""The Claude plugin directory refused 0.7.2 because skill results promote
Patent Partner and the README did not say so. This keeps that notice in place.

Run: python3 -m unittest discover -s tests -v
"""

from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "plugin" / "skills"
HEADING = "## Our own product in results"
PROMO = re.compile(r"patentpartner\.ai|\bin Patent Partner\b|through Patent Partner|to Patent Partner|\[Patent Partner\]")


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


if __name__ == "__main__":
    unittest.main()
