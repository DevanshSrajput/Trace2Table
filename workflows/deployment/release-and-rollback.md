# Release, Monitoring & Rollback Workflow

> **Owner:** DevOps & Deployment Engineer | **Approver:** Human Lead (for Production)

---

## 1. Pre-Release Validation Checklist
1. Confirm all CI stages (lint, typecheck, unit, integration, E2E, WCAG 2.2 AA, SAST/SCA, secret scan) passed on the exact release commit.
2. Confirm database migrations are backward-compatible or have a tested recovery backup.
3. Verify environment variables in target environment (`.env` / platform vault) — **zero** live Shopify/WhatsApp credentials in prototype/demo deployments.
4. Confirm Testing & Quality Engineer sign-off.
5. Obtain explicit Human Lead approval for production promotion.

## 2. Deployment & Smoke Verification
1. Apply database migrations prior to routing live traffic to new application code.
2. Deploy application build over HTTPS.
3. Execute post-deploy smoke checks (`standards/production-readiness/delivery-and-deployment.md` §2):
   - Health endpoint `200 OK`
   - `/q/DEMO-QR-TOOR-001` loads cleanly at `360px`
   - Report opens/downloads without consent
   - Demo notice visible; zero 5xx or console errors

## 3. Production Monitoring Baseline
- Track uptime/health probe status, HTTP 4xx/5xx rates, p95 endpoint latency, and structured PII-free error logs.
- Alert on sustained 5xx errors, DB connection failures, or broken report storage access.

## 4. Rollback & Demo Recovery Strategy
- **Code Rollback:** Revert deployment to previous known-good immutable build/release tag immediately if smoke tests fail or Sev-1 occurs.
- **Database Rollback:** Restore pre-release snapshot or execute verified corrective migration (never drop data blindly — follow `accidental-data-loss-prevention`).
- **Demo Reset (Prototype):** Run the documented deterministic seed/reset script to restore the 3 synthetic products, batches, QRs, and reports prior to live CEO demos.
- **Post-Incident:** Record root cause, timeline, and preventive action in `MEMORIES.md` and `DECISIONS.md`.
