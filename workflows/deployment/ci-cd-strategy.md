# CI/CD Strategy & Pending Automation Checklist

> **Owner:** DevOps & Deployment Engineer | **Status:** Architecture Ready / Stack Implementation Pending (`ADR-0002`, `ADR-0003`, `ADR-0007`)

---

## 1. Pipeline Architecture (Technology-Neutral)

Every Pull Request targeting `main` and every push to `main` runs the following ordered stages:

```text
[Stage 1: Hygiene & Security Pre-Check]
  - Secret detection (repo diff + history check)
  - Commit / PR metadata validation
        │
        ▼
[Stage 2: Static Quality & Supply Chain]
  - Formatter check
  - Linter check
  - Strict type checking
  - SAST & SCA (dependency CVE/license scan)
        │
        ▼
[Stage 3: Build & Automated Tests]
  - Application build validation (frontend + backend)
  - Unit & integration tests (with ephemeral DB service)
  - API contract validation
        │
        ▼
[Stage 4: Browser E2E & Accessibility Gate]
  - End-to-end Playwright/browser critical path (360px + desktop)
  - Automated WCAG 2.2 AA scan
        │
        ▼
[Stage 5: Preview / Release Gate]
  - Preview deployment (PR / main) -> Smoke test
  - Production deployment -> Explicit Human Approval Gate -> Post-deploy smoke test
```

---

## 2. Pull Request Quality Gates & Approvals

- **Automated Merge Blockers:** Any failure in Stages 1–4 blocks PR merge.
- **Human & Role Approvals:**
  - Independent Testing & Quality Engineer verification for feature/release PRs.
  - Architecture Engineer approval for schema migrations, adapter changes, or ADRs.
  - **Human Lead explicit approval** required for production deployments, new external credentials, or branch protection overrides.

---

## 3. Pending Implementation Checklist (Stack-Dependent Automation)

Do **not** implement the items below until `ADR-0002` (Stack), `ADR-0003` (DB/Containers), `ADR-0004` (Layout/Package Managers), and `ADR-0007` (CI/Hosting) move to `Accepted`:

- [ ] **ADR-0002 Accepted:** Select concrete linter, formatter, and typechecker configs (e.g., ESLint + Prettier + `tsc --noEmit` for TS; Ruff + Mypy/Pyright for Python).
- [ ] **ADR-0002 Accepted:** Configure unit/API/E2E test runners (e.g., Vitest, Pytest, Playwright + `@axe-core/playwright`).
- [ ] **ADR-0002 Accepted:** Configure SAST & SCA tooling (e.g., Semgrep/CodeQL, `npm/pnpm audit`, `pip-audit`/Trivy, Gitleaks/TruffleHog).
- [ ] **ADR-0003 Accepted:** Finalize local/CI PostgreSQL & object storage service definitions (Docker Compose or managed test DB).
- [ ] **ADR-0004 Accepted:** Add `.github/workflows/ci.yml` (or chosen CI provider) wired to exact `pnpm`/`uv` lockfile caching and scripts.
- [ ] **ADR-0007 Accepted:** Connect GitHub remote, enable branch protection rules on `main`, and configure preview/production secrets in CI environment vault.
- [ ] **Optional (`ADR-0008`):** Decide whether to install `rtk` locally or Marketplace plugins (`Context7`, `Chrome DevTools`, SAST plugins).
