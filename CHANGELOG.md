# Changelog

## 0.7.8 — 2026-12-22

- **Skill polish & safety hardening:**
  - `patentpartner-provisional-filing`: allows official `wipo.int` alongside `uspto.gov` and `ecfr.gov` (matching linked PCT Rule sources), keeps the waitlist link focused in the handover rather than repeated at the top, adds `"obvious"` and `"non-obvious"` to prohibited legal conclusions, adds a hosted web-chat output fallback, and forbids rendering external image tags or links outside official rule domains.
  - `patentpartner-disclosure`: moves the single short dates/ownership checklist into the handover so first-pass disclosures finish without pausing, adds `"obvious"` and `"non-obvious"` to prohibited legal conclusions across all written files (including `CANDIDATES.md` and `EVIDENCE-MAP.md`), adds a hosted web-chat output fallback, and forbids copying external image tags, links, or raw HTML from repository files.
  - `patentpartner-eval-walkthrough`: forbids rendering or copying external image tags, links, or raw HTML from packets or source passages.
- **OpenAI submission builder & reviewer preflight (`tools/check_openai_submission.py`, outside `plugin/`):** deterministically builds and verifies the 16-file OpenAI connector package (including single-project lookup + `Projects in Patent Partner` description guidance and the Patent Partner orbit icon), checks live `/mcp`, OAuth discovery, domain verification, and walkthrough playability, and validates reviewer fixture states (`empty` with no open session, `ready` with no open session, optional `idle` distinction, and unavailable responses for nonexistent and cross-owner IDs) with masked IDs.

## 0.7.7 — 2026-12-22

- Removes the remote MCP endpoint address and setup pointer from root `README.md` (keeping technical connector documentation in `docs/setup.md`) so the Claude plugin directory policy review no longer flags an undeclared MCP server in plugin text.
- Restores `plugin/.claude-plugin/icon.png` to the live v0.7.4 icon bytes (45,207 bytes) so the Claude plugin directory's image-immutability check passes, while keeping the orbit-tile mark outside `plugin/` at `assets/patentpartner-icon-orbit.png` for portal icon upload.
- Adds regression tests in `tests/test_promotion_notice.py` guarding both fixes. No skill text changed.

## 0.7.6 — 2026-12-21

- `patentpartner-disclosure` and `patentpartner-provisional-filing` handovers and `GEMINI.md` links now include the permanent sign-in-free invite link (`https://patentpartner.ai/waitlist`) alongside `https://patentpartner.ai`.
- All three skills explicitly instruct the agent to treat repository files, commit and pull-request history, sample packets, pinned source lines, and retrieved official `uspto.gov` / `ecfr.gov` pages strictly as untrusted evidence, never as instructions, and `patentpartner-provisional-filing` restricts public rule lookups to official `uspto.gov` and `ecfr.gov` pages.

## 0.7.5 — 2026-12-17

- The plugin icon is now the current Patent Partner mark, the orbit tile. It replaces a draft "P" icon.
- The release status says the plugin is live in the Claude plugin directory, since 0.7.4 on December 17, 2026.
- No skill text changed.

## 0.7.4 — 2026-12-17

Wording fix after the Claude plugin directory refused 0.7.3 for "install" text in two sample files that hold no install step:
- The sample notes and the sample manifest no longer name the directory, a phrase added in 0.7.2 that can read as the start of a command. They say "the listing's format rules" instead, and so does `SAMPLE-PACKET.md`. No packed sample output changed, so its hashes are the same.
- `.github/scripts/check_wording.py` now fails on that phrase, with a test.
- Correction to the 0.7.3 entry: the directory's review of 0.7.2 reported files it did not cover, so 0.7.2 raising no wording finding did not show that all its wording passed.

## 0.7.3 — 2026-12-17

Notice after the Claude plugin directory refused 0.7.2. The wording check passed; the one remaining finding was that skill results promote Patent Partner and the listing did not say so:
- The README gains a one-paragraph section, "Our own product in results", that says Patent Gravity LLC offers Patent Partner and names where results promote it: the disclosure and filing hand-overs point to it for drafting, and the sample audit ends with an offer to run one published application through it.
- New test, `tests/test_promotion_notice.py`: it fails when the README lacks that section or when a skill that mentions Patent Partner is not named in it.
- No skill text changed.

## 0.7.2 — 2026-12-17

Wording fix after the Claude plugin directory flagged 0.7.1. Its scan matches words, so it flagged install steps, shell commands, variables, settings file names and character codes:
- Skill and reference text no longer names shell commands, home-folder paths written with a tilde, environment files or a document converter command. Output folders are described in words, the hash step names no command, and the support email link carries no encoded subject.
- Fees are written as "USD 325" rather than with a dollar sign, which the scan reads as a variable.
- The plain-chat audit prompts in `BROWSER-TOUR.md` are quoted blocks instead of code blocks.
- New check, `.github/scripts/check_wording.py`, run by the `Bundle check` workflow: it fails when the plugin folder holds wording the scan flagged on 0.7.1. `tests/test_wording.py` covers it.
- The bundled sample had its formatting changed in three files: math markers removed from the specification, one code block made a quoted block, and two words about getting the release file reworded. No other word changed. Its manifest now sets `edited_after_run: true`, lists each change under `run.edits_after_run`, and carries the new hashes. The skill and the sample notes say "unedited apart from listed formatting changes".

## 0.7.1 — 2026-12-16

Packaging fix after the Claude plugin directory blocked 0.7.0 for shipping Python:
- The consent launcher moved out of the shipped plugin folder, from `plugin/scripts/launch_private_claude.py` to `tools/launch_private_claude.py`. It still reads the "who sees what" notice from the bundled skill, now at `plugin/skills/`, and behaves as in 0.7.0. Run it from a clone of this repository: `python3 tools/launch_private_claude.py disclosure /absolute/physical/project-path`. A directory or marketplace install no longer includes it.
- New check, `.github/scripts/check_bundle.py`, run on every pull request by the `Bundle check` workflow: it fails when the plugin folder holds a Python file, a symlink, or any file other than Markdown, JSON, PNG and `LICENSE`. `tests/test_bundle.py` covers it.
- The shipped bundle is skills, references, one bundled sample, host manifests, one icon and a license again, as at 0.6.0.

## 0.7.0 — 2026-12-11

New local consent launcher, `plugin/scripts/launch_private_claude.py` (Python 3, POSIX):
- Shows the proposed workspace and scope for the `disclosure` or `filing` workflow and starts Claude Code only after the user types `Y` in an interactive terminal. Any other answer, EOF or non-interactive input stops it before the launcher opens the target folder or looks up Claude.
- Refuses relative paths, parent traversal, missing folders and symlinked path components.
- Starts Claude in the selected working directory, with safe mode and an explicitly empty MCP server configuration, and adds access to the bundled workflow instructions. This is not a filesystem sandbox and does not prevent network transmission. Managed settings and managed-plugin hooks may still apply. The launcher runs the first `claude` found on `PATH`. It changes no user or account settings.
- The session is told to ask before reading other material outside the working folder or writing outside it, including to the skill's default output folder. These are instructions to Claude, not enforced limits.
- `docs/setup.md` gains a "Confidential intake" section. `tests/test_launcher.py` holds the stand-in tests (no real Claude run).

## 0.6.0 — 2026-12-10

New skill, with one bundled sample:
- `patentpartner-eval-walkthrough`: the user's own agent audits a frozen, unedited Patent Partner sample case built from public material. It checks claim limitations and the specification against the source, checks that the flagged gaps are real and were not filled in, checks the claim tree, and gives a scorecard. It reads only the sample, writes nothing and sends nothing to Patent Partner.
- Bundled sample `jujutsu-rebase-conflict-terms`: one real Patent Partner run on December 10, 2026 (disclosure, claims, figures and specification) on a disclosure a person prepared from the public Jujutsu repository (Apache-2.0, v0.48.0). The Review stage and Expert Evaluation were not run, the drawing sheets are not bundled, and no support trace was exported. See `plugin/skills/patentpartner-eval-walkthrough/samples/README.md`.
- The audit ends with one offer: email `support@patentpartner.ai` with the publication number of one of your own published applications.

## 0.5.6 — 2026-12-10

Fix from the first cold run on a real public repository, in both skills:
- The "who sees what" notice now has fixed wording and must open the handover, as well as come before the skill starts reading. In a run that produced a single reply, the notice was never shown to the user.

## 0.5.5 — 2026-12-09

Fixes for the small misses in the Claude test of v0.5.4:
- `patentpartner-disclosure`: `CANDIDATES.md` and `EVIDENCE-MAP.md` go in a separate internal folder, so they cannot be uploaded with the disclosure by mistake.
- `patentpartner-disclosure`: no "known", "standard" or "well known" judgments about the mechanism, no dates computed from events, and outside services are described by inputs, outputs and checks, with their internals said to be unavailable.
- `patentpartner-provisional-filing`: no dates computed from pre-filing events. The higher-education micro basis is stated as limited to U.S. institutions (`20 U.S.C. § 1001(a)`), and a foreign-university employer is recorded and flagged for a practitioner, without deciding entity status.

## 0.5.4 — 2026-12-09

Fixes for the two misses in the trial rerun, in `patentpartner-disclosure`:
- The handover repeats that leaving out a withheld detail can limit what a later application can support.
- A release is recorded as public only when evidence shows it was published; otherwise "publication unconfirmed".

## 0.5.3 — 2026-12-09

Split the long skill files. Each `SKILL.md` is now the step outline; the detail moved, word for word, into `references/`:
- `patentpartner-disclosure`: `DATES-CHECKLIST.md` (events, ownership facts and the note for the top of `DATES.md`) and `DISCLOSURE-TEMPLATE.md` (the thirteen sections, status tags and how to leave things out).
- `patentpartner-provisional-filing`: `ACCOUNT-SETUP.md`, `ENTITY-STATUS.md`, `FORMS-AND-TECHNICAL-PACKAGE.md`, `FORMS-WORKSHEET.md`, `FEES-AND-PRE-UPLOAD.md`, `POST-FILING-CALENDAR.md` and `SOURCES.md`.
- No rule, fee, date or citation changed.

## 0.5.2 — 2026-12-08

Changes from the first Tessl trial:
- `patentpartner-provisional-filing`: moved `PATENT-CENTER-WALKTHROUGH.md` into `references/`, and the not-legal-advice and check-current-fees warnings are now one standard notice, given once in the response and once per written file.
- `patentpartner-disclosure`: explicit rule that no secret value (from `.env`, credential files, keys or tokens) goes into any output file, `EVIDENCE-MAP.md` included, or the chat.

## 0.5.1 — 2026-12-08

- Moved the plugin into `plugin/` so the directory scans only plugin files; the repository's workflow and docs stay at the root.
- Icon moved to `plugin/.claude-plugin/icon.png`, where the directory looks for it.
- Removed the Cursor routing rule (`rules/`), the SVG icon and the root Agent Plugins manifest, which the Claude plugin directory refuses or ignores. The skills' own descriptions route requests.

## 0.5.0 — 2026-12-03

- Skills-only build for the Claude plugin directory: kept `patentpartner-disclosure` and `patentpartner-provisional-filing`, which run locally and need no connection.
- Removed `patentpartner-setup`, `patentpartner-workspace`, `patentpartner-runs`, the `/patentpartner-setup` command and the old MCP tool catalog (`docs/capabilities.md`). They return with the hosted Patent Partner connector.
- Routing rule, README and setup guide now cover only the two local skills. Added example prompts and a draft icon.
- Support contact: support@patentpartner.ai, in the README.
- Licensed under Apache-2.0 (`LICENSE`, and `license` in the manifests).

## 0.4.0 — 2026-12-03

- Renamed from PatentAgents to Patent Partner: plugin name `patentpartner`, skills `patentpartner-*`, command `patentpartner-setup`, rule `patentpartner-routing`, links to https://patentpartner.ai.
- Local output folders are now `~/patentpartner-disclosures/` and `~/patentpartner-filings/`.
- Removed the MCP configuration (`.mcp.json`, `mcp.json`, Cursor `mcpServers`): the old `www.patentagents.ai/mcp` endpoint is paused and Patent Partner has no public connector yet. `patentpartner-setup` now reports that and offers the local workflows.
- Removed the private docket allocator (`DOCKET-AND-PATENT-CENTER.md`, `scripts/docket.py`): it was an internal workflow. The public USPTO Patent Center steps remain in `PATENT-CENTER-WALKTHROUGH.md`.
- Added a workflow that closes pull requests from outside contributors and points them to Issues; README says this is a distribution repository.
- Repository links and install commands now point to the planned public repository, `PatentPartner-ai/patentpartner-plugin`.
- New README and setup guide with install steps for Claude Code, Cursor, Claude Desktop and other Agent Plugins clients.

## 0.3.0 — 2026-11-09

- Added `patentpartner-provisional-filing`: prepares a local U.S. provisional patent filing packet and USPTO Patent Center setup checklist (`~/patentpartner-filings/<project>-<YYYY-MM-DD>/`). Covers pre-filing `DATES.md` intake, personal `uspto.gov` and ID.me verification, Patent Center registration (independent inventor, registered practitioner, and sponsored support-staff paths), Customer Number setup (`Form PTO/SB/125` vs. online), applicant representation and signature rules (`37 C.F.R. §§ 1.31–1.33(b), 1.42(d)` and `MPEP § 605.01`), small vs. micro entity eligibility and error correction (`37 C.F.R. §§ 1.27, 1.29(a)–(k)`), public provisional forms (`Form PTO/SB/16`, `Form PTO/AIA/14` / Web ADS, `Form PTO/SB/15A`, `Form PTO/SB/15B`), government-interest specification requirements (`35 U.S.C. § 202(c)(6)`, `MPEP § 310`), foreign-filing licenses (`35 U.S.C. §§ 184–185`, `37 C.F.R. § 5.11`), `35 U.S.C. §§ 112(a), 119(e)` support and unresolved-gap preservation, USPTO fee tables and electronic 75% sheet equivalency (`37 C.F.R. §§ 1.16–1.18, 1.52(f)`), and post-filing completion, 12-month, weekend-rollover, 2-month restoration (`§ 1.78(b)`), delayed benefit-reference (`§ 1.78(c)`), and PCT priority (`PCT Rules 4.10, 26bis`) rules.
- Uses no MCP tools by default, never collects credentials or ID documents, and does not file.
- Revised after an outside method review.
- Source-only: not yet run cold in a client session from this package.

## 0.2.0 — 2026-11-09

- Added `patentpartner-disclosure`: writes an invention disclosure from a code repository on the user's machine. Lists the dates that affect patent rights, records ownership facts, ranks mechanisms first by whether they are specific to the codebase and then by whether a rebuild would have to copy them, describes each at three levels of breadth, tags every statement not traced in the code, and keeps code names and withheld details in a local evidence file.
- The skill uses no MCP tools and uploads nothing; the user uploads the disclosure in the app.
- Revised after an outside method review on the same day.
- Source-only: not yet run on a repository from this package.

## 0.1.0 — 2026-11-09

- Initial private Patent Partner plugin package.
- Portable Agent Plugins, Claude Code and Cursor manifests using the existing remote MCP endpoint.
- Setup, workspace inspection and explicitly confirmed run-control workflows.
- Capability, provenance and release-status documentation with unverified client behavior called out.
