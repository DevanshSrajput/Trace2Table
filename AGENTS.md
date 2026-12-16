# AGENTS.md — Trace2Table Engineering Constitution

> **Status:** Greenfield Foundation Active | **Framework:** SOLID OS | **Scope:** Repository-Wide  
> **Note:** Keep this root file concise and technology-agnostic (under 24 KB so Antigravity loads it in full). Deep standards live in `standards/`, workflows in `workflows/`, and role specs in `agents/`.

---

## 1. Mission & Non-Negotiable Project Guardrails

Trace2Table is a post-purchase QR experience that preserves immediate access to batch information and illustrative/authorized lab reports while offering optional product discovery, WhatsApp engagement, and reorder/subscription journeys.

### Core Domain Rules (From `Initial_Docs/`)
1. **Trust Before Conversion:** Lab report access is the primary CTA and **must never** depend on marketing consent.
2. **Explicit, Unchecked Consent:** Any WhatsApp/messaging opt-in must be purpose-specific, unchecked by default, and honor withdrawal.
3. **No Fabricated Claims:** Never fabricate lab findings, accreditation marks, certification seals, pass/fail outcomes, health claims, or live metrics.
4. **Clear Demo vs. Production Boundary:** Unless live credentials and written approval exist, use synthetic data, clearly label simulated checkout/chat/reports, and collect **zero** payment details.
5. **Preserve Initial Documentation:** Never delete or silently alter files in `Initial_Docs/`.
6. **Stack Neutrality Until Confirmed:** Do not assume, install, or lock application frameworks before formal architectural confirmation in `DECISIONS.md`.

---

## 2. Engineering Principles & SOLID OS

All work adheres to **SOLID OS** ([`standards/README.md`](./standards/README.md)):
- **S — Software Engineering Standards:** Clean, modular, single-responsibility design; explicit boundaries; YAGNI/Ponytail discipline (simplest working solution, standard library before custom wrappers, zero speculative abstractions).
- **O — Operational Excellence:** Reproducible environments, structured logging, health checks, deterministic behavior on critical paths, graceful degradation.
- **L — Lifecycle Management:** Traceable requirements → ADR → implementation → independent QA → release; sync `MEMORIES.md` and `DECISIONS.md` as work evolves.
- **I — Integration & Interoperability:** External commerce/messaging systems sit behind explicit adapter interfaces (`CommerceAdapter`, `MessagingAdapter` patterns); versioned contracts; strict PII boundaries.
- **D — Delivery & Deployment:** Automated quality gates, OWASP-aligned security, WCAG 2.2 AA accessibility, rollback-ready deployments.

### SOLID Principles (Technology-Agnostic)
1. **Single Responsibility (SRP):** Each module, service, component, or script owns one cohesive concern.
2. **Open/Closed (OCP):** Extend via adapters, schemas, and composition rather than editing stable core flows.
3. **Liskov Substitution (LSP):** Demo and production adapters must honor identical contracts, error semantics, and invariants.
4. **Interface Segregation (ISP):** Keep API payloads, component props, and adapter interfaces minimal and caller-focused.
5. **Dependency Inversion (DIP):** Core domain logic depends on abstractions (ports/interfaces), not concrete vendors, transport libraries, or databases.

---

## 3. Coding, Naming & Organization Standards

- **Clarity Over Cleverness:** Prefer small, readable functions with shallow nesting and early returns. Never duplicate non-trivial logic across modules.
- **Naming Conventions:**
  - Files/directories: consistent casing per layer (`kebab-case` for docs/configs/routes, `snake_case` or `PascalCase`/`camelCase` per ratified language convention in `standards/engineering/coding-conventions.md`).
  - Identifiers: descriptive domain nouns and verb-noun functions (`resolveQrCode`, `recordConsentEvent`); avoid cryptic abbreviations (`tmp`, `mgr`, `data2`).
  - Booleans: prefix with `is_`, `has_`, `can_`, `should_` (or language idiom).
- **Code Organization:** Separate transport/UI, domain/business logic, persistence/adapters, and configuration. Keep side effects at system boundaries.
- **Documentation Conventions:**
  - Every new public module/class/function requires a concise docstring explaining contract and intent.
  - Comments explain **why** (invariants, edge cases, regulatory constraints), never **what**.
  - Update `README.md`, `MEMORIES.md`, or `DECISIONS.md` whenever behavior, constraints, or architecture change.

---

## 4. Security, Privacy & AI Boundaries

- **Secrets:** Never commit `.env`, API keys, tokens, or credentials. Keep private secrets strictly server-side (never exposed to client bundles).
- **Least Privilege & Input Validation:** Validate all external inputs (QR codes, uploads, event payloads, query params) at boundaries with strict allowlists and size/type limits.
- **PII Protection:** Never store phone numbers, emails, tokens, or raw report contents in analytics event `properties` or application logs.
- **AI Boundaries (If Enabled):** Core QR/batch/report flows must work deterministically without AI. Any assistant must ground in approved records only and never invent lab facts or trigger unconfirmed external side effects.

---

## 5. Performance & Accessibility

- **Mobile-First Performance:** QR journeys begin on mobile phones; keep initial landing payload lean, optimize media, and provide explicit loading, empty, and error states.
- **Accessibility Baseline:** Target **WCAG 2.2 Level AA** for all user-facing flows — semantic structure, visible keyboard focus, >= 4.5:1 text contrast (3:1 large text/UI), adequate touch targets, non-color-only state cues, and `prefers-reduced-motion` support ([`standards/accessibility/wcag-2.2-aa.md`](./standards/accessibility/wcag-2.2-aa.md)).

---

## 6. Error Handling & Logging

- **Fail Loudly & Safely:** Never swallow errors silently. Return actionable, sanitized error responses to users without leaking stack traces, SQL, or internal paths.
- **Structured Observability:** Use structured logs with correlation/session context (excluding PII), severity levels, and explicit distinction between simulated demo actions and live integrations.

---

## 7. Git, Versioning & Code Review Practices

- **Branching:** Protected `main` branch; short-lived topic branches (`feat/`, `fix/`, `docs/`, `chore/`, `refactor/`).
- **Commits:** Follow **Conventional Commits** (`feat:`, `fix:`, `docs:`, `chore:`, `refactor:`, `test:`, `ci:`).
- **Pull Requests & Review:**
  - Every change requires clear scope, linked requirement/ADR, and verification evidence.
  - Self-approval is prohibited for production-bound code or architectural changes.
  - **Testing & Quality Engineer** independently validates deliverables before completion.
- **Never rewrite published history** on shared branches or commit unverified code claiming tests passed.

---

## 8. Five-Agent Operating Model & Collaboration Rules

Five specialized agents govern the lifecycle (see [`agents/README.md`](./agents/README.md)):
1. **Planning & Architecture Engineer** (`agents/architecture-engineer/`) — **Primary technical coordinator**, requirements, ADRs, task delegation.
2. **Design Engineer** (`agents/design-engineer/`) — UI/UX, design tokens, mobile-first flows, WCAG 2.2 AA.
3. **Development Engineer** (`agents/development-engineer/`) — Frontend, backend, APIs, adapters, persistence.
4. **Testing & Quality Engineer** (`agents/testing-engineer/`) — Independent QA, unit/integration/E2E, static/security/a11y gates.
5. **DevOps & Deployment Engineer** (`agents/devops-engineer/`) — Environments, CI/CD, observability, release/rollback.

### Collaboration Rules
- **Single Source of Truth:** Check `MEMORIES.md` and `DECISIONS.md` before proposing or modifying design/architecture.
- **No Silent Overwrites:** Never silently overwrite another agent's work or alter ratified ADRs without recording a superseding ADR in `DECISIONS.md`.
- **Independent Verification:** Authors do not self-certify final quality gates; Testing & Quality Engineer verifies independently.
- **Human Approval Checkpoints:** Require explicit human approval before finalizing stack choices, introducing new external dependencies, modifying security/consent rules, or enabling live external integrations/deployments.
- **Verification Discipline:** Never report an unexecuted test, unconfigured tool, or mocked check as a verified pass.
