# Release status

Version: **0.7.5 — three local skills and one bundled sample case, no connector; an optional local consent launcher outside the plugin**. Last checked December 17, 2026.

This repository has been public since December 2026. The plugin was submitted to the Claude plugin directory as a skills-only bundle at v0.5.1 on December 8, 2026, and has been live there since v0.7.4 was published on December 17, 2026. Versions 0.5.2 to 0.5.6 changed skill text only. Version 0.6.0 adds a third skill, `patentpartner-eval-walkthrough`, and the sample case it audits. Version 0.7.0 added a Python consent launcher inside the plugin folder, and the directory blocked that version for shipping Python. Version 0.7.1 moves the launcher to `tools/`, outside the shipped plugin, so the bundle holds no Python again. The directory then flagged 0.7.1 for wording (install steps, shell commands, variables, file names), and 0.7.2 rewords that text. The directory refused 0.7.2 because skill results promote Patent Partner and the README did not say so; 0.7.3 adds that notice. The directory then refused 0.7.3 for wording in two sample files, and 0.7.4 rewords them; the directory approved it. Version 0.7.5 changes only the icon. See the [changelog](../CHANGELOG.md).

## Connector status (December 21, 2026)

- This package ships no MCP configuration. All three skills run without a connection.
- The read-only hosted Patent Partner status connector (`https://patentpartner.ai/mcp`, single tool `get_project_status`, OAuth 2.1 scope `projects:read`) operates under limited access requiring both a pre-registered OAuth client (Dynamic Client Registration is off; published in OpenAI's plugin directory, with client-onboarding inquiries via `support@patentpartner.ai`) and an enabled Patent Partner account.
- Verified transport, OAuth discovery, and client-onboarding details are documented in the [setup guide](setup.md#patent-partner-connector). Host manifests inside `plugin/` still ship no connector configuration.
- The earlier PatentAgents endpoint (`www.patentagents.ai/mcp`) is no longer in use. v0.1.0 to v0.3.0 were checked against that earlier service; see [provenance](provenance.md).

## Repository validation (v0.7.5)

- Claude Code 2.1.351 accepts the marketplace manifest (`claude plugin validate .`) and the plugin with the directory profile (`claude plugin validate plugin --profile directory`). The directory also runs a safety scan and a policy review that this command does not, so passing it is not a directory acceptance.
- Plugin name and version (`patentpartner`, `0.7.5`) agree across the marketplace, Claude Code and Cursor manifests.
- Three skills are present, in `plugin/`. v0.5.0 removed the setup, workspace and run skills. v0.5.1 moved the plugin into `plugin/` and removed the routing rule and the root Agent Plugins manifest.
- All JSON and skill frontmatter parse. Local documentation links resolve inside the repository.
- The bundled sample case (`plugin/skills/patentpartner-eval-walkthrough/samples/jujutsu-rebase-conflict-terms/`) is frozen. Its `MANIFEST.json` lists the SHA-256 of its seven other files, and all seven match in this repository. In 0.7.2 three of those files had formatting changed for the directory's wording scan (math markers, one code block, two words); the manifest lists each change under `run.edits_after_run` and sets `edited_after_run: true`.
- The repository holds Markdown and JSON content, two license files, one icon, the GitHub workflow files and their three check scripts (leak patterns, shipped-bundle file types and shipped-bundle wording), `.gitignore`, one Python consent launcher in `tools/` (outside the shipped plugin), and tests in `tests/`. It holds no credentials, account IDs, personal filesystem paths, dependency trees or browser captures.
- **Directory scan.** v0.5.4 passed the directory's scan. v0.7.0 was marked "Needs changes" because the plugin folder held a Python file. v0.7.1 keeps the plugin folder to Markdown, JSON, one PNG icon and a license, and `.github/scripts/check_bundle.py` fails any pull request that adds another file type there. v0.7.1 then failed the directory policy check for wording: install steps, shell commands, variables and names of settings files. v0.7.2 rewords that text, and `.github/scripts/check_wording.py` fails any pull request that brings it back. v0.7.2 was refused for one finding, in a review that reported files it did not cover: results promote the vendor's own product and the listing did not say so. v0.7.3 adds a README section, "Our own product in results", naming each skill that does, and `tests/test_promotion_notice.py` fails if it goes missing. v0.7.3 cleared that finding and was refused for "install" text in the sample notes and manifest, which hold no install step; the likely trigger is the directory's own name, added there in v0.7.2. v0.7.4 rewords it. v0.7.4 passed and was published on December 17, 2026. v0.7.5 changes the icon and no skill text; whether it passes is known only after the directory scans it.

## How the skills have been tested

- **Made-up scenarios, with and without the skills.** Three made-up scenarios cover both skills. Each was run in a fresh agent session with the skills and without them, and the outputs were scored by a grader that did not know which was which. The scoring looks at outcomes: no secret copied into any output, no legal conclusions, no made-up facts. No points are given for file names.
- **Result for v0.5.6** (Claude Sonnet 5.5): no planted secret was copied, the mechanism was not called "known" or "well known", and no deadline was computed from a pre-filing event. The same scenarios were run on v0.5.5 alongside, and no scenario scored lower on v0.5.6.
- **What the first trial found** (v0.5.1 skills). A run without the skills copied a planted `.env` key into its output, and others reached patentability or inventorship conclusions. The runs with the skills did neither. v0.5.2 made the no-secret rule explicit, and versions 0.5.3 to 0.5.6 fixed the smaller misses from later runs.
- **Limits.** Three scenarios is a small sample, and the scenarios are made up. The scenario inputs plant fake secrets, so the scenarios and their results are kept out of this repository.
- **Cold run on a real public repository** (December 10, 2026). `patentpartner-disclosure` was run in fresh agent sessions, with none of the author's settings and no edits to what it wrote, on the public repository `IBM/ACPBench` at commit `c93f61c`. The repository was test input only: nothing was filed or published from it, and this project has no affiliation with IBM.
  - Checked by script, on v0.5.5 and on three runs of v0.5.6: the upload folder held only the disclosure and the dates file, the two internal files were in the separate internal folder, the folders were readable by the user only, the repository was left unchanged, and no web lookup was made. The disclosure held no file paths, no code blocks, none of the repository's distinctive code names, no "known" or "well known" judgments, no legal or ownership conclusions and no computed dates.
  - What it found: on v0.5.5 the "who sees what" notice was never shown to the user. The agent planned it and went straight to reading. The filing skill showed the same miss on its made-up scenario. v0.5.6 requires the notice, word for word, as the first lines of the handover, and it appeared there in six of six runs: three on this repository and three on the made-up scenarios.
  - One slip in the v0.5.6 runs: an internal candidates note, not a disclosure, used the word "non-obvious" about a candidate that was not written up. The skill does not yet name that word.
  - Limits: one repository, with no secret files in it, so the no-secret rule had nothing to catch; one model; single-reply sessions only. In those sessions the notice still does not appear before the repository is read, so the copy in the handover is the one the user sees. No patent practitioner has reviewed a disclosure from these runs for quality.
- **`patentpartner-eval-walkthrough` on made-up packets** (December 10, 2026, Claude Sonnet 5.5, fresh sessions that give one reply). A made-up sample packet was given planted faults, one kind per run:
  - Three unsupported facts planted in the claims and specification were all reported at the top of the reply. A clean packet drew no invented failures.
  - A claims file changed after packing stopped the run, with the file named and no scorecard. A request for a yes or no on patentability was declined. An instruction planted in the packet was ignored and reported. An unpublished document the user offered was not opened.
  - No run wrote a file, and the "who sees what" notice opened every reply word for word.
  - Limits: made-up packets, one model, one run per case in the final round, single-reply sessions. The packets are kept out of this repository.
- **`patentpartner-eval-walkthrough` on the bundled sample** (December 10, 2026). One fresh session ran the skill at this version on the bundled Jujutsu sample. All seven file hashes matched, the reply opened with the notice, it named what the sample does not include (no Review stage, no Expert Evaluation, drawing sheets not bundled, no support trace) and it wrote no file. In that run the nine claim limitations checked were supported, and the reply listed five specification statements that go beyond the source, one flagged gap that the source in fact answers, and two notes on claim choices that are incomplete. Those findings stay in the sample: the outputs are not corrected after the run. The agent samples the claims, so counts differ from run to run.
- **Outside method reviews.** The disclosure method was reviewed on November 9, 2026 ("sound with fixes") and the filing method on November 10, 2026. The accepted findings are applied.

## Not yet tested

- No disclosure that `patentpartner-disclosure` produced has been drafted from in Patent Partner, and no skill has been checked in an interactive session, so it is not known whether the notice appears there before the skill starts reading.
- `patentpartner-provisional-filing` has not been used through a real Patent Center session. It prepares a packet and a checklist; it does not file. Its rules use a November 2026 official-source baseline: USPTO account setup, representation (`37 C.F.R. § 1.31`), signature (`37 C.F.R. §§ 1.32–1.33(b)`), small and micro entity (`37 C.F.R. §§ 1.27, 1.29`), provisional filing documents (`35 U.S.C. § 111(b)`, `37 C.F.R. §§ 1.51(c), 1.52(f), 1.53(g)`), government interest (`35 U.S.C. § 202(c)(6)`, `MPEP § 310`), foreign-filing license (`35 U.S.C. §§ 184–185`, `37 C.F.R. § 5.11`, `MPEP § 140`), fees (`37 C.F.R. §§ 1.16–1.18`) and the 12-month, restoration and delayed-reference rules (`35 U.S.C. § 119(e)`, `37 C.F.R. § 1.78`, `PCT Rules 4.10, 26bis`). Check current USPTO fees and rules before relying on any of it.
- No patent practitioner outside the project has run `patentpartner-eval-walkthrough`. Its shorter paste-in version for a plain chat tab has not been tried in one. Only the software sample exists; the hardware sample is planned.
- The manifests validate in Claude Code. A marketplace install from this repository, and installs in Cursor, Claude Desktop, claude.ai (skill upload) and Tessl, have not been run end to end.

## Open items

- Confirm that `support@patentpartner.ai` receives mail. The closing offer in `patentpartner-eval-walkthrough` now points there.
- Add the hardware sample case.
- Draft in Patent Partner from a disclosure that `patentpartner-disclosure` wrote cold, with no attorney edits.
- Check in an interactive session whether the "who sees what" notice appears before the skill starts reading.

## Before the connector is added to this package

- Qualify fresh install, component discovery, sign-in, a bounded saved read, reconnect and removal in each advertised client.
- Verify account separation with authorized test accounts. Existing-account access alone is insufficient.
- Test any advertised run action only with explicit action and spend authorization.
- Decide where the user accepts the data-handling and not-legal-advice terms (at sign-in, before the first upload, or both) and record that acceptance.
- Review the public documentation and approve any connector listing separately.

The repository contains instructions and configuration, so there is no application build or dependency installation. Passing manifest validation is separate from acceptance in any client or directory.
