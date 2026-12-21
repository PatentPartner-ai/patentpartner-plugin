# Patent Partner plugin

Turn a code repository into an invention disclosure and prepare a U.S. provisional patent filing packet from inside your coding agent, ready for drafting in [Patent Partner](https://patentpartner.ai).

Patent Partner is patent drafting software built by a patent attorney. It works in five stages in one workspace: Disclosure, Claims, Figures, Specification, and Review & export. You get native Word, editable PowerPoint figures, PDF and Markdown. This plugin covers the step before that: getting an invention out of a codebase and onto the page.

**Works with:** [Claude Code](https://code.claude.com) · [Cursor](https://cursor.com) · Claude Desktop and claude.ai (skill upload) · any [Agent Plugins](https://agent-plugins.org) client

## Quick start

### 1. Install

**Claude Code:**

```sh
claude plugin marketplace add PatentPartner-ai/patentpartner-plugin
claude plugin install patentpartner@patentpartner
```

**Cursor:** copy the `plugin/` folder into Cursor's local plugins folder and reload Cursor.

**Claude Desktop / claude.ai:** zip a skill folder (for example `plugin/skills/patentpartner-disclosure/`) and upload it under Settings > Capabilities > Skills.

**Other tools:** point your tool's plugin loader at this repository, or copy a skill folder.

**Tessl:**

```sh
npx tessl i github:PatentPartner-ai/patentpartner-plugin --skill patentpartner-disclosure
```

In a folder where Tessl has not run before, this first runs Tessl's own setup, which adds `tessl.json`, `CLAUDE.md`, `AGENTS.md`, a `.tessl/` folder and MCP settings files for several coding tools (for example `.mcp.json`, `.cursor/`, `.vscode/`). Those files come from Tessl, not from this plugin; review them before you commit.

See [setup](docs/setup.md) for details and a try-before-install option.

### 2. Ask

From inside the repository you want to protect:

> "What could we patent in this repo? Prep an invention disclosure."

Then, when the disclosure is ready:

> "Help me set up a USPTO account and prepare the forms for a provisional filing."

Or, once you have a disclosure:

> "Rewrite the main mechanism at a broader level, without naming our libraries."

### 3. Draft in Patent Partner

Upload the disclosure to a project at [patentpartner.ai](https://patentpartner.ai) and run the Claims, Figures and Specification stages there. Patent Partner is in an invite-only beta: [request an invite](https://patentpartner.ai/waitlist).

## Skills

| Skill | What it does |
| --- | --- |
| `patentpartner-disclosure` | Reads your repository and writes an invention disclosure: the mechanisms specific to your code, each at three levels of breadth, plus the dates and ownership facts a practitioner will ask about |
| `patentpartner-provisional-filing` | Walks through USPTO.gov, ID.me and Patent Center setup, applicant and entity status, the public provisional forms, and a pre-upload checklist |
| `patentpartner-eval-walkthrough` | A five-minute audit of a frozen Patent Partner sample case (unedited apart from formatting listed in its manifest) by your own agent: claim limitations and the specification checked against the public source, the flagged gaps checked, and a scorecard. One sample is bundled, built from the open-source Jujutsu repository; [what it is and is not](plugin/skills/patentpartner-eval-walkthrough/samples/README.md) |

The first two skills write to folders on your machine (`~/patentpartner-disclosures/` and `~/patentpartner-filings/`), outside every repository. The third reads its bundled sample and writes nothing. Patent Partner receives a disclosure only when you upload it yourself. The USPTO receives a filing only when you sign in to Patent Center and submit it yourself.

## Our own product in results

Patent Gravity LLC makes this plugin and also offers Patent Partner, a patent drafting service. Some results promote it: `patentpartner-disclosure` and `patentpartner-provisional-filing` end by pointing you there to draft, and `patentpartner-eval-walkthrough` ends with an offer to run one of your published applications through it. Every skill works without Patent Partner.

## Patent Partner connector

A read-only hosted Patent Partner status connector (`https://patentpartner.ai/mcp`, OAuth scope `projects:read`) is available with limited access for enabled Patent Partner accounts through pre-registered OAuth clients; see [setup](docs/setup.md#patent-partner-connector) for transport, sign-in, and client-onboarding details. This package ships no MCP configuration, and every skill works without a Patent Partner connection.

## What this plugin is not

It does not judge patentability, search prior art, file applications or give legal advice. Patent Partner is drafting software, not a law firm. You review and sign off on everything.

## Privacy

The local skills run under your own coding agent's account and settings. Patent Partner does not train AI models on your files, notes or drafts. See the [Privacy Policy](https://patentpartner.ai/privacy).

## Plugin structure

The plugin itself is Markdown and JSON. One optional Python 3 consent launcher for confidential local Claude Code sessions sits outside the plugin, in `tools/`, and runs from a clone of this repository. The launcher starts Claude Code with safe mode and an empty MCP configuration after you type `Y`; it is not a sandbox and sends nothing itself (see [setup](docs/setup.md#confidential-intake)). No third-party Python packages and no build; the optional launcher requires Python 3 and Claude Code on a POSIX host.

```text
patentpartner-plugin/
├── .claude-plugin/marketplace.json   # Claude marketplace definition
├── plugin/                           # The plugin itself
│   ├── .claude-plugin/plugin.json    # Claude Code manifest
│   ├── .cursor-plugin/plugin.json    # Cursor manifest
│   ├── skills/                       # 3 skills (table above)
│   ├── .claude-plugin/icon.png       # Listing icon
│   └── LICENSE
├── tools/launch_private_claude.py    # Optional consent launcher, not shipped in the plugin
├── docs/                             # Setup, provenance, release status
├── .github/workflows/                # Leak check, bundle check, closes outside pull requests
├── tests/                            # Launcher stand-in tests and bundle-check tests
├── CHANGELOG.md
├── LICENSE
└── README.md
```

## Development

Run `claude plugin validate plugin --profile directory` and `python3 .github/scripts/check_bundle.py` and keep the plugin name, version and links consistent across the manifests. See [release status](docs/release-status.md) for what has been checked and what is still open. See [provenance](docs/provenance.md) for where this package came from.

## Feedback

This is a distribution repository: it publishes the plugin, and changes come from the Patent Partner team. For help, email support@patentpartner.ai. Report bugs, questions and ideas in [Issues](https://github.com/PatentPartner-ai/patentpartner-plugin/issues). Pull requests from outside contributors are closed automatically with a pointer to Issues.

## Links

- Website: https://patentpartner.ai
- Request an invite: https://patentpartner.ai/waitlist
- Privacy: https://patentpartner.ai/privacy
- Terms: https://patentpartner.ai/terms
- Support: support@patentpartner.ai

## License

Apache License 2.0. See [LICENSE](LICENSE). The Patent Partner name and icon are trademarks of Patent Gravity LLC and are not licensed under it.
