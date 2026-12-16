# S — Software Engineering Standards (SOLID OS)

> **Pillar:** S (Software Engineering Standards) | **Scope:** All application, tooling, and automation code.

---

## 1. Core Design Philosophy

Trace2Table combines **SOLID modular design** with **Ponytail/YAGNI minimalism**:
- Build the simplest architecture that cleanly satisfies verified requirements (`P0` first).
- Do not add speculative infrastructure (message queues, caches, vector databases, microservices) without a documented bottleneck or ADR.
- Prefer standard library primitives and well-tested platform features over custom wrappers.

---

## 2. SOLID Principles Applied to Trace2Table

1. **Single Responsibility Principle (SRP)**
   - Separate HTTP/UI transport handlers, domain services (QR resolution, consent capture, event recording), persistence repositories, and external adapters.
   - Keep functions short, cohesive, and single-purpose with shallow nesting and early returns.
2. **Open/Closed Principle (OCP)**
   - Add new commerce providers, messaging channels, or storage backends by implementing adapter interfaces rather than branching inside core services.
3. **Liskov Substitution Principle (LSP)**
   - `DemoCommerceAdapter` / `DemoMessagingAdapter` and future live adapters must share identical input schemas, return shapes, and error contracts (with explicit `is_simulated` flags where relevant).
4. **Interface Segregation Principle (ISP)**
   - Expose focused endpoints, narrow DTOs/schemas, and minimal UI component props. Never pass raw database models directly to UI views.
5. **Dependency Inversion Principle (DIP)**
   - Domain services depend on abstract ports/protocols, never concrete third-party HTTP clients or ORM query details.

---

## 3. Clean Code, Modularity & Reusability

- **DRY Without Premature Coupling:** Extract shared logic only when two+ real call sites share the same invariant (Rule of Three for abstractions; immediate extraction for security/validation invariants).
- **Explicit State Handling:** Every async data view and API workflow must define `loading`, `success`, `empty`, `invalid/not-found`, and `error` states.
- **Deterministic Critical Paths:** QR resolution, batch lookup, report delivery, consent recording, and analytics ingestion must be 100% deterministic and never depend on LLM inference.
- **Immutability by Default:** Prefer immutable value objects/schemas across boundaries; isolate state mutations to persistence or explicit state reducers.

---

## 4. Measurable Acceptance Criteria (`SOLID-S`)

1. **`SOLID-S1` (Static Cleanliness):** Linter, formatter, and strict type-checker pass with **0 errors** and **0 suppressed security/type rules** unless justified with an inline comment.
2. **`SOLID-S2` (Modularity & Coupling):** Domain logic contains **0 direct imports** of vendor SDKs (Shopify, WhatsApp Cloud API, S3 SDK) outside `adapters/`.
3. **`SOLID-S3` (Simplicity & Size):** Functions/components remain concise; no dead code, unused dependencies, or unreferenced feature flags reach `main`.
4. **`SOLID-S4` (Contract Clarity):** 100% of public API routes, domain services, and adapter methods have typed inputs/outputs and docstrings.
