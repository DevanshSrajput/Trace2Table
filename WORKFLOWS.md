# WORKFLOWS.md — Standardized Engineering Workflows

> **Framework:** SOLID OS | **Coordinator:** Planning & Architecture Engineer | **Detailed Runbooks:** [`workflows/`](./workflows/)

This document defines the standardized end-to-end engineering lifecycle for Trace2Table. Detailed operational checklists live in [`workflows/`](./workflows/).

---

## Lifecycle Overview

```text
[1. Requirement Analysis]
        │
        ▼
[2. Research & Technical Exploration]
        │
        ▼
[3. Feature Planning & ADR Gate] ──(Human Approval for Stack/Scope/Security)──┐
        │                                                                      │
        ▼                                                                      ▼
[4. Architecture & UX Design] ◄────────────────────────────────────────────────┘
        │  (Architecture Engineer + Design Engineer)
        ▼
[5. Development & Implementation]
        │  (Development Engineer + Ponytail/SOLID OS Standards)
        ▼
[6. Independent Testing & QA Gate] ◄──(Debugging & Triage Loop on Failure)
        │  (Testing & Quality Engineer)
        ▼
[7. Code Review & Git PR Merge]
        │
        ▼
[8. CI/CD, Deployment & Verification]
        │  (DevOps & Deployment Engineer)
        ▼
[9. Production Monitoring, Maintenance & Rollback]
```

---

## 1. Requirement Analysis
- **Owner:** Planning & Architecture Engineer (with Design Engineer for UX impact).
- **Process:**
  1. Review [`MEMORIES.md`](./MEMORIES.md), [`DECISIONS.md`](./DECISIONS.md), and `Initial_Docs/PRD.md`.
  2. Classify requirements (`P0` demo-critical, `P1` optional, `P2` production/future, or `Out of Scope`).
  3. Verify non-negotiable domain constraints (no consent-gated reports, no fabricated lab claims, synthetic data labels).
  4. Identify ambiguities or discovery blockers; record open questions in `MEMORIES.md` before designing.
- **Exit Criteria:** Clear acceptance criteria, priority tag, and zero unacknowledged compliance/privacy conflicts.

## 2. Research & Technical Exploration
- **Owner:** Planning & Architecture Engineer (delegating to `research` subagent or `Design Engineer` as needed).
- **Process:**
  1. Check [`references/`](./references/) first for verified official documentation.
  2. Verify environment capabilities (available runtimes, MCP tools, browser tools) before proposing solutions.
  3. Capture verified findings in [`MEMORIES.md`](./MEMORIES.md) under *Verified Facts* or *Technical Discoveries* with dates.
  4. Never promote vendor claims or unverified snippets into architecture without checking primary sources.

## 3. Feature Planning
- **Owner:** Planning & Architecture Engineer.
- **Runbook:** [`workflows/development/feature-lifecycle.md`](./workflows/development/feature-lifecycle.md)
- **Process:**
  1. Decompose feature into small, independently testable vertical slices.
  2. Map file/module ownership across Design, Development, Testing, and DevOps agents.
  3. Identify parallelizable tasks vs. sequential dependencies.
  4. Confirm any new library, schema change, or scope expansion via an ADR in [`DECISIONS.md`](./DECISIONS.md) and obtain human approval when required.

## 4. Architecture & UX Design
- **Owners:** Planning & Architecture Engineer (system/API/data) + Design Engineer (UI/UX/WCAG 2.2 AA).
- **Process:**
  1. Define domain contracts, adapter boundaries, data invariants, and failure states before coding.
  2. Design mobile-first (`360px` baseline) user flows, copy voice, motion limits (`prefers-reduced-motion`), and WCAG 2.2 AA semantics.
  3. Record structural choices and trade-offs as ADRs in [`DECISIONS.md`](./DECISIONS.md).
  4. Apply Ponytail/YAGNI review: reject speculative infrastructure (e.g., Redis/queues/vector DBs without proven need).

## 5. Development & Implementation
- **Owner:** Development Engineer.
- **Process:**
  1. Branch from `main` using standardized branch naming ([`workflows/development/git-and-pr-workflow.md`](./workflows/development/git-and-pr-workflow.md)).
  2. Implement incrementally following `AGENTS.md` and `standards/engineering/`.
  3. Keep external integrations behind adapter interfaces (`Demo*Adapter` first).
  4. Write unit and integration tests alongside implementation; handle loading, empty, invalid, and error states explicitly.
  5. Run local linters, formatters, type checks, and secret scans before requesting QA.

## 6. Testing & Quality Assurance
- **Owner:** Testing & Quality Engineer (independent verification).
- **Runbook:** [`workflows/testing/qa-and-quality-gates.md`](./workflows/testing/qa-and-quality-gates.md)
- **Process:**
  1. Independently execute unit, integration, contract, and E2E test suites.
  2. Verify static analysis, SAST/dependency checks, and zero leaked secrets.
  3. Audit UI at `360px`, `768px`, and `>=1024px` viewports for WCAG 2.2 AA compliance (keyboard navigation, contrast, focus, reduced motion) and domain rules (demo labels, consent independence).
  4. Issue an explicit `PASS` or `FAIL` report with exact observed command/test evidence.

## 7. Debugging & Troubleshooting
- **Owner:** Development Engineer / DevOps Engineer (triaged with Testing & Quality Engineer).
- **Runbook:** [`workflows/debugging/debugging-and-triage.md`](./workflows/debugging/debugging-and-triage.md)
- **Process:**
  1. Reproduce deterministically with minimal test case or captured request/console trace.
  2. Isolate root cause (UI state, API contract, schema/migration, adapter, or environment).
  3. Fix root cause (not symptom), add a regression test that fails without the fix, and re-run independent QA.
  4. Record non-obvious root causes in [`MEMORIES.md`](./MEMORIES.md).

## 8. Code Reviews & Git Workflows
- **Runbook:** [`workflows/development/git-and-pr-workflow.md`](./workflows/development/git-and-pr-workflow.md)
- **Process:**
  1. Conventional Commit messages and small, focused PRs.
  2. Two-lens review: **Correctness/Security/A11y** (Testing/Architecture) + **Simplicity/YAGNI** (`ponytail-review`).
  3. Automated checks + Testing & Quality Engineer sign-off + human approval for protected merges.

## 9. CI/CD, Deployment & Verification
- **Owner:** DevOps & Deployment Engineer.
- **Runbooks:** [`workflows/deployment/ci-cd-strategy.md`](./workflows/deployment/ci-cd-strategy.md), [`workflows/deployment/release-and-rollback.md`](./workflows/deployment/release-and-rollback.md)
- **Process:**
  1. CI pipeline validates lint, types, tests, build, security/SAST, and secret scans on every PR.
  2. Preview/staging deployments require passing CI; production deployments require explicit human approval.
  3. Run post-deploy smoke verification (health check, critical QR/report path, zero console/5xx errors, demo notices intact).

## 10. Production Monitoring, Maintenance & Rollback
- **Owner:** DevOps & Deployment Engineer (with Architecture & Development Engineers for incident RCA).
- **Process:**
  1. Monitor health endpoints, 4xx/5xx error rates, latency, and PII-free structured logs.
  2. Enforce scheduled dependency/vulnerability updates and backup/restore drills before production launch.
  3. On deployment regression or severity-1 defect: execute documented rollback immediately, verify recovery, and log incident findings in `MEMORIES.md` / `DECISIONS.md`.
