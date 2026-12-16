# Architecture, Lifecycle & Integration Standards

> **Pillars:** L (Lifecycle Management) & I (Integration & Interoperability)

---

## 1. Architectural Direction (Technology-Agnostic Baseline)

1. **Modular Monolith First:** Start with a cohesive modular architecture with strict internal boundaries before introducing distributed services (`TRD.md` §1).
2. **Hexagonal Adapter Boundaries (Ports & Adapters):**
   - Core domain logic defines explicit interfaces for external capabilities:
     - `CommerceAdapter` (demo vs. future Shopify/OMS)
     - `MessagingAdapter` (demo vs. future WhatsApp Business Platform)
     - `ReportStorageAdapter` (local/demo assets vs. S3-compatible object storage)
   - Demo adapters must be the default unless explicit credentials, feature flags, and approvals are active.
3. **Single Source of Truth for Data:**
   - Relational schema changes must be versioned via forward-only migrations (with tested rollback/down strategy where safe).
   - Analytics metrics derive from recorded `analytics_events` (or clearly labelled seeded demo data)—never hardcoded UI numbers.

---

## 2. Lifecycle Management (`SOLID-L`)

- **Requirement Traceability:** Every unit of work maps to a requirement ID (`PRD` P0/P1/P2) or technical task and links to any governing ADR in `DECISIONS.md`.
- **ADR Discipline:** Any change affecting system boundaries, stack/framework choice, database schema philosophy, auth, or external integrations requires an ADR update **before** implementation.
- **Scope Lock & Iteration:** Deliver P0 end-to-end journey reliably before starting P1 enhancements. Out-of-scope items (real payments, ERP, bulk messaging) are strictly blocked unless re-scoped via ADR.

---

## 3. Integration & Interoperability Standards (`SOLID-I`)

### API Contract Standards
- Prefix versioned HTTP APIs (e.g., `/api/v1`) and maintain machine-readable schema documentation (e.g., OpenAPI 3.1).
- Use consistent error envelopes (e.g., RFC 9457 `Problem Details`: `type`, `title`, `status`, `detail`, `instance`).
- Explicitly tag simulated endpoints/responses (e.g., `demo: true`, `status: "simulated"`).

### MCP & Tool Integration Standards
- Treat MCP servers and external CLI tools as untrusted network/IO boundaries: verify availability, check authentication (`list_plugin_accounts`), and never fabricate capabilities.
- Keep project MCP definitions explicit and documented in `.config/mcp-integration-plan.md` (or Antigravity plugin/global config as supported).

### Agent Interoperability
- Five specialized agents collaborate via structured handoff packets, `MEMORIES.md` facts, and `DECISIONS.md` ADRs (see [`../../agents/README.md`](../../agents/README.md)).

---

## 4. Measurable Acceptance Criteria (`SOLID-L` & `SOLID-I`)

1. **`SOLID-L1`:** 100% of architectural/stack/integration choices reflected in `DECISIONS.md` with clear status (`Accepted` vs `Pending`).
2. **`SOLID-I1`:** External services isolated behind documented adapter interfaces with contract tests covering both demo and error/timeout modes.
3. **`SOLID-I2`:** Versioned API schema validates cleanly with zero undocumented endpoints or unvalidated payloads.
