# Trace2Table

> **Status:** Live Prototype Deployed & Validated (`ADR-0001`–`ADR-0004`, `ADR-0006`–`ADR-0007` Accepted)  
> **Owner:** SynthRun | **Framework:** SOLID OS

Trace2Table turns a product's post-purchase QR touchpoint into a calm, mobile-first experience: immediate access to batch details and illustrative lab reports without marketing consent, followed by optional product discovery, explicit WhatsApp engagement, simulated reorder/subscription journeys, and event-derived analytics.

---

## Live Deployment (Railway — `production`)

Hosted on Railway (`Postgres` + `api` + `web`) with automatic redeploys from `DevanshSrajput/Trace2Table@main`:

- **Frontend Demo Launcher:** https://web-production-c74ec327.up.railway.app
- **Sample QR Journeys:**
  - https://web-production-c74ec327.up.railway.app/q/DEMO-QR-TOOR-001
  - https://web-production-c74ec327.up.railway.app/q/DEMO-QR-MOONG-001
  - https://web-production-c74ec327.up.railway.app/q/DEMO-QR-RICE-001
  - https://web-production-c74ec327.up.railway.app/q/DEMO-QR-RETIRED-001 *(retired QR recovery state)*
- **Engagement Dashboard:** https://web-production-c74ec327.up.railway.app/admin
- **Backend API & Docs:** https://api-production-36860e7f.up.railway.app/docs
- **Health Probe:** https://api-production-36860e7f.up.railway.app/api/v1/health

### Railway Service Configuration Summary
| Service | Root Directory | Key Configuration |
|---|---|---|
| `Postgres` | Managed template | Persistent PostgreSQL volume (`DATABASE_URL` shared to `api`) |
| `api` | `/apps/api` | Runs `alembic upgrade head` + `uvicorn` on `$PORT`; healthcheck `/api/v1/health`; `CORS_ORIGINS` locked to the `web` domain; `DEMO_ADMIN_KEY` stored in Railway secrets |
| `web` | `/apps/web` | Next.js production server (`next start -H 0.0.0.0 -p $PORT`); `NEXT_PUBLIC_API_BASE_URL` pointing to `api` `/api/v1` |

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
| [`client.md`](./client.md) | CEO/client meeting walkthrough guide and spoken pitch script |
