# Git & Pull Request Workflow

> **Applies To:** All contributors and agents.

---

## 1. Branching Strategy (Trunk-Based / Short-Lived Topic Branches)

- **`main`:** Always releasable, protected branch. Direct commits are prohibited once remote hosting is active (exception: greenfield initialization prior to remote setup).
- **Topic Branches:** Branch from `main` and merge back via Pull Request:
  - `feat/<short-kebab-topic>` — New capability or PRD requirement
  - `fix/<short-kebab-topic>` — Bug fix with regression test
  - `docs/<short-kebab-topic>` — Documentation, standards, ADRs
  - `chore/<short-kebab-topic>` — Tooling, CI, config, dependency updates
  - `refactor/<short-kebab-topic>` — Behavior-preserving structural improvement
  - `test/<short-kebab-topic>` — Standalone test coverage additions

---

## 2. Commit Standard (Conventional Commits)

Format: `<type>(<optional-scope>): <imperative summary>`

Examples:
- `feat(qr): resolve active batch code and serve report cta`
- `fix(consent): ensure report download bypasses marketing opt-in`
- `docs(adr): ratify application stack in ADR-0002`
- `ci(security): add secret scanning and dependency audit stage`

Keep commits atomic, logical, and free of `.env` or generated build artifacts.

---

## 3. Pull Request Checklist

Every PR must state:
1. **What & Why:** Requirement/ADR reference and concise summary.
2. **Domain Guardrail Check:** Demo labels intact, zero PII in analytics/logs, report access consent-independent.
3. **Verification Evidence:** Exact commands run (`lint`, `typecheck`, `test`, `check-secrets`) and observed results.
4. **Two-Lens Review:**
   - Architecture/Testing correctness, security, and WCAG 2.2 AA review.
   - Simplicity/YAGNI check (`ponytail-review`).

---

## 4. Recommended Remote Branch Protection Rules (For GitHub Setup)

Once remote GitHub repository is connected (`ADR-0007`):
- Require pull request before merging to `main` (at least 1 independent approval).
- Dismiss stale PR approvals when new commits are pushed.
- Require status checks to pass before merging (lint, typecheck, unit/API tests, E2E smoke, secret scan, SAST/SCA).
- Require conversation resolution before merging.
- Disallow force pushes and branch deletions on `main`.
