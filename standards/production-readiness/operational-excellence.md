# O — Operational Excellence Standard

> **Pillar:** O (Operational Excellence) | **Reference:** Twelve-Factor App Methodology

---

## 1. Reproducible Environments

- **Single-Command Setup:** Once `ADR-0002` and `ADR-0003` are resolved, the repository must provide documented bootstrap, seed, test, and run commands (and `.env.example` with safe non-secret defaults).
- **Deterministic Seed & Demo Reset:** Prototype environments must provide an idempotent seed command and a non-destructive demo reset workflow (`IMPLEMENTATION_PLAN.md` §8) so CEO demos can always recover to a known state.
- **No Machine-Specific Magic:** Do not rely on undocumented global packages or manual local DB edits.

---

## 2. Automated Workflows & CI/CD Readiness

- Every quality check that runs in CI must have an equivalent local command in `scripts/` or project task runner so developers and agents catch issues before pushing.
- CI must run automatically on pull requests to `main` and block merges on failure.

---

## 3. Observability, Logging & Health Checks

- **Health Endpoint:** Backend services must expose a lightweight readiness/liveness endpoint verifying process health and critical dependency connectivity (DB).
- **Structured Logs:** JSON-formatted logs in deployed/CI environments with request correlation IDs, HTTP status, latency, and error codes—with strict PII scrubbing.
- **Event Auditability:** Analytics events (`qr_landing_viewed`, `report_opened`, `consent_granted`, `demo_reorder_created`, etc.) must validate against the canonical event taxonomy (`TRD.md` §6) so funnel counts remain trustworthy.

---

## 4. Failure Recovery & Resilience

- **Graceful Degradation:**
  - Invalid/paused/retired QR codes display a calm, helpful recovery state (never a raw 500 crash).
  - Missing/unavailable lab reports display clear status (`under_review` / `unavailable`) without fabricating findings.
  - Failure of optional features (e.g., scripted chat or analytics write latency) must never block primary report viewing.
- **Backup & Recovery (Pre-Production Gate):** Automated DB backup & restore verification required before any production pilot data is stored.

---

## 5. Measurable Acceptance Criteria (`SOLID-O`)

1. **`SOLID-O1`:** Fresh environment setup + database migration + synthetic seed completes cleanly with zero manual patching.
2. **`SOLID-O2`:** Health check endpoint returns `200 OK` when healthy and `503` when DB dependency fails; logs contain zero PII.
3. **`SOLID-O3`:** Demo reset restores the 3 synthetic products/batches/QRs/reports deterministically in < 30 seconds.
