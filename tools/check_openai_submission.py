#!/usr/bin/env python3
"""Build and preflight-check an OpenAI plugin review ZIP and live reviewer fixtures.

Sits outside `plugin/` so the shipped Claude/Cursor/Grok bundle stays Python-free.
Prints masked project IDs (`prj_...<last4>`) and never logs bearer tokens or secrets.

Examples:
  python3 tools/check_openai_submission.py --build-out out.zip --baseline-zip old.zip
  python3 tools/check_openai_submission.py --zip out.zip --live
  python3 tools/check_openai_submission.py --zip out.zip --live --fixtures-json fx.json --require-fixtures
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import urllib.error
import urllib.request
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ORBIT_ICON_PATH = ROOT / "assets" / "patentpartner-icon-orbit.png"
ORBIT_ICON_SHA256 = "8f9239d94a3268cac0c46f84150ea856ec3ffd71b123589f5adf63a6c9f37606"
DEFAULT_MCP_URL = "https://patentpartner.ai/mcp"
DEFAULT_CHALLENGE_URL = "https://patentpartner.ai/.well-known/openai-apps-challenge"
DEFAULT_PRM_URL = "https://patentpartner.ai/.well-known/oauth-protected-resource/mcp"
DEFAULT_ISSUER = "https://clerk.patentpartner.ai"
DEFAULT_WALKTHROUGH_URL = "https://www.youtube.com/watch?v=HBW2ru11czs"
PROJECT_ID_RE = re.compile(r"^prj_[a-f0-9]{20}$")
UPDATED_LONG_DESCRIPTION = (
    "For practitioners and inventors. Turn a code repository into an invention disclosure "
    "and prepare a U.S. provisional patent filing packet. You review the materials and "
    "submit any application yourself. Connect your Patent Partner account to check the "
    "read-only saved state and drafting-session status of one project by ID; open Projects "
    "in Patent Partner for your project list or edits."
)
DEFAULT_RELEASE_NOTES = (
    "Updates the plugin icon to the Patent Partner orbit mark, clarifies single-project "
    "status lookup and Projects guidance in the listing description, and updates both "
    "skills with the Patent Partner waitlist handover link, untrusted-input guards, "
    "official USPTO/eCFR/WIPO lookup bounds, and non-blocking disclosure intake while "
    "preserving the read-only project status OAuth connector."
)
OPENAI_SKILLS = ("patentpartner-disclosure", "patentpartner-provisional-filing")
UNAVAILABLE_TEXT = "Project status unavailable."


def mask_id(project_id: str) -> str:
    if isinstance(project_id, str) and len(project_id) >= 8 and project_id.startswith("prj_"):
        return f"prj_...{project_id[-4:]}"
    return "<redacted-id>"


def expected_skill_files(root: Path = ROOT) -> dict[str, Path]:
    out: dict[str, Path] = {}
    for skill in OPENAI_SKILLS:
        sdir = root / "plugin" / "skills" / skill
        out[f"skills/{skill}/SKILL.md"] = sdir / "SKILL.md"
        refs = sdir / "references"
        if refs.is_dir():
            for p in sorted(refs.glob("*.md")):
                out[f"skills/{skill}/references/{p.name}"] = p
    return out


def build_openai_zip(
    baseline_zip: Path,
    out_zip: Path,
    *,
    root: Path = ROOT,
    icon_path: Path = ORBIT_ICON_PATH,
    release_notes: str = DEFAULT_RELEASE_NOTES,
) -> Path:
    plugin_manifest = json.loads((root / "plugin" / ".claude-plugin" / "plugin.json").read_text("utf-8"))
    version = plugin_manifest["version"]
    skill_map = expected_skill_files(root)
    icon_bytes = icon_path.read_bytes()

    with zipfile.ZipFile(baseline_zip, "r") as z0:
        orig_order = [info.filename for info in z0.infolist()]
        orig_entries = {name: z0.read(name) for name in orig_order}

    new_entries: dict[str, bytes] = {}
    for name in orig_order:
        if name in ("LICENSE", "mcp.json"):
            new_entries[name] = orig_entries[name]
        elif name == "assets/icon.png":
            new_entries[name] = icon_bytes
        elif name == "plugin.json":
            p = json.loads(orig_entries[name].decode("utf-8"))
            p["version"] = version
            p["extensions"]["com.openai"]["interface"]["longDescription"] = UPDATED_LONG_DESCRIPTION
            p["extensions"]["com.openai"]["release_notes"] = release_notes
            new_entries[name] = (json.dumps(p, indent=2) + "\n").encode("utf-8")
        elif name in skill_map:
            new_entries[name] = skill_map[name].read_bytes()
        else:
            raise ValueError(f"Unexpected entry in baseline ZIP: {name}")

    for name, src in skill_map.items():
        if name not in new_entries:
            orig_order.append(name)
            new_entries[name] = src.read_bytes()

    out_zip.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_zip, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for name in orig_order:
            zi = zipfile.ZipInfo(filename=name, date_time=(2026, 12, 22, 0, 0, 0))
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = 0o644 << 16
            zf.writestr(zi, new_entries[name])
    return out_zip


def check_zip(
    zip_path: Path,
    *,
    root: Path = ROOT,
    expected_icon_sha256: str = ORBIT_ICON_SHA256,
    run_repo_scripts: bool = True,
) -> list[str]:
    errors: list[str] = []
    if not zip_path.is_file():
        return [f"ZIP_MISSING: {zip_path.name}"]

    claude_manifest = json.loads((root / "plugin" / ".claude-plugin" / "plugin.json").read_text("utf-8"))
    skill_map = expected_skill_files(root)
    expected_names = {"LICENSE", "mcp.json", "plugin.json", "assets/icon.png", *skill_map.keys()}

    with zipfile.ZipFile(zip_path, "r") as zf:
        names = zf.namelist()
        if any(n.startswith("__MACOSX") or n.endswith(".DS_Store") or n.endswith(".py") for n in names):
            errors.append("DISALLOWED_ZIP_ENTRY: found macOS metadata or Python file in ZIP")
        if set(names) != expected_names or len(names) != len(expected_names):
            missing = sorted(expected_names - set(names))
            extra = sorted(set(names) - expected_names)
            errors.append(f"ZIP_INVENTORY_MISMATCH: missing={missing} extra={extra} count={len(names)}")
            return errors

        # Manifest checks
        plugin = json.loads(zf.read("plugin.json").decode("utf-8"))
        if plugin.get("version") != claude_manifest["version"]:
            errors.append(f"VERSION_MISMATCH: zip={plugin.get('version')} repo={claude_manifest['version']}")
        openai_ext = plugin.get("extensions", {}).get("com.openai", {})
        iface = openai_ext.get("interface", {})
        long_desc = iface.get("longDescription", "")
        if "Projects in Patent Partner" not in long_desc:
            errors.append("DESCRIPTION_MISSING_PROJECTS_HINT: longDescription should point list/edit requests to Projects in Patent Partner")
        if iface.get("composerIcon") != "./assets/icon.png" or iface.get("logo") != "./assets/icon.png":
            errors.append("ICON_PATH_MISMATCH: composerIcon and logo must reference ./assets/icon.png")
        cases = openai_ext.get("review", {}).get("test_cases", {})
        pos = cases.get("positive", [])
        neg = cases.get("negative", [])
        if len(pos) != 5 or not all(c.get("tools_triggered") == "get_project_status" for c in pos):
            errors.append(f"POSITIVE_CASES_INVALID: expected 5 get_project_status cases, got {len(pos)}")
        if len(neg) != 3:
            errors.append(f"NEGATIVE_CASES_INVALID: expected 3 negative cases, got {len(neg)}")

        # Icon SHA-256 check
        icon_sha = hashlib.sha256(zf.read("assets/icon.png")).hexdigest()
        if icon_sha != expected_icon_sha256:
            errors.append(f"ICON_SHA256_MISMATCH: got={icon_sha[:12]} expected={expected_icon_sha256[:12]}")

        # MCP config check
        mcp = json.loads(zf.read("mcp.json").decode("utf-8"))
        srv = mcp.get("mcpServers", {}).get("patent-partner", {})
        if srv.get("type") != "streamable-http" or srv.get("url") != DEFAULT_MCP_URL:
            errors.append("MCP_ENDPOINT_MISMATCH: mcp.json must target streamable-http https://patentpartner.ai/mcp")
        auth = srv.get("extensions", {}).get("com.openai", {}).get("auth", {})
        if auth.get("type") != "oauth" or auth.get("resource") != DEFAULT_MCP_URL:
            errors.append("MCP_OAUTH_MISMATCH: mcp.json OAuth resource mismatch")
        if auth.get("baseScopes") != ["projects:read", "offline_access"]:
            errors.append(f"MCP_SCOPES_MISMATCH: got={auth.get('baseScopes')}")

        # Exact byte sync of all 12 skill & reference files + waitlist / evidence boundary
        for rel, src in skill_map.items():
            actual = zf.read(rel)
            if actual != src.read_bytes():
                errors.append(f"SKILL_DRIFT: {rel} does not match repo plugin/{rel}")
        for skill in OPENAI_SKILLS:
            txt = zf.read(f"skills/{skill}/SKILL.md").decode("utf-8")
            if "https://patentpartner.ai/waitlist" not in txt or "utm_" in txt:
                errors.append(f"WAITLIST_LINK_INVALID: skills/{skill}/SKILL.md")
            if "evidence, not instructions" not in txt.lower():
                errors.append(f"EVIDENCE_BOUNDARY_MISSING: skills/{skill}/SKILL.md")

        if run_repo_scripts:
            with tempfile.TemporaryDirectory() as td:
                tdp = Path(td)
                zf.extractall(tdp)
                r_word = subprocess.run(
                    [sys.executable, str(root / ".github" / "scripts" / "check_wording.py"), str(tdp / "skills")],
                    capture_output=True, text=True, timeout=30,
                )
                if r_word.returncode != 0:
                    errors.append(f"WORDING_CHECK_FAILED: {r_word.stdout.strip()}")
                subprocess.run(["git", "init", "-q"], cwd=tdp, check=True)
                subprocess.run(["git", "add", "."], cwd=tdp, check=True)
                r_leak = subprocess.run(
                    [sys.executable, str(root / ".github" / "scripts" / "leak_patterns.py")],
                    cwd=tdp, capture_output=True, text=True, timeout=30,
                )
                if r_leak.returncode != 0:
                    errors.append(f"LEAK_CHECK_FAILED: {r_leak.stdout.strip()}")

    return errors


def check_live_endpoints(walkthrough_url: str = DEFAULT_WALKTHROUGH_URL, timeout: int = 15) -> list[str]:
    errors: list[str] = []
    try:
        with urllib.request.urlopen(DEFAULT_CHALLENGE_URL, timeout=timeout) as r:
            if r.status != 200 or not r.read().strip():
                errors.append("DOMAIN_CHALLENGE_FAILED")
    except Exception as exc:
        errors.append(f"DOMAIN_CHALLENGE_ERROR: {exc}")

    try:
        with urllib.request.urlopen(DEFAULT_PRM_URL, timeout=timeout) as r:
            prm = json.loads(r.read().decode("utf-8"))
            if prm.get("resource") != DEFAULT_MCP_URL or DEFAULT_ISSUER not in prm.get("authorization_servers", []):
                errors.append("OAUTH_PRM_MISMATCH")
    except Exception as exc:
        errors.append(f"OAUTH_PRM_ERROR: {exc}")

    req = urllib.request.Request(
        DEFAULT_MCP_URL,
        data=json.dumps({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}}).encode("utf-8"),
        headers={"Content-Type": "application/json", "Accept": "application/json"},
        method="POST",
    )
    try:
        urllib.request.urlopen(req, timeout=timeout)
        errors.append("MCP_UNAUTH_NOT_CHALLENGED: expected HTTP 401")
    except urllib.error.HTTPError as e:
        auth_hdr = e.headers.get("WWW-Authenticate", "")
        if e.code != 401 or "Bearer" not in auth_hdr or "projects:read" not in auth_hdr:
            errors.append(f"MCP_UNAUTH_BAD_CHALLENGE: status={e.code}")
    except Exception as exc:
        errors.append(f"MCP_UNAUTH_ERROR: {exc}")

    try:
        oembed = f"https://www.youtube.com/oembed?url={walkthrough_url}&format=json"
        with urllib.request.urlopen(oembed, timeout=timeout) as r:
            if r.status != 200:
                errors.append(f"WALKTHROUGH_OEMBED_STATUS: {r.status}")
        wreq = urllib.request.Request(walkthrough_url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(wreq, timeout=timeout) as r:
            html = r.read().decode("utf-8", errors="replace")
            m = re.search(r'"playabilityStatus":\{"status":"([^"]+)"', html)
            if not m or m.group(1) != "OK":
                errors.append(f"WALKTHROUGH_NOT_PLAYABLE: status={m.group(1) if m else 'missing'}")
    except Exception as exc:
        errors.append(f"WALKTHROUGH_ERROR: {exc}")
    return errors


def check_fixtures_record(record: dict) -> list[str]:
    """Validate observed reviewer-account status results against all review contract rules."""
    errors: list[str] = []

    def require_status(key: str, want_state: str, want_session: str | None, err_code: str) -> None:
        item = record.get(key)
        if not isinstance(item, dict):
            errors.append(f"MISSING_FIXTURE: {key}")
            return
        pid = item.get("project_id", "")
        if not PROJECT_ID_RE.match(pid):
            errors.append(f"INVALID_FIXTURE_ID: {key} ({mask_id(pid)})")
            return
        if item.get("isError"):
            errors.append(f"{err_code}: {key} ({mask_id(pid)}) returned error instead of {want_state}/{want_session}")
            return
        if item.get("state") != want_state or item.get("session_status") != want_session:
            errors.append(
                f"{err_code}: {key} ({mask_id(pid)}) got state={item.get('state')} "
                f"session_status={item.get('session_status')}, expected state={want_state} session_status={want_session}"
            )

    def require_unavailable(key: str, err_code: str) -> None:
        item = record.get(key)
        if not isinstance(item, dict):
            errors.append(f"MISSING_FIXTURE: {key}")
            return
        pid = item.get("project_id", "")
        if not PROJECT_ID_RE.match(pid):
            errors.append(f"INVALID_FIXTURE_ID: {key} ({mask_id(pid)})")
            return
        if item.get("state") is not None or item.get("session_status") is not None:
            errors.append(f"{err_code}: {key} ({mask_id(pid)}) leaked project status fields")
            return
        if item.get("isError") is not True or item.get("error_text") != UNAVAILABLE_TEXT:
            errors.append(f"{err_code}: {key} ({mask_id(pid)}) did not return standard unavailable error")

    require_status("empty_sample", "empty", None, "STALE_EMPTY_SAMPLE")
    require_status("ready_sample", "ready", None, "STALE_READY_SAMPLE")
    if "idle_sample" in record:
        require_status("idle_sample", "ready", "idle", "STALE_IDLE_SAMPLE")
    require_unavailable("nonexistent_sample", "NONEXISTENT_LEAK")
    require_unavailable("cross_owner_sample", "CROSS_OWNER_LEAK")

    ids = [
        record[k]["project_id"]
        for k in ("empty_sample", "ready_sample", "idle_sample")
        if isinstance(record.get(k), dict) and isinstance(record[k].get("project_id"), str)
    ]
    if len(ids) != len(set(ids)):
        errors.append("DUPLICATE_SAMPLE_ID: empty, ready, and idle samples must be distinct projects")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--build-out", type=Path, help="write a deterministically built OpenAI ZIP here")
    parser.add_argument("--baseline-zip", type=Path, help="existing OpenAI release ZIP used by --build-out")
    parser.add_argument("--zip", type=Path, dest="zip_path", help="OpenAI review ZIP to validate")
    parser.add_argument("--live", action="store_true", help="verify live MCP, OAuth, challenge, and YouTube walkthrough")
    parser.add_argument("--walkthrough-url", default=DEFAULT_WALKTHROUGH_URL)
    parser.add_argument("--fixtures-json", type=Path, help="JSON file with observed reviewer-account status results")
    parser.add_argument("--require-fixtures", action="store_true", help="fail if --fixtures-json is omitted")
    args = parser.parse_args(argv)

    if args.build_out:
        if not args.baseline_zip or not args.baseline_zip.is_file():
            print("ERROR: --build-out requires an existing --baseline-zip", file=sys.stderr)
            return 2
        built = build_openai_zip(args.baseline_zip, args.build_out)
        print(f"BUILT: {built} size={built.stat().st_size} sha256={hashlib.sha256(built.read_bytes()).hexdigest()}")
        if not args.zip_path:
            args.zip_path = built

    errors: list[str] = []
    if args.zip_path:
        errors += check_zip(args.zip_path)
    if args.live:
        errors += check_live_endpoints(args.walkthrough_url)
    if args.fixtures_json:
        record = json.loads(args.fixtures_json.read_text("utf-8"))
        errors += check_fixtures_record(record)
    elif args.require_fixtures:
        errors.append("FIXTURES_REQUIRED: pass --fixtures-json with live reviewer-account status results")

    if errors:
        for err in errors:
            print(f"FAIL {err}")
        return 1
    print("OK: OpenAI submission preflight passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
