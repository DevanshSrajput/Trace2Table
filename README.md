# Trace2Table

> **Status:** Prototype Built & Validated (`ADR-0001`–`ADR-0004`, `ADR-0006`–`ADR-0007` Accepted)  
> **Owner:** SynthRun | **Framework:** SOLID OS

Trace2Table turns a product's post-purchase QR touchpoint into a calm, mobile-first experience: immediate access to batch details and illustrative lab reports without marketing consent, followed by optional product discovery, explicit WhatsApp engagement, simulated reorder/subscription journeys, and event-derived analytics.

---

## Local Quickstart (No Docker Required)

### 1. Start the Backend API (`apps/api` on port `8000`)
```powershell
cd apps/api
uv sync --dev
uv run uvicorn app.main:app --host 127.0.0.1 --port 8000
```
On startup in `APP_ENV=local`, the backend initializes the schema (SQLite fallback `./trace2table_dev.db` by default, or PostgreSQL via `DATABASE_URL`) and seeds 3 synthetic products, batches, QRs, recipes, illustrative PDFs, and sample analytics events.

### 2. Start the Frontend Web App (`apps/web` on port `3000`)
```powershell
cd apps/web
pnpm install
pnpm dev
```
Open `http://localhost:3000` for the Demo Launcher, or go directly to:
- `http://localhost:3000/q/DEMO-QR-TOOR-001`
- `http://localhost:3000/q/DEMO-QR-MOONG-001`
- `http://localhost:3000/q/DEMO-QR-RICE-001`
- `http://localhost:3000/q/DEMO-QR-RETIRED-001` (retired QR recovery state)
- `http://localhost:3000/admin` (read-only event-derived dashboard)

### Optional Containerized PostgreSQL Setup
If Docker is installed, run:
```powershell
docker compose up --build
```

---

## Verification Commands
```powershell
# Workspace & secret hygiene
powershell -ExecutionPolicy Bypass -File ./scripts/validate-environment.ps1
powershell -ExecutionPolicy Bypass -File ./scripts/check-secrets.ps1

# Backend checks
cd apps/api
uv run ruff check app tests migrations
uv run mypy app tests
uv run pytest -v

# Frontend checks
cd apps/web
pnpm typecheck
pnpm test
pnpm build
```

---

## Workspace Map

| Path | Purpose |
|---|---|
| [`Initial_Docs/`](./Initial_Docs/README.md) | Preserved initial product, technical, schema, UX, and sprint planning documents |
| [`apps/api/`](./apps/api/pyproject.toml) | FastAPI backend, SQLAlchemy 2 models, Alembic migrations, demo adapters, Pytest suite |
| [`apps/web/`](./apps/web/package.json) | Next.js App Router frontend, Tailwind CSS tokens, Framer Motion, Vitest & Playwright E2E |
| [`AGENTS.md`](./AGENTS.md) | Central engineering constitution, coding standards, guardrails, and agent rules |
| [`MEMORIES.md`](./MEMORIES.md) | Persistent project knowledge repository |
| [`DECISIONS.md`](./DECISIONS.md) | Technical Decision Records (ADRs) |
| [`WORKFLOWS.md`](./WORKFLOWS.md) | Standardized end-to-end engineering lifecycle workflows |
| [`agents/`](./agents/README.md) | Five specialized agent charters, `PROMPT.md` definitions, and collaboration protocol |
| [`standards/`](./standards/README.md) | **SOLID OS** engineering, WCAG 2.2 AA accessibility, security, architecture, and readiness standards |
| [`references/`](./references/README.md) | Verified technical reference indexes |
| [`workflows/`](./workflows/README.md) | Detailed development, QA, debugging, CI/CD, and release/rollback runbooks |
| [`.agents/`](./.agents/README.md) | Native Antigravity workspace skills |
| [`.config/`](./.config/README.md) | Environment audit, MCP integration plan, and quality-gate configuration |
| [`scripts/`](./scripts/README.md) | Environment validation and secret-hygiene scripts |
