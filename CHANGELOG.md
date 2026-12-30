# Changelog

Claude Code delivers updates only when the manifest `version` changes — pushing commits
without bumping it has no effect, and `/plugin update` will report "already at the latest
version". Every user-visible change therefore needs an entry and a bump.

## 3.0.0 — 2026-12-30

Major platform alignment with Octoparse's current 17-tool hosted MCP server, evolving the
plugin into a clean, non-overlapping **3-skill suite** (`octoparse-ultimate-scraper`,
`octoparse-task-manager`, `octoparse-mcp-setup`) covering maintained templates, zero-code
Cloud Agent scraping, native cloud scheduling, visual diagnostics/self-healing, and
5-format cloud exports.

### Added

- **Octoparse Cloud Agent workflow (`references/cloud-agent.md` inside
  `octoparse-ultimate-scraper`)** — seamless fallback from 670+ maintained templates to
  Octoparse's cloud AI agent: choosing between one-shot collection
  (`create_agent_data_task`) and reusable Python scrapers (`create_agent_scraper`),
  plan-first scope clarification, explicit **paid-proxy (`country`) traffic-fee consent**
  protocol, cursor-based polling (`get_agent_progress`), multi-turn steering & failure
  recovery (`send_agent_message` including `resume: true`), quiet-period honesty,
  untrusted-data hygiene, mandatory partial-data recovery, and `cancel_agent_run`.
- **`octoparse-task-manager` skill** — full post-creation task lifecycle: task inventory
  by `kind` (`list_tasks`), inspecting scraper configs and time zones (`get_scraper`),
  configuring `OneTime` and `Recurring` schedules, cloud settings, and Python scraper
  inputs (`update_scraper`), run control (`start_cloud_run`, `stop_cloud_run`,
  `list_cloud_runs`), visual diagnostics + Cloud Agent self-healing
  (`list_cloud_run_subtasks` + `get_cloud_run_diagnostics` logs and page screenshots),
  immediate read-only row previews, partial-data recovery, and 5-format async file export.
- **Native 5-format cloud file export** — `get_data` covers both inline row inspection
  (`offset` / `size`) and asynchronous full-file export (`Excel`, `CSV`, `JSON`, `XML`,
  `HTML`) via `subscribeId`, with explicit security guidance around public `fileUrl` links.
- **Multi-agent distribution & anti-drift tooling** — added `gemini-extension.json`,
  generated `agents/AGENTS.md`, and `scripts/sync_agents_md.py` enforced in CI.

### Changed

- **Migrated every skill, reference, workflow guide, and eval to the current 17-tool MCP
  contract:**
  - `search_templates(id/slug)` split into `search_templates(query, limit)` +
    `get_template(templateId | templateName)`.
  - `execute_task` → `create_template_scraper` (documenting 24-hour `isReplayed`
    idempotency).
  - `search_tasks` → `list_tasks` (documenting `kind`, `taskIds`, `latestCloudRun`,
    `cloudAgent`, and `Unexecuted` status).
  - `get_task_status` → `list_cloud_runs` / `get_scraper` / `get_agent_progress`.
  - `start_or_stop_task` → `start_cloud_run` + `stop_cloud_run`.
  - `export_data` → `get_data` (`lotNo` optional, `offset`/`size`, native file export).
- **Clear `web_fetch` boundary** — single-page static reading stays with standard web
  fetch; Octoparse handles multi-page, structured, dynamic/anti-bot, and reusable jobs.
- **Uncovered sites now route to Octoparse Cloud Agent** instead of stopping at a hard
  "no" — while keeping strict honesty about preset template coverage gaps so agents never
  silently substitute an unrelated template.
- **Repeat monitoring now uses native cloud schedules** (`update_scraper`) in
  `competitor-price-monitoring.md` and `serp-visibility.md`, while keeping monthly row
  allowance sizing (and Free plan's 100-row Cloud Agent single-run cap) front and center.
- Updated `octoparse-mcp-setup` verification calls to `list_tasks(page=1, size=1)`,
  updated Cursor's tool count note from 11 to 17, and cross-linked
  `octoparse/octoparse-one-shot` for non-MCP / CI environments.
- Updated `README.md`, `CONTRIBUTING.md`, manifests (5 version locations), and evals.

### Removed

- **Removed the retired dataset capability** (`references/dataset-capability.md` and all
  references to `describe_ecommerce_dataset`, `ecommerce_data_task`, and
  `query_collected_reviews`, which are no longer part of the Octoparse MCP server).
  Uncovered marketplaces such as Temu and TikTok Shop now route cleanly to Octoparse Cloud
  Agent.

## 2.3.0 — 2026-08-12

### Added

- **The tasks you configured in Octoparse yourself are now reachable.** `search_tasks`
  returns the whole account, not only what MCP created, so the agent can find a task you
  built in the client, export what it already collected, or start a fresh run. Exporting a
  finished lot costs nothing; starting a run bills like any other.

### Fixed

- The agent no longer filters `search_tasks` by `status` when looking for your work. A
  configured task that has never run reports `Ready`, which no filter value matches, so
  filtering hid exactly the tasks people ask about.
- `collectedRows` is not trusted on a task that ran before the session. A completed task
  returned `0` alongside a valid lot; row counts come from the export now.

## 2.2.0 — 2026-08-12

**Action required if you installed 2.1.0 or earlier in Claude Code.** The plugin and the
marketplace were both named `octoparse`, so installing meant typing
`/plugin install octoparse@octoparse`. Remove the old entry and reinstall:

```
/plugin marketplace add octoparse/agent-skills
/plugin install octoparse@octoparse-agent-skills
```

### Changed

- The marketplace is now `octoparse-agent-skills`, and the plugin inside it is `octoparse`.
  One marketplace, one plugin: every official Octoparse capability an agent can use arrives
  through this single install, so nothing has to be discovered or installed twice as more
  skills ship. Nothing about the skills themselves changed.
- `support@octoparse.com` is published in the manifests, so the plugin listing carries a
  way to reach us.
- README: the overview leads with the data an agent can reach, install instructions are
  corrected against the actual CLI syntax, and the free quota is described as a quota
  rather than a tier.

## 2.1.0 — 2026-08-11

Corrections and hardening on top of 2.0.0. **Update if you installed at any point during
the 2.0.0 window**: two of these change the advice the agent gives you.

### Fixed

- **Free allowance is 2,000 rows per month, not per week.** The earlier figure was four
  times too generous, so cost estimates and suggested schedules were wrong. Cadence advice
  is recalculated — most daily schedules do not fit a free account.
- **The agent no longer handles your API key.** It prints instructions and waits; it will
  not accept a key pasted into the conversation, and will not write one to a file, a
  command argument, or an environment variable on your behalf.
- Removed 369 hardcoded prices. Pricing is read live from the service at run time, so
  quotes stay correct across repricing.

### Changed

- Positioned as Octoparse's collection capability rather than a template picker, with
  templates, managed datasets, and planned agent-generated tasks as parallel paths.
- Cost is expressed in rows rather than dollars, since the row allowance is what stops a
  run from completing.
- Seven per-client MCP configuration files collapsed into one, with a diagnosis order that
  resolves most symptoms before any client-specific detail matters.

### Added

- `scripts/check_evals.py` and a CI workflow covering curated references, eval
  consistency, skill frontmatter, manifest version agreement, and internal links.
- Template knowledge packs reconnected, keyed by template id, with the Google Maps
  one-location-per-task constraint now stated in the lead-generation guide.

## 2.0.0 — 2026-08-11

Rebuilt around a single entry-point skill covering the full template library.

### Removed

- `octoparse-lead-generation`, `octoparse-social-media-competitor-monitoring`, and
  `octoparse-link-template`. Their coverage is now inside `octoparse-ultimate-scraper`;
  evals were migrated and the chain-validation rules survive in `references/chaining.md`.

### Added

- `octoparse-ultimate-scraper` with nine workflow guides organised by user need rather
  than by the library's category tags.
- An execution contract verified against the live MCP service. Seven documented behaviours
  turned out not to match it, including local-only templates not being filtered from
  search results and `templateName` being a slug rather than a display name.
- Plugin manifests for both Agent Plugins 1.0.0 and Claude Code, and verified installation
  through skills.sh.

### Changed

- `octoparse-mcp-setup` narrowed from a seven-client configuration matrix to authorization
  and troubleshooting, since the plugin now declares the MCP server itself.
