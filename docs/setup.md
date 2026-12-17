# Setup

The `plugin/` folder contains three Markdown skills, one bundled sample and host manifests. The optional local Claude Code consent launcher sits outside it, in `tools/`, so it is not part of the installed plugin; run it from a clone of this repository. The launcher requires Python 3 on a POSIX host. There is no SDK, service or build. The skills make no requests to Patent Partner.

## Confidential intake

For confidential disclosure or filing in local Claude Code, run the launcher from a trusted terminal with no matter session already open. It shows the proposed scope locally and starts Claude in the selected workspace only after you type `Y`. The launcher does not open the target directory or look up Claude before that approval. Decline, EOF and noninteractive input stop the launcher.

```sh
python3 tools/launch_private_claude.py disclosure /absolute/physical/project-path
```

Use `filing` instead of `disclosure` for the filing workflow. Use your approved existing Claude account and a trusted Claude CLI installation: the launcher runs the first `claude` found on your `PATH`. It does not change any user or account settings.

What the launcher does and does not do:

- It starts Claude in the selected working directory with `--safe-mode`, an explicitly empty MCP server configuration (`--strict-mcp-config`), and access added to the bundled workflow instructions (`--add-dir`).
- It is not a filesystem sandbox and does not prevent network transmission. Claude's built-in tools can still reach other files and the network, with Claude Code's usual permission prompts. Admin-managed settings and managed-plugin hooks may still apply.
- Your `Y` covers processing of the stated material by your approved Claude service. The session is told to ask before reading other material outside the working folder, before writing outside it (including the default output folder, `~/patentpartner-disclosures/` or `~/patentpartner-filings/`), and not to send matter material to any other service. These are instructions to Claude, not limits the launcher enforces.
- Whether account-level connectors are excluded by the empty MCP configuration is not verified. Disconnect any you do not want available before a confidential session.

The gate applies to this launcher. For other hosts or direct Claude launches, keep sensitive folders, attachments and connectors unavailable until the user confirms. A skill prompt cannot prevent host-level preloading or undo earlier processing. If the host cannot pause, stop before attaching or opening sensitive material.

## Claude Code

Add this repository as a plugin marketplace, then install the plugin:

```sh
claude plugin marketplace add PatentPartner-ai/patentpartner-plugin
claude plugin install patentpartner@patentpartner
```

Or from inside a session:

```text
/plugin marketplace add PatentPartner-ai/patentpartner-plugin
/plugin install patentpartner@patentpartner
```

Skills are namespaced by the plugin, for example `patentpartner:patentpartner-disclosure`.

To try it without installing:

```sh
git clone https://github.com/PatentPartner-ai/patentpartner-plugin.git
cd patentpartner-plugin
claude plugin validate plugin
claude --plugin-dir plugin
```

The `--plugin-dir` session ends when that process exits. Persistent installs are managed with `/plugin`.

## Claude Desktop and claude.ai

Claude's apps accept skills as uploads. Zip one skill folder (for example `plugin/skills/patentpartner-disclosure/`) and add it under Settings > Capabilities > Skills. Team and Enterprise admins can instead add this repository to the organization's private plugin marketplace as a GitHub source.

## Cursor

The plugin folder includes a native Cursor manifest (`plugin/.cursor-plugin/plugin.json`). For local use, copy `plugin/` into Cursor's local plugins folder, reload Cursor, then check Customize for the skills. Local plugin imports must be allowed by your organization.

## Other agents

Any agent that reads `SKILL.md` files can use a skill folder directly.

## Patent Partner connector

The hosted connector (remote MCP with Patent Partner sign-in) is not public yet, so this package ships no MCP configuration. When it launches, the connector address and sign-in steps will be added here and to the host manifests.

References: [Claude Code plugins](https://code.claude.com/docs/en/plugins-reference), [Cursor plugins](https://cursor.com/docs/plugins).
