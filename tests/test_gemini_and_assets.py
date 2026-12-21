"""Checks for the Gemini CLI extension manifest and solid-plate square brand logos.

Run: python3 -m unittest discover -s tests -v
"""

import json
import re
import struct
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GEMINI_MANIFEST = ROOT / "gemini-extension.json"
CLAUDE_MANIFEST = ROOT / "plugin" / ".claude-plugin" / "plugin.json"
LOGO_SVG = ROOT / "assets" / "patentpartner-logo-square-solid.svg"
LOGO_PNG = ROOT / "assets" / "patentpartner-logo-square-solid.png"


class GeminiExtensionTest(unittest.TestCase):
    def test_manifest_schema_and_version_match(self):
        self.assertTrue(GEMINI_MANIFEST.is_file(), "gemini-extension.json must exist at repo root")
        data = json.loads(GEMINI_MANIFEST.read_text(encoding="utf-8"))
        claude = json.loads(CLAUDE_MANIFEST.read_text(encoding="utf-8"))

        name = data.get("name", "")
        self.assertRegex(name, r"^[a-z0-9-]+$", "extension name must be lowercase kebab-case")
        self.assertEqual(name, claude["name"])

        version = data.get("version", "")
        self.assertRegex(version, r"^\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?$")
        self.assertEqual(version, claude["version"])

        self.assertTrue(isinstance(data.get("description"), str) and data["description"].strip())
        ctx = data.get("contextFileName")
        self.assertEqual(ctx, "GEMINI.md")
        ctx_path = (ROOT / ctx).resolve()
        self.assertTrue(ctx_path.is_relative_to(ROOT.resolve()))
        self.assertTrue(ctx_path.is_file(), "referenced GEMINI.md must exist")

        mcp_servers = data.get("mcpServers")
        if mcp_servers is not None:
            self.assertIsInstance(mcp_servers, dict)
            for server_name, cfg in mcp_servers.items():
                self.assertIsInstance(cfg, dict, server_name)
                self.assertNotIn("httpUrl", cfg, "avoid deprecated httpUrl; use type=http + url")

    def test_gemini_context_wires_public_skills(self):
        text = (ROOT / "GEMINI.md").read_text(encoding="utf-8")
        for skill in ("patentpartner-disclosure", "patentpartner-provisional-filing"):
            rel = f"plugin/skills/{skill}/SKILL.md"
            self.assertIn(rel, text)
            self.assertTrue((ROOT / rel).is_file())


class SquareSolidLogoTest(unittest.TestCase):
    def test_svg_has_solid_square_background(self):
        svg = LOGO_SVG.read_text(encoding="utf-8")
        self.assertIn('fill="#526553"', svg)
        self.assertNotRegex(svg, r'<rect[^>]*\brx="(?!0")[^"]+"')

    def test_png_is_1024_square_opaque_rgb(self):
        raw = LOGO_PNG.read_bytes()
        self.assertEqual(raw[:8], b"\x89PNG\r\n\x1a\n")
        width, height, bit_depth, color_type = struct.unpack(">IIBB", raw[16:26])
        self.assertEqual((width, height), (1024, 1024))
        self.assertEqual(bit_depth, 8)
        self.assertEqual(color_type, 2, "PNG must be 24-bit RGB (color_type=2) with no alpha channel")


if __name__ == "__main__":
    unittest.main()
