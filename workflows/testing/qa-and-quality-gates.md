# QA & Technology-Neutral Quality Gate Workflow

> **Owner:** Testing & Quality Engineer (Independent Gatekeeper)  
> **Rule:** Never report an unexecuted or skipped test suite as passing.

---

## 1. Technology-Neutral Automated Quality Check Strategy

Because application languages and frameworks are pending ratification (`ADR-0002`), Trace2Table defines the **required check categories** below, ready to bind to concrete tools once the stack is chosen:

| Check Category | Purpose | Required Trigger |
|---|---|---|
| **Code Linting** | Catch anti-patterns, unused code, complexity, security lint rules | Pre-commit / Local + PR CI |
| **Code Formatting** | Enforce deterministic formatting (`.editorconfig` + language formatter) | Pre-commit / Local + PR CI |
| **Static Type Checking** | Strict static verification across API schemas, UI props, and services | Local + PR CI |
| **Static Analysis & Simplicity** | Complexity review + `ponytail-review` to prevent over-engineering | PR Review |
| **Secret Detection** | Prevent committed keys/tokens (`scripts/check-secrets.ps1` + CI scanner) | Local + PR CI |
| **SAST** | Static Application Security Testing for injection, XSS, unsafe deserialization | PR CI + Main |
| **SCA / Dependency Vulnerability Scan** | Detect CVEs and disallowed licenses in lockfiles | PR CI + Scheduled |
| **Unit Testing** | Pure domain logic, validation, state reducers, error mapping | Local + PR CI |
| **Integration / Contract Testing** | API endpoints, DB migrations/constraints, adapter substitution, PII rejection | PR CI |
| **End-to-End (E2E) Testing** | Full browser path (`QR -> report -> optional consent -> simulated reorder -> dashboard`) | PR CI / Pre-Release |
| **Accessibility Testing** | Automated WCAG 2.2 AA rules + keyboard + `360px` viewport + reduced motion | PR CI / Pre-Release |

---

## 2. Independent Verification Procedure

1. **Clean Check:** Pull target branch/diff and verify `scripts/validate-environment.ps1` and `scripts/check-secrets.ps1` pass.
2. **Run Automated Suites:** Execute configured unit, integration, contract, and E2E suites directly after the latest commit.
3. **Trace2Table Domain Verification:**
   - Valid QR resolves product + batch; invalid/retired QR shows safe recovery UI.
   - Report opens/downloads **without** granting marketing consent.
   - WhatsApp consent checkbox starts **unchecked**; withdrawal updates state.
   - Simulated reorder/subscription collects **zero** payment details and displays demo confirmation notice.
   - Analytics dashboard updates from real recorded events without PII in event properties.
4. **Accessibility & Mobile Verification (`360px`):**
   - Complete journey via keyboard alone (`Tab`, `Enter`, `Space`, `Escape`).
   - Verify visible focus rings, `>= 24x24px` (44px target) touch controls, contrast, and `prefers-reduced-motion: reduce`.
5. **Emit QA Gate Verdict:** Report `PASS` or `FAIL` with exact commands run, observed pass/fail counts, and defect reproduction steps.
