# MCP, Plugin & CLI Tool Integration Plan

> **Audit Date:** 2026-12-16 | **Governing Decision:** [`ADR-0008`](../DECISIONS.md#adr-0008-developer-tooling-mcp-plugins--rtk-adoption)

---

## 1. Verified Current Integrations

| Tool / Integration | Scope | Status | Relevance to Trace2Table | Notes |
|---|---|---|---|---|
| **Antigravity Built-in Subagents** (`self`, `research`, `browser`, `image-generator`) | Platform | **Active & Verified** | High — `browser` enables mobile viewport & UI verification; `research` handles read-only codebase/web research | Ready immediately |
| **Antigravity Workspace Rules & Skills** (`AGENTS.md`, `.agents/skills/`) | Project | **Configured & Verified** | High — enforces SOLID OS & orchestrates the 5 agents via `define_subagent` | `AGENTS.md` kept < 24 KB to avoid truncation |
| **Context7 Plugin** (`context7` v1.0.1 + `context7_context7` MCP) | Global (`~/.gemini/config`) | **Installed & Verified** | High — provides live, version-specific framework documentation (`resolve-library-id`, `query-docs`) once `ADR-0002` is ratified | Active in current session |
| **Chrome DevTools Plugin** (`chrome-devtools-plugin` v1.14.0) | Global (`~/.gemini/config`) | **Installed & Verified** | High — adds `a11y-debugging`, `debug-optimize-lcp`, `cookie-debugging`, `inspect-in-devtools`, `memory-leak-debugging`, and `chrome-devtools` skills | Active in current session |
| **Ponytail Plugin** (`ponytail`, `ponytail-review`, `ponytail-audit`, `ponytail-debt`) | Global (`~/.gemini/config`) | **Enabled & Verified** | High — prevents over-engineering during prototype and full builds | Active in all turns |
| **DAK Plugin** (`dak` v1.2.0 + `dak-notebook`, `dak-data-agent-kit`) | Global (`~/.gemini/config`) | **Enabled (Partially Relevant)** | Low/Optional — useful only if GCP/BigQuery/notebooks are later used; `gcloud` not installed locally | GCP service MCPs unconfigured |
| **GitHub CLI (`gh` 2.106.1)** | Local Host | **Installed & Authenticated** (`DevanshSrajput`) | High — PR automation, repo creation, branch protection setup | Ready once remote repo is created |
| **RTK (Rust Token Killer)** | Local Host | **Not Installed** | Medium — compresses repetitive CLI output (`git`, `test`, `lint`) to save tokens | Requires user installation before enabling |
| **Docker / Docker Compose** | Local Host | **Not Installed** | High (if `TRD.md` Postgres container plan is accepted) | Tracked in `ADR-0003` |
| **Global `mcp_config.json`** | Global (`~/.gemini/config/mcp_config.json`) | **Empty (`{}`)** | Pending — Antigravity reads MCP configs globally or via plugins (not bare workspace root) | Do not fabricate project MCPs |

---

## 2. Optional Marketplace Plugins (Still Uninstalled)

Discovered via Antigravity Marketplace (`search_marketplace`):
1. **SAST / Security Verification** (optional, once stack is confirmed):
   - `antigravity-plugins-partners/plugin/sonarqube`
   - `antigravity-plugins-partners/plugin/endor-labs-agent-kit`
   - `antigravity-plugins-partners/plugin/cortex-appsec`

## 3. Enabling RTK (If Desired by User)
Because `rtk` is not present on this Windows machine, it has **not** been wired into project scripts or hooks. If you install `rtk` later and verify `rtk --version`, update `.config/environment-audit.json` and `MEMORIES.md`.
