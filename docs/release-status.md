# Release status

Version: **0.5.0 — skills-only build for the first Claude plugin directory listing**. Evan chose on December 3, 2026 to list the two local skills before the hosted connector exists. Making the repository public and submitting remain Evan's steps.

## Connector status (December 3, 2026)

- `www.patentagents.ai/mcp` returns 503 (Vercel deployment paused).
- `patentpartner.ai/mcp` redirects to the app's sign-in page; there is no public MCP route.
- v0.4.0 and v0.5.0 therefore ship no MCP configuration. Add the connector address to the manifests and setup docs once the hosted Patent Partner connector with sign-in is live.

## Checked (v0.1.0, earlier PatentAgents service)

- Existing authenticated MCP catalog: 16 tools observed.
- Existing connection: `get_access_context` succeeded.
- Public endpoint, advertised scopes and OAuth discovery metadata: read successfully.

## Repository validation

- Portable `plugin.json` passes the published Agent Plugins 1.0 JSON Schema (no `mcp.json` since v0.4.0).
- Claude Code 2.1.310 accepts the plugin and marketplace manifests. Directory checks pass with the Apache-2.0 license; passing manifest validation is not a public-directory acceptance.
- All JSON and skill/rule/command YAML frontmatter parse; local documentation links resolve inside the package.
- Plugin name and version agree across the host manifests. Two skills are present, in `plugin/` (v0.5.0 removed the setup, workspace and run skills; v0.5.1 removed the routing rule and moved the plugin into `plugin/`).
- The package inventory contains only Markdown/MDC and JSON content plus `.gitignore`; no application source, credentials, account IDs, personal filesystem paths, dependency trees or browser captures are included.

## Local preparation skills (added in 0.2.0 and 0.3.0)

- `patentpartner-disclosure` (added in 0.2.0) is source-only: it has not been run end to end on a repository from this package, and no disclosure it produced has been drafted from in the app. An outside review of the method (November 9, 2026) returned "sound with fixes", and its accepted findings are applied.
- `patentpartner-provisional-filing` (added in 0.3.0) is source-only: it has not been run end to end in a fresh client session from this package. Its USPTO account setup, `37 C.F.R. § 1.31` representation, `37 C.F.R. §§ 1.32–1.33(b)` signature, small/micro entity (`37 C.F.R. §§ 1.27, 1.29`), provisional filing document (`35 U.S.C. § 111(b)`, `37 C.F.R. §§ 1.51(c), 1.52(f), 1.53(g)`), government-interest (`35 U.S.C. § 202(c)(6)`, `MPEP § 310`), foreign-filing license (`35 U.S.C. §§ 184–185`, `37 C.F.R. § 5.11`, `MPEP § 140`), fee schedule (`37 C.F.R. §§ 1.16–1.18`), and 12-month / restoration / delayed-reference (`35 U.S.C. § 119(e)`, `37 C.F.R. § 1.78`, `PCT Rules 4.10, 26bis`) rules use a November 2026 official-source baseline. An outside method review (November 10, 2026) was completed and its accepted findings are applied.
- The dates note, the "who sees what" notices, the fee/deadline as-of notices, and the not-legal-advice wording need the owner's approval before public release.

## Remaining before the directory submission

- Approve the icon (draft in `assets/`).
- Confirm `support@patentpartner.ai` is a working Google Workspace mailbox or alias (the domain's MX points to Google; the address itself is unverified).
- Create `PatentPartner-ai/patentpartner-plugin` from this tree as one fresh commit, make it public, then submit at claude.ai/directory/manage as a plugin bundle.

## Remaining before the connector release

- Qualify fresh install, component discovery, OAuth sign-in, a bounded saved read, reconnect and removal in each advertised client.
- Verify account restrictions with authorized test fixtures. Existing-account access alone is insufficient.
- Test any advertised run-action workflow only with explicit action/spend authorization; no drafting run was executed for repository setup.
- Run `patentpartner-disclosure` cold in a fresh agent on a repository, with no attorney edits, then draft from its output in the app.
- Decide where the user accepts the data-handling and not-legal-advice terms (at sign-in, before the first upload, or both) and record that acceptance.
- Select final branding/listing assets.
- Review public documentation and approve repository visibility and any marketplace submission separately.

The repository contains instructions and configuration, so there is no application build or dependency installation. Client/runtime acceptance remains separate from manifest validation.
