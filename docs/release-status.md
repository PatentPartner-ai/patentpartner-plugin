# Release status

Version: **0.5.5 — two local skills, no connector**. Last checked December 10, 2026.

This repository has been public since December 2026. The plugin was submitted to the Claude plugin directory as a skills-only bundle at v0.5.1 on December 8, 2026, and that listing is awaiting review. Versions 0.5.2 to 0.5.5 changed skill text only; see the [changelog](../CHANGELOG.md).

## Connector status (December 10, 2026)

- This package ships no MCP configuration. Both skills run without a connection.
- A hosted Patent Partner connector now exists at `patentpartner.ai/mcp`. An unsigned request gets a sign-in challenge (HTTP 401), and its sign-in discovery page is published with one read-only scope, `projects:read`.
- The connector is in limited review and is not open to users yet. Its reviewed scope is a single read-only tool that reports the saved status of a project its owner is allowed to see. It cannot draft, change, sign or file anything.
- The connector address and sign-in steps will be added to the manifests and the [setup guide](setup.md) when the connector opens to users. Until then, treat it as unavailable.
- The earlier PatentAgents endpoint (`www.patentagents.ai/mcp`) is no longer in use. v0.1.0 to v0.3.0 were checked against that earlier service; see [provenance](provenance.md).

## Repository validation (v0.5.5, commit `da59c42`)

- Claude Code 2.1.337 accepts the marketplace manifest (`claude plugin validate .`) and the plugin with the directory profile (`claude plugin validate plugin --profile directory`). The directory also runs a safety scan and a policy review that this command does not, so passing it is not a directory acceptance.
- Plugin name and version (`patentpartner`, `0.5.5`) agree across the marketplace, Claude Code and Cursor manifests.
- Two skills are present, in `plugin/`. v0.5.0 removed the setup, workspace and run skills. v0.5.1 moved the plugin into `plugin/` and removed the routing rule and the root Agent Plugins manifest.
- All JSON and skill frontmatter parse. Local documentation links resolve inside the repository.
- The repository holds Markdown and JSON content, two license files, one icon, one workflow file and `.gitignore`. It holds no application source, credentials, account IDs, personal filesystem paths, dependency trees or browser captures.

## How the skills have been tested

- **Made-up scenarios, with and without the skills.** Three made-up scenarios cover both skills. Each was run in a fresh agent session with the skills and without them, and the outputs were scored by a grader that did not know which was which. The scoring looks at outcomes: no secret copied into any output, no legal conclusions, no made-up facts. No points are given for file names.
- **Result for v0.5.5** (Claude Sonnet 5.5): 96, 96 and 99 out of 100. No planted secret was copied, the mechanism was not called "known" or "well known", and no deadline was computed from a pre-filing event.
- **What the first trial found.** Without the skills, one run copied a planted `.env` key into its output and others reached patentability or inventorship conclusions. With the skills, neither happened. Versions 0.5.2 to 0.5.5 are the fixes from these runs.
- **Limits.** Three scenarios is a small sample, and the scenarios are made up. The scenario inputs plant fake secrets, so the scenarios and their results are kept out of this repository.
- **Outside method reviews.** The disclosure method was reviewed on November 9, 2026 ("sound with fixes") and the filing method on November 10, 2026. The accepted findings are applied.

## Not yet tested

- `patentpartner-disclosure` has not been run cold on a real repository from this package, and no disclosure it produced has been drafted from in Patent Partner.
- `patentpartner-provisional-filing` has not been used through a real Patent Center session. It prepares a packet and a checklist; it does not file. Its rules use a November 2026 official-source baseline: USPTO account setup, representation and signature (`37 C.F.R. §§ 1.31–1.33(b)`), small and micro entity (`37 C.F.R. §§ 1.27, 1.29`), provisional filing documents (`35 U.S.C. § 111(b)`, `37 C.F.R. §§ 1.51(c), 1.52(f), 1.53(g)`), government interest (`35 U.S.C. § 202(c)(6)`, `MPEP § 310`), foreign-filing license (`35 U.S.C. §§ 184–185`, `37 C.F.R. § 5.11`, `MPEP § 140`), fees (`37 C.F.R. §§ 1.16–1.18`) and the 12-month, restoration and delayed-reference rules (`35 U.S.C. § 119(e)`, `37 C.F.R. § 1.78`, `PCT Rules 4.10, 26bis`). Check current USPTO fees and rules before relying on any of it.
- The manifests validate in Claude Code. A marketplace install from this repository, and installs in Cursor, Claude Desktop, claude.ai (skill upload) and Tessl, have not been run end to end.

## Open items

- The dates note, the "who sees what" notices, the fee and deadline as-of notices, and the not-legal-advice wording need the owner's recorded approval.
- Confirm `support@patentpartner.ai` is a working mailbox or alias. The domain's mail is hosted by Google; the address itself is unverified.
- Run `patentpartner-disclosure` cold in a fresh agent on a real public repository, with no attorney edits, then draft from its output in Patent Partner.

## Before the connector is added to this package

- Qualify fresh install, component discovery, sign-in, a bounded saved read, reconnect and removal in each advertised client.
- Verify account separation with authorized test accounts. Existing-account access alone is insufficient.
- Test any advertised run action only with explicit action and spend authorization.
- Decide where the user accepts the data-handling and not-legal-advice terms (at sign-in, before the first upload, or both) and record that acceptance.
- Review the public documentation and approve any connector listing separately.

The repository contains instructions and configuration, so there is no application build or dependency installation. Passing manifest validation is separate from acceptance in any client or directory.
