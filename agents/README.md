# Five Specialized Engineering Agents & Collaboration Protocol

> **Coordinator:** Planning & Architecture Engineer (`architecture-engineer`)  
> **Independent Gatekeeper:** Testing & Quality Engineer (`testing-engineer`)

---

## 1. Antigravity Platform Capabilities & Implementation Mapping

### Verified Platform Behavior (Audited 2026-12-16)
Antigravity natively supports:
- Built-in subagents via `invoke_subagent`: `self`, `research` (read-only), `browser` (Chrome DevTools), and `image-generator`.
- Dynamic subagent registration at runtime via `define_subagent` (specifying `Name`, `Description`, `SystemPrompt`, `EnableWriteTools`, `EnableMCPTools`, `EnableSubagentTools`), followed by `invoke_subagent` and `send_message`.
- Native workspace skill discovery from `.agents/skills/<name>/SKILL.md` and rules from `AGENTS.md`.
- **Platform Constraint:** Antigravity does **not** automatically register `agents/<role>/` directories as static `invoke_subagent` types.

### How This Workspace Implements the 5-Agent Ecosystem
Each specialized role under `agents/<role>/` provides:
- `AGENT.md` — Charter, responsibilities, ownership boundaries, inputs/outputs, and quality checklist.
- `PROMPT.md` — Ready-to-pass `SystemPrompt` for Antigravity's `define_subagent` tool.

The workspace skill [`.agents/skills/agent-orchestrator/SKILL.md`](../.agents/skills/agent-orchestrator/SKILL.md) instructs the coordinating session on registering and invoking these five roles dynamically via `define_subagent` + `invoke_subagent`.

---

## 2. The Five Specialized Agents

| Agent | Directory | Primary Mandate | Default Subagent Tooling |
|---|---|---|---|
| **1. Design Engineer** | [`design-engineer/`](./design-engineer/AGENT.md) | UI/UX research, design system tokens, mobile-first UX architecture, WCAG 2.2 AA, visual consistency | Write docs/styles/UI specs + pair with `browser` / `image-generator` |
| **2. Planning & Architecture Engineer** | [`architecture-engineer/`](./architecture-engineer/AGENT.md) | **Primary coordinator**, requirement analysis, research, system architecture, tech evaluation, task decomposition, ADRs | Full coordination (`EnableSubagentTools: true`, read/write docs & ADRs) |
| **3. Development Engineer** | [`development-engineer/`](./development-engineer/AGENT.md) | Frontend, backend, APIs, DB integration, adapters, component quality, feature implementation | Read/write code & run local tests (`EnableWriteTools: true`) |
| **4. Testing & Quality Engineer** | [`testing-engineer/`](./testing-engineer/AGENT.md) | **Independent validation**: unit/integration/E2E/regression tests, static analysis, security & a11y testing, quality gates | Independent verification (`EnableWriteTools: true` for tests + `browser` audits) |
| **5. DevOps & Deployment Engineer** | [`devops-engineer/`](./devops-engineer/AGENT.md) | Environment config, build automation, CI/CD, infra, deployment, monitoring, logging, releases, rollback | Infra/CI/scripts (`EnableWriteTools: true`) |

---

## 3. Ownership & RACI Matrix

| Artifact / Activity | Architecture | Design | Development | Testing | DevOps | Human Lead |
|---|---|---|---|---|---|---|
| `DECISIONS.md` (ADRs) | **Owner / Author** | Consulted | Consulted | Consulted | Consulted | **Approver** |
| `MEMORIES.md` | **Maintainer** | Contributor | Contributor | Contributor | Contributor | Informed |
| UX Flows, Tokens, WCAG 2.2 Spec | Consulted | **Owner** | Implementer | **Validator** | Informed | Approver (Brand/Scope) |
| Application Code & Migrations | Reviewer | Reviewer (UI) | **Owner** | **Validator** | Consulted | Approver (PR) |
| Quality Gates & Test Sign-Off | Informed | Informed | Fixer | **Owner / Gatekeeper** | CI Enforcer | Final Escalation |
| CI/CD, Env, Deploy, Rollback | Consulted | Informed | Consulted | Smoke Verifier | **Owner** | **Approver (Prod)** |

---

## 4. Agent Collaboration Protocol

### 4.1 Coordinator Role
- **Planning & Architecture Engineer** is the primary coordinator for technical planning, requirement decomposition, dependency sequencing, and task delegation.
- All multi-agent feature work begins with the coordinator reading `MEMORIES.md` and `DECISIONS.md` and issuing clear task briefs.

### 4.2 Structured Handoff Packet
Every delegation or inter-agent handoff must specify:
1. **Task ID & Requirement Link** (e.g., `PRD P0` / `ADR-XXXX`).
2. **Goal & Acceptance Criteria** (measurable definition of done).
3. **Owned Files / Directories** (explicit write scope to prevent collisions).
4. **Inputs & Constraints** (relevant `MEMORIES.md` facts, `standards/` rules, upstream artifacts).
5. **Expected Output & Verification Evidence** (exact files changed, commands run, and observed output).

### 4.3 Shared Context & Memory Synchronization
- **Before starting:** Every agent reads `AGENTS.md`, `MEMORIES.md`, and relevant `DECISIONS.md` entries.
- **Upon completion:**
  - Technical discoveries, verified environment facts, or recurring pitfalls -> update `MEMORIES.md`.
  - Architectural, library, schema, or boundary changes -> propose/update ADR in `DECISIONS.md` (must not bypass coordinator/human approval).

### 4.4 Parallel Execution Rules
- Agents may run in parallel **only when write scopes are strictly disjoint** (e.g., Design Engineer drafting UX specs in `docs/ux/` while Architecture Engineer drafts API contracts in `docs/api/`, or isolated workspaces).
- Sequential gates apply whenever outputs depend on upstream contracts:
  - Architecture Contract + Design Tokens -> Development Implementation -> Independent Testing & Quality Validation -> DevOps Deployment.

### 4.5 Non-Overwrite & Change Protection Rules
- **No Silent Overwrites:** An agent must **never** silently overwrite, revert, or edit files owned by another active agent's task without explicit coordination through the Planning & Architecture Engineer.
- **Architectural Immutability:** No agent may alter an `Accepted` ADR, security invariant, or consent rule inline in code; changes require a superseding ADR in `DECISIONS.md`.
- **Independent QA:** Development Engineer may write and run unit/integration tests, but **Testing & Quality Engineer** independently validates the full quality gate before marking work complete.

### 4.6 Conflict Resolution
1. **Scope/Ownership Conflict:** Escalate to Planning & Architecture Engineer to partition file ownership or sequence tasks.
2. **Design vs. Feasibility Conflict:** Design Engineer + Development Engineer present options and trade-offs to Planning & Architecture Engineer; record resolution in `DECISIONS.md`.
3. **Quality Gate Rejection:** Testing & Quality Engineer's `FAIL` blocks delivery. Development/DevOps fixes root cause; coordinator arbitrates only if acceptance criteria themselves are ambiguous (requiring Human Lead confirmation).

### 4.7 Human Approval Checkpoints (Mandatory Stops)
Agents must stop and ask the Human Lead before:
1. Ratifying or changing an application stack, framework, or database (`ADR-0002`–`ADR-0004`).
2. Installing new third-party dependencies, MCP servers, or Marketplace plugins (`ADR-0008`).
3. Weakening security, privacy, consent, or WCAG 2.2 AA standards.
4. Connecting live external credentials (Shopify/OMS, WhatsApp Business API, production DB/storage).
5. Running destructive commands or deploying to production environments.
