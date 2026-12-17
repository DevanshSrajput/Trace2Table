---
name: quality-gate-audit
description: >-
  Use this skill to run Trace2Table's repository validation, secret check, and SOLID OS
  readiness audit before committing changes or certifying a milestone.
---

# Trace2Table Quality Gate Audit

## Steps

1. **Run Environment & Foundation Validation:**
   Execute `powershell -ExecutionPolicy Bypass -File ./scripts/validate-environment.ps1` and inspect every reported check.

2. **Run Workspace Secret Scan:**
   Execute `powershell -ExecutionPolicy Bypass -File ./scripts/check-secrets.ps1` to confirm zero accidental credentials or `.env` files exist in the repository.

3. **Check Stack-Specific Gates (When Stack Is Ratified):**
   Consult `.config/quality-gates.template.yaml` and `workflows/testing/qa-and-quality-gates.md` to run configured lint, typecheck, unit, integration, E2E, SAST/SCA, and WCAG 2.2 AA accessibility checks.

4. **Verify Honesty & Evidence Rules:**
   - Only report checks as passing if you executed them after the final edit and observed all assertions pass.
   - Explicitly distinguish verified passes from pending stack-dependent gates.
