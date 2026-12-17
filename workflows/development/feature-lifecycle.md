# Feature Lifecycle Workflow

> **Primary Coordinator:** Planning & Architecture Engineer | **Consulted:** Design, Development, Testing, DevOps

---

## Stage 1: Intake & Requirement Analysis
1. Identify target PRD item (`P0`, `P1`, `P2`) and confirm it is not in `Out of Scope` (`Initial_Docs/PRD.md`).
2. Check domain guardrails:
   - Does this affect lab report access? (Must remain consent-free.)
   - Does it touch WhatsApp/consent? (Unchecked by default, purpose-specific.)
   - Does it touch analytics? (Zero PII in `properties`.)
3. Document any open discovery ambiguity in `MEMORIES.md`.

## Stage 2: Exploration & ADR Check
1. Inspect `DECISIONS.md` to ensure governing stack/integration ADRs are `Accepted`.
2. Research official documentation in `references/` before introducing patterns or packages.
3. If architectural boundaries or dependencies change, author a `Proposed` ADR and obtain Human Lead approval before coding.

## Stage 3: Design & Contract Specification (Parallelizable)
- **Design Engineer:** Produces mobile-first (`360px`) layout, contrast-checked tokens, motion rules, copy voice, and loading/empty/error states.
- **Architecture Engineer:** Produces API route contract, validation schemas, DB migration notes, and adapter boundaries.

## Stage 4: Implementation (Development Engineer)
1. Create a short-lived topic branch from `main`.
2. Build vertical slice cleanly under SOLID + Ponytail/YAGNI discipline.
3. Add unit and integration tests covering happy path, boundary cases, and error states.
4. Run local checks (lint, format, types, tests, `scripts/check-secrets.ps1`).

## Stage 5: Independent Verification & Merge
1. Hand off to **Testing & Quality Engineer** (`workflows/testing/qa-and-quality-gates.md`).
2. Resolve any `FAIL` findings cleanly and re-verify.
3. Merge via PR after CI pass and required review sign-off.
