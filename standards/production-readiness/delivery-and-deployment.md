# D — Delivery & Deployment Readiness Standard

> **Pillar:** D (Delivery & Deployment)

---

## 1. Quality Gates Before Any Demo or Release

No feature, sprint milestone, or release is considered complete until all applicable gates pass under independent verification by the **Testing & Quality Engineer**:

| Gate | Requirement | Blocking? |
|---|---|---|
| **Code & Static Quality** | Lint, format, strict typecheck, `ponytail-review` simplicity pass | Yes |
| **Automated Tests** | Unit, API/integration, and critical-path E2E tests pass with zero skipped assertions | Yes |
| **Security & Privacy** | Secret scan clean; SAST/SCA no Critical/High CVEs; zero PII in analytics/logs; admin auth verified where applicable | Yes |
| **Accessibility** | WCAG 2.2 AA automated + manual keyboard/`360px`/reduced-motion verification | Yes |
| **Domain Guardrails** | Report independent of consent; unchecked opt-in; zero fabricated lab claims; visible demo/illustrative notices | Yes |
| **Performance** | Mobile-first QR landing bundle lean; images optimized; zero layout shift/console errors on core path | Yes |

---

## 2. Deployment & Release Verification

- **Preview / Staging Deployments:** Deployed automatically or via approved workflow from verified `main`/PR builds over HTTPS.
- **Production Deployments:** Require explicit human approval, completed discovery/legal/security checklist (`TRD.md` §9), and verified rollback plan.
- **Post-Deployment Smoke Checklist:**
  1. Health endpoint responds `200 OK`.
  2. Known synthetic QR route (`/q/DEMO-QR-TOOR-001`) loads cleanly on mobile viewport (`360px`).
  3. Illustrative PDF report opens and downloads without requiring consent.
  4. Invalid QR route shows friendly error state (not 500).
  5. Optional opt-in and simulated reorder emit events reflected in admin dashboard.
  6. Zero browser console errors and zero server 5xx errors during smoke run.

---

## 3. Rollback Criteria

Trigger immediate rollback if post-deploy smoke checks fail, `5xx` error rate spikes, report access breaks, consent logic regresses, or unintended PII/live integration calls occur.

---

## 4. Measurable Acceptance Criteria (`SOLID-D`)

1. **`SOLID-D3`:** 100% of post-deploy smoke checks pass on target preview/production URL with zero console/5xx errors.
2. **`SOLID-D4`:** Rollback procedure is documented, tested on preview/staging, and executable within 5 minutes.
