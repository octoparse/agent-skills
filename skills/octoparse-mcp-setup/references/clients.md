# Client-specific configuration

Read this when a symptom depends on the MCP client. Every client connects to the same Streamable HTTP endpoint (`https://mcp.octoparse.com`). Only the config file path, wrapper key, and auth options differ.

## Config file paths

| Client | File | Wrapper key | Auth notes |
|---|---|---|---|
| Claude Code (CLI, desktop, IDE) | `~/.claude.json` (`claude mcp add`), or `.claude/settings.json` | `mcpServers` | OAuth 2.1 (`/mcp`) or `--header "Authorization: Bearer YOUR_API_KEY"` |
| Codex (CLI and IDE) | `~/.codex/config.toml` | `[mcp_servers.octoparse]` | OAuth (`codex mcp login octoparse`) or `bearer_token_env_var = "OCTOPARSE_API_KEY"` |
| Antigravity (IDE and CLI) | `~/.gemini/config/mcp_config.json` | `mcpServers` | OAuth (`/mcp`) or `Authorization: Bearer` header; `"url"` preferred over legacy `"serverUrl"` |
| Cursor (Grok Build) | `~/.cursor/mcp.json` or `.cursor/mcp.json` | `mcpServers` | OAuth (**Connect**) or `Authorization: Bearer` header |
| VS Code (GitHub Copilot) | `.vscode/mcp.json` (preferred) or user settings | `servers` (in file), `mcp.servers` (in settings) | OAuth or secure input variable for `Authorization: Bearer` |
| OpenClaw | `~/.openclaw/openclaw.json` | `mcp.servers` | Native `transport: "streamable-http"` + `auth: "oauth"` (`openclaw mcp login octoparse`) or `Bearer ${OCTOPARSE_API_KEY}`; legacy `mcporter` also works |
| Gemini CLI | `~/.gemini/settings.json` or `.gemini/settings.json` | `mcpServers` | OAuth or `Authorization: Bearer` header |
| Qwen Code | `~/.qwen/settings.json` or `.qwen/settings.json` | `mcpServers` | OAuth or `Authorization: Bearer` header |
| TRAE | Settings MCP panel (preferred) or `.trae/mcp.json` | `servers` | OAuth or `Authorization: Bearer` header |
| ChatGPT, Claude, Gemini web | Web UI Connectors / Plugins | Custom MCP URL `https://mcp.octoparse.com` | **OAuth 2.1 only** (no custom API key headers) |
| Grok / Grok Bot | Connect Apps (`grok.com/connectors`) | Custom MCP URL `https://mcp.octoparse.com` | OAuth 2.1 or `Authorization: Bearer` header |

Standard JSON entry for `mcpServers` and `servers` clients (omit `headers` for OAuth 2.1):

```json
{
  "octoparse": {
    "type": "http",
    "url": "https://mcp.octoparse.com",
    "headers": {
      "Authorization": "Bearer YOUR_API_KEY"
    }
  }
}
```

On Windows, substitute `%USERPROFILE%` for `~`.

## Per-client quirks

### Codex

Codex CLI and the Codex IDE extension share `~/.codex/config.toml`. For API key auth without putting a key on disk, bind an environment variable:

```bash
codex mcp add octoparse --url https://mcp.octoparse.com --bearer-token-env-var OCTOPARSE_API_KEY
```

### Antigravity

Antigravity IDE and Antigravity CLI share `~/.gemini/config/mcp_config.json`. Legacy `"serverUrl"` entries still work, though `"url"` is preferred. Run `/mcp` in Antigravity CLI or refresh MCP Servers in the IDE to trigger OAuth sign-in or recover an expired session.

### Cursor

- Cursor enforces a ceiling of roughly 40 active tools. Octoparse contributes 17. If other servers push the total past the ceiling, Octoparse tools disappear silently. Disable another server rather than reconfiguring Octoparse.
- Agent Mode must be enabled. MCP tools do not run in Ask Mode.
- Requires Cursor v0.40 or later.

### VS Code

- Requires an active GitHub Copilot subscription.
- Prefer `.vscode/mcp.json` with the `servers` key. User and workspace settings use a nested `mcp.servers` object; mixing the two shapes fails silently.
- Use VS Code secure input variables for an `Authorization: Bearer` API key.
- Dev containers require the server inside the container config, not only on the host.

### Web Connectors (ChatGPT, Claude, Gemini, Grok)

- ChatGPT, Claude web/desktop, and Gemini web Connectors support OAuth 2.1 only and do not accept custom API key headers.
- Claude Free supports up to 1 custom remote MCP connector; paid plans support multiple.
- On Team, Business, Enterprise, or Edu workspaces, an admin may need to enable custom MCP connectors before users can add `https://mcp.octoparse.com`.

### OpenClaw

Current OpenClaw connects natively over Streamable HTTP in `~/.openclaw/openclaw.json`:

```json
{
  "mcp": {
    "servers": {
      "octoparse": {
        "transport": "streamable-http",
        "url": "https://mcp.octoparse.com",
        "auth": "oauth"
      }
    }
  }
}
```

Then run `openclaw mcp login octoparse` and restart the OpenClaw Gateway if needed. Older OpenClaw setups that bridge stdio to remote HTTP can still use `mcporter`.

### Gemini CLI and Qwen Code

- Trust mode may need approval before tools can run.
- Tool allow-lists or deny-lists can hide individual Octoparse tools. Check tool filters if only part of the 17 tools appear.
- Per-server timeouts can cut off `create_template_scraper`, `create_agent_scraper`, `create_agent_data_task`, `send_agent_message`, or `get_agent_progress` (each waits up to 45 seconds). Raise the server timeout if calls abort early.

### TRAE

The Settings MCP panel is the supported setup path; `.trae/mcp.json` works as a file fallback.

## Diagnosis order

Work in this order before chasing client-specific quirks:

1. **No Octoparse tools at all.** Server not registered, or client not restarted after editing config.
2. **Tools present, every call returns 401 or 403.** Not authorized, expired token, revoked key, or wrong header (`x-api-key` instead of `Authorization: Bearer YOUR_API_KEY`).
3. **Worked yesterday, fails today.** Expired `Mcp-Session-Id` session or expired OAuth token. Refresh or re-authorize before editing config.
4. **Only some of the 17 tools appear.** Tool ceiling (Cursor) or tool filtering (Gemini CLI, Qwen Code).
5. **HTTP 429 Too Many Requests.** Rate limit hit (300 requests/minute). Wait `X-RateLimit-Reset` seconds and use `waitSeconds` (20 to 45) instead of rapid polling.
