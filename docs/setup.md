# Setup

This plugin is instructions only: three Markdown skills, one bundled sample case and host manifests, in the `plugin/` folder. There is no SDK, service or build. The skills run entirely inside your coding agent; nothing is sent to Patent Partner.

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
