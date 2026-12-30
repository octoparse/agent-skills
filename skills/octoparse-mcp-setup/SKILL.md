---
name: octoparse-mcp-setup
description: Connect and authorize the hosted Octoparse MCP server. Use when Octoparse tools are missing or unavailable, when a call fails with 401, 403, or an expired session, when the user asks to set up or reconnect Octoparse MCP, or when another Octoparse skill cannot reach the service.
---

# Octoparse MCP setup

Connects your MCP client to the hosted Octoparse MCP server at `https://mcp.octoparse.com` (Streamable HTTP, 17 tools, 300 requests per minute). Once `list_tasks` succeeds, hand back to `octoparse-ultimate-scraper` or `octoparse-task-manager`.

Note: `https://mcp.octoparse.com` is the main Octoparse MCP Server. Do not confuse it with `https://mcp-v2.octoparse.com`, which is the separate Data Hub MCP endpoint for pay-per-use Data Hub Apps.

## Start here: check before reconfiguring

If this repository is installed as a plugin, the server is already declared in `mcp.json` (Agent Plugins) and `.mcp.json` (Claude Code). Most failures are authorization or expired `Mcp-Session-Id` sessions, not missing config.

Check in order:

1. **Are the 17 Octoparse tools present?** If not, go to [Register the server](#register-the-server).
2. **Do they respond?** Call `list_tasks(page=1, size=1)`. Success means everything works; say so and stop.
3. **Did it fail with 401, 403, or an authorization prompt?** Go to [Authorize](#authorize).
4. **Did it work earlier and then drop?** The `Mcp-Session-Id` session likely expired after idle time or a network switch. Refresh or reconnect the server (`/mcp` in Claude Code or Antigravity CLI, or toggle off and on in Cursor or VS Code) before editing config files.

Do not re-register a server that is already present. Duplicate entries cause conflicts.

## Identify the client

Only needed when picking a config file path:

1. Check environment variables (`CLAUDE_CODE_VERSION`, `CURSOR_VERSION`, `GEMINI_CLI_VERSION`, `QWEN_CODE_VERSION`, `TRAE_VERSION`, `OPENCLAW_VERSION`, `VSCODE_PID`, `VSCODE_CWD`).
2. Check existing config files (`~/.claude.json`, `~/.codex/config.toml`, `~/.cursor/mcp.json`, `~/.gemini/config/mcp_config.json`, `~/.gemini/settings.json`, `~/.qwen/settings.json`, `.vscode/mcp.json`, `.trae/mcp.json`, `~/.openclaw/openclaw.json`).
3. If several match or none do, ask which client the user is configuring.

## Register the server

Only needed when the plugin is not installed or the client does not read plugin MCP manifests.

**Claude Code CLI:**

    claude mcp add --transport http octoparse https://mcp.octoparse.com

**Codex CLI (and Codex IDE extension, sharing `~/.codex/config.toml`):**

    codex mcp add octoparse --url https://mcp.octoparse.com

**Manual JSON config** (see `references/clients.md` for all client paths, Antigravity, OpenClaw, and web Connectors):

| Client | Config file | Wrapper key |
|---|---|---|
| Claude Code, Cursor, Gemini CLI, Qwen Code | `~/.claude.json`, `~/.cursor/mcp.json`, `~/.gemini/settings.json`, `~/.qwen/settings.json` | `mcpServers` |
| Antigravity IDE and CLI | `~/.gemini/config/mcp_config.json` | `mcpServers` |
| VS Code, TRAE | `.vscode/mcp.json`, `.trae/mcp.json` | `servers` |
| OpenClaw | `~/.openclaw/openclaw.json` | `mcp.servers` (`transport: "streamable-http"`) |

```json
{
  "octoparse": {
    "type": "http",
    "url": "https://mcp.octoparse.com"
  }
}
```

Restart or reload the client after editing config files. Newly registered servers do not appear in a running session without a reload.

## Authorize

Octoparse MCP Server supports two official authentication methods: **OAuth 2.1** (recommended for interactive use) and **API key** (`Authorization: Bearer YOUR_API_KEY`, for headless, CI, or config-file use).

### OAuth 2.1 (recommended)

1. Trigger login in your client (`/mcp` in Claude Code or Antigravity CLI, `codex mcp login octoparse` in Codex, `openclaw mcp login octoparse` in OpenClaw, or **Connect** in Cursor, VS Code, ChatGPT, Claude, Gemini, or Grok).
2. Sign in to Octoparse in the browser and click **Allow access**.
3. Verify with `list_tasks(page=1, size=1)`.

If OAuth fails:
- First failure: ask the user to check for an unfinished browser tab, then retry.
- Second failure: check reachability with `curl -I https://mcp.octoparse.com` and check workspace admin connector settings (on team or enterprise workspaces in ChatGPT, Claude, Gemini, or Grok, an admin may need to enable custom MCP servers).
- Third failure: offer the API key path (note that ChatGPT, Claude web/desktop, and Gemini web Connectors support OAuth 2.1 only).

### API key (`Authorization: Bearer`)

Uses the same `op_sk_...` API key as Octoparse API v2, sent in the **`Authorization: Bearer YOUR_API_KEY`** header (not `x-api-key`).

**The user handles the key directly. Never ask for it in chat, never accept it if pasted, and never write a key to any file, shell argument, or environment variable on the user's behalf.** Print these steps and wait:

> 1. Create or copy an API key at https://www.octoparse.com/console/open-platform/api-keys
> 2. Open your private client MCP configuration and add the header `"Authorization": "Bearer YOUR_API_KEY"` (include the `Bearer ` prefix and one space) to the `octoparse` server entry, or bind an environment variable such as `OCTOPARSE_API_KEY` if your client supports it.
> 3. Restart or reload the client.

Never add credentials to this plugin's `mcp.json` or `.mcp.json`.

Verify with `list_tasks(page=1, size=1)` once the user confirms. If 401 or 403 persists:
- First: ask the user to verify the `Bearer ` prefix (single space, no extra quotes or whitespace) and that the header name is `Authorization`, not `x-api-key`.
- Second: ask the user to confirm the key is active and not revoked at `https://www.octoparse.com/console/open-platform/api-keys`.
- Third: ask the user to regenerate the key and reload the client.

## Troubleshooting

| Symptom | Cause | Fix |
|---|---|---|
| No Octoparse tools appear | Server not registered or client not restarted | Register and restart or reload |
| Tools present, calls return 401 or 403 | Not authorized, wrong header (`x-api-key` instead of `Authorization: Bearer`), or revoked key | Run OAuth login or fix the `Authorization: Bearer` header |
| Worked earlier, then fails | Expired `Mcp-Session-Id` or expired OAuth token | Refresh or reconnect the MCP server |
| HTTP 429 Too Many Requests | Hit the 300 requests/minute limit | Wait `X-RateLimit-Reset` seconds; use `waitSeconds` (20 to 45) on `get_agent_progress` |
| Transport error | Wrong transport type or wrong URL | Use `https://mcp.octoparse.com` over Streamable HTTP (`type: "http"` or `streamable-http`) |
| Some tools missing | Client tool ceiling (Cursor ~40 active tools; Octoparse adds 17) or tool filter | Disable another server or check allow/deny lists |
| Two `octoparse` entries | Re-registered instead of authorizing | Remove the duplicate entry |

Read `references/clients.md` for per-client paths and quirks (Codex, Antigravity, Cursor, VS Code, OpenClaw, ChatGPT, Claude, Gemini, Grok, Gemini CLI, Qwen Code, TRAE).

Docs and status: `https://docs.octoparse.com/en/mcp`, `https://status.octoparse.com`, or `support@octoparse.com`.

If the environment cannot connect to remote MCP servers (for example SSH-only hosts or CI pipelines without MCP), point the user to the companion CLI repository `https://github.com/octoparse/octoparse-one-shot` for direct Octoparse API v2 one-shot collection.

## When it works

Confirm the client and auth method, then hand back:

> Octoparse MCP is connected and authorized. Use `octoparse-ultimate-scraper` to collect data via templates, existing tasks, or Cloud Agent, and `octoparse-task-manager` to schedule, monitor, diagnose, or export tasks.
