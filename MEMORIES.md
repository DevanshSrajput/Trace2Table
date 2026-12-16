# MEMORIES.md — Persistent Project Knowledge Repository

> **Last Updated:** 2026-12-16 | **Maintainer:** Planning & Architecture Engineer (with all agents)  
> **Rule:** Strictly separate **Verified Facts**, **Working Assumptions**, and **Pending Decisions**. Never promote an assumption or proposal to a fact without verification.

---

## 1. Project Context & Objectives (Verified from `Initial_Docs/`)

- **Project Name:** Trace2Table
- **Owner:** SynthRun (per `Initial_Docs/README.md`, Version `0.1`, Status `Prototype planning`)
- **Vision:** Make product transparency the beginning of a useful customer relationship.
- **Primary Objective:** Transform a product's existing static post-purchase QR touchpoint (currently hypothesized to end at a static pesticide lab report) into a calm, mobile-first experience that:
  1. Preserves immediate access to product/batch details and the associated lab report without marketing consent.
  2. Offers optional product discovery/recipes.
  3. Provides an explicit, unchecked-by-default WhatsApp opt-in (demo mode initially).
  4. Demonstrates reorder and subscription flows via simulated checkout (no payment collection).
  5. Surfaces event-derived engagement analytics in a read-only demo dashboard.
- **Target Audience for Initial Build:** CEO-facing 3-minute sales prototype demonstrating the end-to-end journey for FMCG brands, prior to discovery validation and pilot scoping.

---

## 2. Verified Repository & Environment Facts (Audited 2026-12-16)

### Repository State
- **Path:** `c:\Personal Projects\Trace2Table`
- **Git Status:** Initialized locally on branch `main` during greenfield setup (`git 2.56.1.windows.2`); no remote configured yet.
- **Initial Documentation (`Initial_Docs/`):** 6 preserved markdown files:
  - `README.md` (2,052 bytes) — Overview, guardrails, suggested stack, 8 discovery questions.
  - `PRD.md` (5,893 bytes) — Goals, non-goals, personas, P0/P1/P2 requirements, UX principles, acceptance criteria, risks.
  - `TRD.md` (5,560 bytes) — Modular monolith proposal, stack table, `/api/v1` contract (11 routes), 12-event taxonomy, adapter boundaries, AI boundaries, security/privacy, env vars.
  - `BACKEND_SCHEMA.md` (8,952 bytes) — 11-table PostgreSQL DDL (`products`, `batches`, `qr_codes`, `lab_reports`, `product_media`, `recipes`, `customers`, `consents`, `analytics_events`, `demo_orders`, `demo_subscriptions`), business rules, 3 synthetic demo records, dashboard queries.
  - `UI_UX_PLAN.md` (4,897 bytes) — Editorial food-packaging aesthetic, suggested palette tokens & typography, 7 screen specs (A–G), motion tokens, responsive breakpoints, WCAG 2.2 AA target, voice & visual QA.
  - `IMPLEMENTATION_PLAN.md` (4,902 bytes) — 5-day sprint plan (Day 0–Day 5), P0/P1/out-of-scope lock, suggested `apps/web` + `apps/api` layout, DoD, 3-minute CEO demo script, failure plan.
- **Application Code:** None exists yet (strictly greenfield).

### Verified Local Toolchain (`Windows 11 / PowerShell 5.1`)
- `git`: `2.56.1.windows.2` (user `DevanshSrajput`, email configured)
- `gh`: `2.106.1` (authenticated to `github.com` as `DevanshSrajput`)
- `node`: `v24.22.3`
- `npm`: `12.0.2`
- `pnpm`: `12.29.0`
- `yarn`: `1.22.22`
- `python`: `3.14.7`
- `uv`: `0.12.3`
- `pip`: installed with Python 3.14
- `agy`: installed (`Antigravity CLI`)
- **Missing / Not Installed locally:** `docker`, `kubectl`, `gcloud`, `bq`, `rtk` (Rust Token Killer).

### Verified Antigravity Platform Capabilities, Plugins & MCPs
- **Native Customization Discovery:** Antigravity loads `AGENTS.md` / `GEMINI.md` (24 KB per-file cap, 20k token budget), `.agents/skills/<name>/SKILL.md`, `.agents/skills.json`, `.agents/plugins.json`, and `.agents/hooks.json`.
- **Subagent Architecture:** Antigravity provides built-in `self`, `research`, `browser` (Chrome DevTools), and `image-generator` subagents, plus runtime `define_subagent` + `invoke_subagent` + `swarm` + `run_workflow`. Antigravity does **not** natively auto-load `agents/<role>/` directories as callable `TypeName`s; therefore, project-level `.agents/skills/agent-orchestrator/SKILL.md` bridges `agents/*/PROMPT.md` to `define_subagent`.
- **Installed Global Plugins (`~/.gemini/config/config.json`):**
  - `chrome-devtools-plugin` v1.14.0 (installed): 7 browser/a11y/LCP/debugging skills (`a11y-debugging`, `chrome-devtools`, `cookie-debugging`, `debug-optimize-lcp`, `inspect-in-devtools`, `memory-leak-debugging`, `troubleshooting`).
  - `context7` v1.0.1 (installed): `context7-mcp` skill + `context7_context7` MCP server (`resolve-library-id`, `query-docs`).
  - `ponytail` (enabled): 6 skills (`ponytail`, `ponytail-audit`, `ponytail-debt`, `ponytail-gain`, `ponytail-help`, `ponytail-review`).
  - `dak` v1.2.0 (enabled): GCP Data Agent Kit skills and MCP proxies (`dak-notebook` and `dak-data-agent-kit` active; GCP service MCPs require `gcloud`/project setup, not configured).
  - `googlecloudtools.datacloud_telemetry` (enabled).
- **MCP Servers (`~/.gemini/config/mcp_config.json`):** Empty `{ "mcpServers": {} }`. No project-specific external MCP servers are configured yet.

---

## 3. Working Assumptions (Require Validation)

1. **Prototype Hypothesis:** The prospect's existing QR flow currently stops at a static pesticide lab report and can be redirected or wrapped cleanly (`Initial_Docs/PRD.md`). *(Hypothesis to validate with prospect D2C team.)*
2. **Local Runtime Constraint:** Because `docker` is not currently installed on this workstation, local containerized PostgreSQL/object storage proposed in `Initial_Docs/TRD.md` cannot run until Docker (or local native Postgres / alternative DB) is installed and decided.
3. **Python Version Compatibility:** Local Python is `3.14.7`; if FastAPI/SQLAlchemy/Pydantic v2 are ratified, wheel/dependency compatibility with Python 3.14 must be verified before locking versions.
4. **Demo Data Only:** All initial products (`Organic Toor Dal`, `Organic Moong Dal`, `Organic Brown Rice`), batches, QR codes, and reports will be 100% synthetic until prospect sign-off supplies real assets.

---

## 4. Constraints & Non-Negotiable Rules

- **Prototype Scope Guardrails:** No real payments, no payment card inputs, no live Shopify/OMS writes, no live WhatsApp sending without credentials & legal/consent approval, no prospect branding/logos/live reports without permission.
- **Data & Privacy:** Zero PII in `analytics_events.properties` or logs; report access independent of consent; consent captured per channel + purpose + text version.
- **Accessibility:** WCAG 2.2 Level AA target across core customer and admin flows; usable at `360px` viewport width; `prefers-reduced-motion` respected.
- **AI Safety:** Core flows must operate without AI; no generated lab claims, certifications, or health claims.

---

## 5. Ratified Build Decisions & Remaining Discovery Questions

Ratified in [`DECISIONS.md`](./DECISIONS.md) (2026-12-16):
- **`ADR-0002` (Stack):** Next.js App Router (TypeScript, Tailwind CSS, shadcn/ui primitives, Framer Motion, Lucide) + FastAPI (Pydantic v2, SQLAlchemy 2, Alembic) + Pytest, Vitest, Playwright.
- **`ADR-0003` (DB & Storage):** PostgreSQL-first dialect-neutral SQLAlchemy + Alembic + `docker-compose.yml`, with local SQLite + filesystem `ReportStorageAdapter` fallback for immediate zero-Docker development.
- **`ADR-0004` (Layout & Pkg Managers):** `apps/web` (`pnpm`) + `apps/api` (`uv`).
- **`ADR-0006` (Adapters):** `CommerceAdapter` (`DemoCommerceAdapter`), `MessagingAdapter` (`DemoMessagingAdapter`), `ReportStorageAdapter` (`LocalReportStorageAdapter`).
- **`ADR-0007` (Admin & CI):** Read-only `/admin` open for CEO demo; mutating dev demo-reset gated behind `APP_ENV=local` + server-side `DEMO_ADMIN_KEY`; root `/` demo launcher; GitHub Actions CI.
- **Prototype Build Scope:** All P0 features plus P1 CEO-demo highlights (scripted chat preview, dashboard product/batch filters, and dev demo reset).

Remaining pending items in [`DECISIONS.md`](./DECISIONS.md):
- `ADR-0005`: Production QR identifier format & authoritative batch/report source-of-truth (pilot discovery blocked, prototype uses synthetic seed data).
- `ADR-0008`: Optional `rtk` binary and SAST Marketplace plugins.

---

## 6. Technical Discoveries & Lessons Learned

- **2026-12-16 (Antigravity Rules Budget):** Antigravity enforces a 24,000-byte per-file limit on `AGENTS.md`/`GEMINI.md`. Splitting detailed policies into `standards/`, `agents/`, and `workflows/` while keeping root `AGENTS.md` concise prevents silent rule truncation.
- **2026-12-16 (Agent Registration Gap):** Antigravity's `invoke_subagent` requires either built-in types (`self`, `research`, `browser`, `image-generator`) or runtime registration via `define_subagent`. Documenting explicit `PROMPT.md` files paired with a `.agents/skills/agent-orchestrator/SKILL.md` runbook resolves this cleanly.
- **2026-12-16 (Environment Gap):** `rtk` and `docker` are absent from the local machine despite `Initial_Docs/TRD.md` proposing Docker Compose and user interest in RTK. Both are flagged in `DECISIONS.md` and `.config/environment-audit.json`.

---

## 7. Important References

- Initial Documentation: [`Initial_Docs/README.md`](./Initial_Docs/README.md)
- Engineering Constitution: [`AGENTS.md`](./AGENTS.md)
- Decision Log: [`DECISIONS.md`](./DECISIONS.md)
- Operational Workflows: [`WORKFLOWS.md`](./WORKFLOWS.md)
- SOLID OS Standards: [`standards/README.md`](./standards/README.md)
- Verified Technical References: [`references/README.md`](./references/README.md)
