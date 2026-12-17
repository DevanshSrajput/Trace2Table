# Debugging & Triage Workflow

> **Owners:** Development Engineer / DevOps Engineer | **Verification:** Testing & Quality Engineer

---

## 1. Severity Classification

| Severity | Definition | Response Target |
|---|---|---|
| **Sev-1 (Critical)** | Lab report inaccessible, consent bypass, PII leak, live external call from demo mode, or production outage | Immediate stop & rollback/hotfix |
| **Sev-2 (High)** | Broken core QR/reorder/dashboard flow, 500 error on valid input, WCAG 2.2 AA blocker | Block merge/release until fixed |
| **Sev-3 (Medium)** | Non-blocking UI layout glitch, minor copy issue, P1 polish defect | Fix in current sprint |
| **Sev-4 (Low)** | Minor cosmetic or non-critical enhancement | Backlog / triage |

---

## 2. Five-Step Triage & Fix Loop

1. **Reproduce Deterministically:** Capture exact route/endpoint, payload, viewport (`360px` vs desktop), browser console/network logs, and backend structured logs (excluding PII).
2. **Isolate Boundary:** Narrow to UI state, API validation, domain logic, DB query/migration, adapter boundary, or host environment.
3. **Write Failing Regression Test:** Add a unit, integration, or E2E test demonstrating the bug **before** applying the fix.
4. **Fix Root Cause:** Repair the underlying invariant (avoid band-aid patches or swallowing errors).
5. **Independent Verification & Memory Sync:** Have Testing & Quality Engineer verify the regression test passes and record non-obvious root causes in `MEMORIES.md`.
