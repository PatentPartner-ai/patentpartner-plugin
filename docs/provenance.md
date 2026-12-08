# Provenance

This package was first authored as the PatentAgents plugin (v0.1.0 to v0.3.0) and renamed to Patent Partner in v0.4.0. It contains original workflow instructions and no imported application source, customer material, credentials or conversation transcripts.

The structural reference is [CellCog/cellcog-plugin](https://github.com/CellCog/cellcog-plugin/tree/ed9c090adf3616477671b5c2996d6293874b76c8), reference commit `ed9c090adf3616477671b5c2996d6293874b76c8`, inspected November 9, 2026. Reused design ideas: a recognizable product name, small skills, setup guidance, host manifests and a remote MCP connection. CellCog's feature claims, SDK, branding, artwork and skill text were not copied. Its MIT license is not a license choice for this repository.

Format references:

- [Agent Plugins manifest schema](https://agent-plugins.org/schemas/1.0.0/plugin.schema.json) and [MCP schema](https://agent-plugins.org/schemas/1.0.0/mcp.schema.json)
- [Claude Code plugin manifest](https://code.claude.com/docs/en/plugins-reference)
- [Cursor plugin reference](https://cursor.com/docs/reference/plugins)

The portable package uses the current root `plugin.json` format. Claude and Cursor compatibility files declare the same product. This differs from the older `.plugin/plugin.json` layout in the structural reference.

In v0.1.0 to v0.3.0 the endpoint, advertised scopes and a 16-tool catalog were checked against the earlier PatentAgents service. On December 3, 2026 that service returned 503 (deployment paused) and `patentpartner.ai/mcp` redirected to the app's sign-in page, so v0.4.0 ships no MCP configuration. v0.5.0 keeps only the two local skills for the first public directory listing. No credentials or account IDs are included here.

See [release status](release-status.md) for the limits of verification. Repository creation and static validation do not establish installation, fresh OAuth, drafting execution or public-release readiness.
