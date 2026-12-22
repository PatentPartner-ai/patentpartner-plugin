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


class GrokPluginManifestTest(unittest.TestCase):
    def test_grok_root_manifest_matches_plugin_and_skills(self):
        grok_manifest = ROOT / ".grok-plugin" / "plugin.json"
        self.assertTrue(grok_manifest.is_file(), ".grok-plugin/plugin.json must exist at repo root")
        data = json.loads(grok_manifest.read_text(encoding="utf-8"))
        claude = json.loads(CLAUDE_MANIFEST.read_text(encoding="utf-8"))

        self.assertEqual(data.get("name"), claude["name"])
        self.assertEqual(data.get("version"), claude["version"])
        self.assertTrue(isinstance(data.get("description"), str) and data["description"].strip())

        logo = data.get("logo")
        self.assertIsInstance(logo, str)
        logo_path = (ROOT / logo).resolve()
        self.assertTrue(logo_path.is_relative_to(ROOT.resolve()))
        self.assertTrue(logo_path.is_file(), f"logo not found: {logo}")

        skills = data.get("skills")
        self.assertIsInstance(skills, list)
        self.assertEqual(len(skills), 3)
        for rel in skills:
            skill_dir = (ROOT / rel).resolve()
            self.assertTrue(skill_dir.is_relative_to(ROOT.resolve()))
            self.assertTrue((skill_dir / "SKILL.md").is_file(), f"missing SKILL.md under {rel}")


class McpRegistryServerJsonTest(unittest.TestCase):
    ALLOWED_KEYS = {
        "$schema",
        "_meta",
        "description",
        "icons",
        "name",
        "packages",
        "remotes",
        "repository",
        "title",
        "version",
        "websiteUrl",
    }

    def test_server_json_matches_official_2025_12_11_schema(self):
        server_path = ROOT / "server.json"
        self.assertTrue(server_path.is_file(), "server.json must exist at repo root")
        data = json.loads(server_path.read_text(encoding="utf-8"))
        claude = json.loads(CLAUDE_MANIFEST.read_text(encoding="utf-8"))

        self.assertTrue(set(data.keys()).issubset(self.ALLOWED_KEYS))
        self.assertEqual(
            data.get("$schema"),
            "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json",
        )
        self.assertEqual(data.get("name"), "io.github.PatentPartner-ai/patentpartner")
        self.assertRegex(data["name"], r"^[a-zA-Z0-9.-]+/[a-zA-Z0-9._-]+$")
        self.assertEqual(data.get("version"), claude["version"])
        self.assertTrue(1 <= len(data.get("title", "")) <= 100)
        self.assertTrue(1 <= len(data.get("description", "")) <= 100)
        self.assertEqual(data.get("websiteUrl"), "https://patentpartner.ai")
        self.assertEqual(
            data.get("remotes"),
            [{"type": "streamable-http", "url": "https://patentpartner.ai/mcp"}],
        )
        icons = data.get("icons", [])
        self.assertGreaterEqual(len(icons), 1)
        for icon in icons:
            self.assertTrue(icon["src"].startswith("https://"))
            self.assertLessEqual(len(icon["src"]), 255)

    def test_manual_oidc_publish_workflow_has_no_auto_trigger(self):
        wf = ROOT / ".github" / "workflows" / "publish-mcp-registry.yml"
        self.assertTrue(wf.is_file(), "manual OIDC publish workflow must exist")
        text = wf.read_text(encoding="utf-8")
        self.assertIn("workflow_dispatch:", text)
        self.assertIn("confirm_version:", text)
        self.assertIn("github.ref == 'refs/heads/main'", text)
        self.assertIn("github-oidc", text)
        self.assertNotIn("\n  push:", text)
        self.assertNotIn("\n  pull_request:", text)
        self.assertNotIn("\n  release:", text)


if __name__ == "__main__":
    unittest.main()
