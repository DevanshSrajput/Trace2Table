# Coding Conventions (Technology-Agnostic Baseline)

> **Pillar:** S (Software Engineering Standards)  
> **Note:** Language-specific lint/format rules (e.g., ESLint/Prettier, Ruff/Mypy) will be added to `.config/` once `ADR-0002` is ratified.

---

## 1. Naming Conventions

| Artifact | Convention | Examples |
|---|---|---|
| Documentation, workflows, config files | `kebab-case` (except root governance `UPPERCASE.md`) | `wcag-2.2-aa.md`, `ci-cd-strategy.md` |
| URL routes & API paths | `kebab-case`, plural nouns for collections | `/api/v1/qr/{code}`, `/api/v1/demo/reorders` |
| Event names (taxonomy) | `snake_case`, past-tense or action-noun | `qr_landing_viewed`, `report_opened`, `consent_granted` |
| Database tables & columns | `snake_case`, plural tables, singular FKs | `lab_reports`, `batch_id`, `created_at` |
| Domain identifiers | Clear, full words; avoid cryptic abbreviations | `batch_code` (not `b_cd`), `consent_version` |
| Boolean flags | `is_`, `has_`, `can_`, `should_` prefix | `is_demo`, `is_illustrative`, `has_report` |
| Constants / Enums | `UPPER_SNAKE_CASE` (or language-idiomatic Enum) | `MAX_REPORT_BYTES`, `DEFAULT_CURRENCY` |

---

## 2. File & Module Organization

- Group by **domain capability / architectural layer**, not dumping all files into generic `utils/` or `helpers/` folders.
- Keep configuration parsing in one typed module that validates required environment variables at startup and fails fast on missing critical values.
- Keep `.editorconfig` settings authoritative: UTF-8, LF line endings (CRLF only for Windows `.ps1`/`.bat`/`.cmd`), 2-space indent default (4-space for Python), trailing newline.

---

## 3. Error Handling & Logging Standards

- **No Silent Failures:** Never catch exceptions with empty blocks or generic pass-throughs.
- **Boundary Translation:** Catch low-level infrastructure/DB/HTTP errors at adapter or service boundaries and map them to structured domain errors (e.g., RFC 9457 Problem Details style JSON on HTTP APIs).
- **Safe User Messages:** Public error responses must never expose stack traces, SQL queries, file paths, or internal credentials.
- **Structured Logs:** Emit machine-parseable logs containing `timestamp`, `level`, `event`, `request_id`/`correlation_id`, and `is_demo` context.
- **Zero PII in Logs:** Never log phone numbers, emails, raw tokens, authorization headers, or uploaded document contents.

---

## 4. Documentation & Comments

- Write docstrings on public classes, functions, API handlers, and scripts describing purpose, parameters, return values, and failure modes.
- Comment **non-obvious invariants** (e.g., *"Report access must never require consent per PRD §6"*), not obvious syntax.
- Preserve existing documentation unless a change updates the documented behavior—in which case update the docs in the same PR.
