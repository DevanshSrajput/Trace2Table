# DECISIONS.md — Technical Decision Records (ADR / TDR)

> **Owner:** Planning & Architecture Engineer | **Approval:** Human Lead Required for Accepted ADRs  
> **Policy:** Do not invent or retroactively force undecided stack choices. Record unresolved choices as `Proposed` or `Pending` until explicitly ratified.

---

## Decision Index

| ID | Title | Status | Date | Owner |
|---|---|---|---|---|
| [ADR-0001](#adr-0001-establish-solid-os-and-technology-agnostic-agentic-foundation) | Establish SOLID OS & Technology-Agnostic Agentic Foundation | **Accepted** | 2026-12-16 | Architecture Engineer |
| [ADR-0002](#adr-0002-application-technology-stack-selection) | Application Technology Stack Selection | **Accepted** | 2026-12-16 | Architecture Engineer |
| [ADR-0003](#adr-0003-local-database--container-runtime-strategy) | Local Database & Container Runtime Strategy | **Accepted** | 2026-12-16 | DevOps Engineer |
| [ADR-0004](#adr-0004-repository-layout--package-management-strategy) | Repository Layout & Package Management Strategy | **Accepted** | 2026-12-16 | Architecture Engineer |
| [ADR-0005](#adr-0005-qr-identifier-routing--batch-source-of-truth) | QR Identifier, Routing & Batch Source of Truth | **Pending** *(Discovery Blocked — Prototype Seeded)* | 2026-12-16 | Architecture Engineer |
| [ADR-0006](#adr-0006-external-commerce--whatsapp-integration-strategy) | External Commerce & WhatsApp Integration Strategy | **Accepted** *(Demo Adapters)* | 2026-12-16 | Architecture Engineer |
| [ADR-0007](#adr-0007-demo-hosting-authentication--ci-cd-platform) | Demo Hosting, Authentication & CI/CD Platform | **Accepted** | 2026-12-16 | DevOps Engineer |
| [ADR-0008](#adr-0008-developer-tooling-mcp-plugins--rtk-adoption) | Developer Tooling: MCP Plugins & RTK Adoption | **Pending** *(Context7 & Chrome DevTools Installed)* | 2026-12-16 | Architecture Engineer |

---

## ADR Template

```markdown
## ADR-XXXX: <Title>
- **Decision ID:** ADR-XXXX
- **Date:** YYYY-MM-DD
- **Status:** Pending | Proposed | Accepted | Superseded | Rejected
- **Context:** Background and constraints.
- **Problem Statement:** Clear question to resolve.
- **Options Considered:** Enumerated alternatives with pros/cons.
- **Selected Approach:** Chosen option (or `Undecided — awaiting review`).
- **Reasoning:** Evidence-based rationale.
- **Consequences:** Trade-offs, follow-up tasks, risks.
```

---

## ADR-0001: Establish SOLID OS & Technology-Agnostic Agentic Foundation

- **Decision ID:** ADR-0001
- **Date:** 2026-12-16
- **Status:** Accepted
- **Context:** Trace2Table is a greenfield repository containing only `Initial_Docs/` planning materials. No application code, stack lock-in, or engineering infrastructure exists. Antigravity is the primary agentic environment, natively discovering `AGENTS.md`, `.agents/skills/`, and `define_subagent` workflows.
- **Problem Statement:** How should we structure the workspace, governance, standards, references, and multi-agent lifecycle before application coding begins without prematurely locking in frameworks or tools?
- **Options Considered:**
  1. **Immediate stack scaffolding:** Scaffold Next.js/FastAPI immediately from `Initial_Docs/TRD.md` before establishing standards or validating environment gaps (e.g., missing Docker).
  2. **Technology-agnostic SOLID OS foundation first:** Establish root knowledge files (`AGENTS.md`, `MEMORIES.md`, `DECISIONS.md`, `WORKFLOWS.md`), `standards/` (SOLID OS + WCAG 2.2 AA), `agents/` + `.agents/skills/` integration, `references/`, and validation scripts while keeping stack choices as Pending ADRs.
- **Selected Approach:** Option 2 — Technology-agnostic SOLID OS foundation first.
- **Reasoning:** Prevents rework, enforces security/privacy/accessibility guardrails from Day 0, honors greenfield non-negotiable rules, and reconciles `Initial_Docs` proposals with verified machine capabilities (e.g., Antigravity rules cap, absent `docker`/`rtk`).
- **Consequences:**
  - Positive: Clear role boundaries, independent QA gate, preserved `Initial_Docs/`, zero premature dependencies.
  - Negative: Requires an explicit human confirmation step (`ADR-0002`–`ADR-0004`) before Day 0 application scaffolding begins.

---

## ADR-0002: Application Technology Stack Selection

- **Decision ID:** ADR-0002
- **Date:** 2026-12-16
- **Status:** Accepted
- **Context:** `Initial_Docs/README.md` and `Initial_Docs/TRD.md` propose a modular monolith: Next.js App Router + TypeScript + Tailwind CSS + shadcn/ui + Framer Motion + Lucide on the frontend; FastAPI + Pydantic v2 + SQLAlchemy 2 + Alembic on the backend; PostgreSQL + S3-compatible object storage; Pytest + Vitest + Playwright for testing. Ratified during project kickoff interview on 2026-12-16.
- **Problem Statement:** Which application technology stack should Trace2Table standardize on?
- **Options Considered:**
  1. **Proposed `TRD.md` Stack (Next.js App Router + FastAPI + PostgreSQL):** Clean separation between UI and Python API, strong typing (`Pydantic v2`, `TypeScript`), aligns directly with `BACKEND_SCHEMA.md` and `IMPLEMENTATION_PLAN.md`.
  2. **Unified TypeScript Monolith (Next.js App Router + Route Handlers/tRPC + PostgreSQL):** Single language/toolchain, diverges from `Initial_Docs/TRD.md` Python backend plan.
  3. **Minimal prototype without ORM migrations.**
- **Selected Approach:** Option 1 — Ratify `Initial_Docs/TRD.md` stack (Next.js App Router, TypeScript, Tailwind CSS, shadcn/ui-style accessible primitives, Framer Motion, Lucide, FastAPI, Pydantic v2, SQLAlchemy 2, Alembic, Pytest, Vitest, Playwright).
- **Reasoning:** Explicitly confirmed by user; preserves architectural separation and aligns with all initial docs.
- **Consequences:** Stack-specific linting, formatting, typecheck, and CI workflows are now unblocked.

---

## ADR-0003: Local Database & Container Runtime Strategy

- **Decision ID:** ADR-0003
- **Date:** 2026-12-16
- **Status:** Accepted
- **Context:** `Initial_Docs/TRD.md` proposes Docker Compose (`db` PostgreSQL + S3-compatible storage). Local host lacks `docker` and `psql`. Ratified during kickoff interview on 2026-12-16.
- **Problem Statement:** How should local database and PDF report storage work seamlessly without Docker while staying PostgreSQL-ready?
- **Options Considered:**
  1. **PostgreSQL-first with local SQLite + filesystem storage fallback** alongside `docker-compose.yml` and Alembic migrations for Postgres.
  2. **Hosted/cloud PostgreSQL URL.**
  3. **Block until Docker Desktop is installed.**
- **Selected Approach:** Option 1 — PostgreSQL-first SQLAlchemy 2 models + Alembic migrations + `docker-compose.yml` (Postgres + MinIO), paired with a local SQLite `DATABASE_URL` default and `LocalReportStorageAdapter` fallback for immediate zero-Docker local development and testing.
- **Reasoning:** Unblocks immediate local development and automated testing while preserving full PostgreSQL parity and S3-compatible adapter boundaries.
- **Consequences:** Models and queries must use dialect-neutral SQLAlchemy constructs (e.g., `JSON` with `JSONB` variant for Postgres, portable UUID/string handling, ORM aggregations).

---

## ADR-0004: Repository Layout & Package Management Strategy

- **Decision ID:** ADR-0004
- **Date:** 2026-12-16
- **Status:** Accepted
- **Context:** `Initial_Docs/IMPLEMENTATION_PLAN.md` suggests `apps/web` + `apps/api` + `infra/` + `scripts/`. Both `pnpm` (`12.29.0`) and `uv` (`0.12.3`) are verified installed locally.
- **Problem Statement:** Which monorepo structure and package managers should be standardized?
- **Options Considered:**
  1. **`apps/web` (`pnpm`) + `apps/api` (`uv`)** with lockfiles.
  2. **`apps/web` (`npm`) + `apps/api` (`pip`/`venv`)**.
  3. **`apps/web` (`pnpm`) + `apps/api` (`pip`/`venv`)**.
- **Selected Approach:** Option 1 — `apps/web` managed with `pnpm` and `apps/api` managed with `uv`.
- **Reasoning:** Matches `IMPLEMENTATION_PLAN.md` layout and leverages fast, deterministic lockfiles with verified local tooling.
- **Consequences:** `apps/web/pnpm-lock.yaml` and `apps/api/uv.lock` (or `pyproject.toml`) will govern builds and CI caching.

---

## ADR-0005: QR Identifier, Routing & Batch Source of Truth

- **Decision ID:** ADR-0005
- **Date:** 2026-12-16
- **Status:** Pending *(Discovery Blocked — see `Initial_Docs/PRD.md` §10)*
- **Context:** The prototype uses synthetic codes (`DEMO-QR-TOOR-001`) on `/q/{code}`, while production feasibility depends on how printed packaging QR codes are structured and whether existing QR URLs can be redirected.
- **Problem Statement:** Does each QR encode a batch, SKU, pack, or generic product URL, can existing QR destinations be redirected, and where do authoritative batch records and lab PDFs live?
- **Options Considered:**
  1. **Prototype Synthetic Seed Data + Local/Object PDFs** (for immediate CEO demo only).
  2. **Redirect / Resolver Mapping Layer** bridging legacy QR URLs to `/q/{code}` with brand CMS/ERP sync (post-discovery).
- **Selected Approach:** Undecided for production; prototype guardrails mandate synthetic records only until discovery answers are obtained.
- **Reasoning:** Prevents building fragile assumptions around packaging constraints or unverified lab data.
- **Consequences:** Discovery questions in `MEMORIES.md` §5 remain open blockers for pilot scoping, not for synthetic prototype development.

---

## ADR-0006: External Commerce & WhatsApp Integration Strategy

- **Decision ID:** ADR-0006
- **Date:** 2026-12-16
- **Status:** Accepted *(Demo Adapters)*
- **Context:** `Initial_Docs/TRD.md` proposes `CommerceAdapter` and `MessagingAdapter` interfaces with `DemoCommerceAdapter` and `DemoMessagingAdapter` for the prototype, deferring Shopify/OMS and WhatsApp Business Platform until credentials and legal/consent approvals exist.
- **Problem Statement:** Confirm adapter interface boundaries and which D2C/messaging platforms must be supported post-prototype.
- **Options Considered:**
  1. **Port/Adapter Hexagonal Boundary:** Core services call `CommerceAdapter` / `MessagingAdapter`; demo adapters run in prototype; live adapters swapped via env/config after approval.
  2. **Direct SDK Calls:** Rejected (violates DIP and risks accidental live calls in demo mode).
- **Selected Approach:** Option 1 — `CommerceAdapter`, `MessagingAdapter`, and `ReportStorageAdapter` ports with `DemoCommerceAdapter`, `DemoMessagingAdapter`, and `LocalReportStorageAdapter` active in prototype mode. Pilot vendor adapters remain deferred until discovery & approvals.
- **Reasoning:** Protects demo safety and isolates vendor churn.
- **Consequences:** No live Shopify or WhatsApp credentials may be configured until written approval and security/legal review.

---

## ADR-0007: Demo Hosting, Authentication & CI/CD Platform

- **Decision ID:** ADR-0007
- **Date:** 2026-12-16
- **Status:** Accepted
- **Context:** `gh` CLI (`2.106.1`) is authenticated for `DevanshSrajput`, and the prototype needs a smooth CEO demo flow alongside protected mutating admin operations and automated CI checks. Ratified during kickoff interview on 2026-12-16.
- **Problem Statement:** How should `/admin` access, dev demo-reset protection, root entry navigation, and CI/CD be configured?
- **Options Considered:**
  1. **Read-only `/admin` dashboard open for CEO demo; mutating dev demo-reset gated behind `APP_ENV=local` + server-side admin key; add root `/` demo launcher; configure GitHub Actions CI workflow.**
  2. **Gate `/admin` view behind login even in prototype mode.**
  3. **Leave all admin actions unauthenticated and defer CI.**
- **Selected Approach:** Option 1 — Read-only `/admin` dashboard accessible for the CEO demo, mutating `POST /api/v1/admin/demo/reset` gated behind `APP_ENV=local` and a server-side `DEMO_ADMIN_KEY` header check, root `/` demo launcher linking to all 3 QR codes + invalid QR + `/admin`, and `.github/workflows/ci.yml` covering lint, typecheck, Pytest, Vitest, Playwright E2E/a11y, and secret scan.
- **Reasoning:** Balances zero-friction CEO demonstration with explicit safety for mutating endpoints and automated PR quality gates.
- **Consequences:** Future production admin CRUD/write routes must enforce full user authentication/RBAC before enabling in non-local environments.

---

## ADR-0008: Developer Tooling: MCP Plugins & RTK Adoption

- **Decision ID:** ADR-0008
- **Date:** 2026-12-16
- **Status:** Pending *(Partially Resolved: `Context7` v1.0.1 and `Chrome DevTools` v1.14.0 installed; `rtk` and SAST plugins pending)*
- **Context:** `ponytail`, `dak`, `context7` (`1.0.1`), and `chrome-devtools-plugin` (`1.14.0`) are installed globally. `rtk` (CLI token compressor) is not installed locally. Global `mcp_config.json` has no custom servers configured. Optional Marketplace SAST/SCA plugins (`sonarqube`, `endor-labs-agent-kit`, `cortex-appsec`) remain uninstalled.
- **Problem Statement:** Should `rtk` and any optional SAST/security Marketplace plugins also be installed for Trace2Table?
- **Options Considered:**
  1. Install `rtk` locally and optionally add a SAST/SCA Marketplace plugin after `ADR-0002` locks the stack.
  2. Proceed with the currently installed plugins (`ponytail`, `context7`, `chrome-devtools-plugin`) plus CI-based SAST/SCA checks.
- **Selected Approach:** Undecided for `rtk` and optional SAST plugins — documented in `.config/mcp-integration-plan.md`.
- **Reasoning:** `Context7` and `Chrome DevTools` are now active; remaining optional tooling awaits user preference.
- **Consequences:** Current workflow uses verified local tools plus `ponytail`, `context7`, and `chrome-devtools-plugin` without assuming `rtk`.
