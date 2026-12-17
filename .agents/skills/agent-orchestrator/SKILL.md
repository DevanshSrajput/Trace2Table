---
name: agent-orchestrator
description: >-
  Use this skill whenever coordinating multi-step engineering work across Trace2Table's
  five specialized roles (Design, Planning & Architecture, Development, Testing & Quality,
  and DevOps & Deployment) using Antigravity's define_subagent and invoke_subagent tools.
---

# Trace2Table Five-Agent Orchestrator

Antigravity does not auto-load `agents/<role>/` markdown files as static `TypeName`s. Use this skill to instantiate the five SOLID OS roles cleanly via `define_subagent` and `invoke_subagent`.

## Steps

1. **Read Shared Context First:**
   - Read `AGENTS.md`, `MEMORIES.md`, and relevant entries in `DECISIONS.md`.
   - Read `agents/README.md` to confirm file ownership and parallel execution rules.

2. **Verify Prerequisites Before Delegating Implementation:**
   - Confirm governing ADRs (such as `ADR-0002` for stack selection) are `Accepted` before delegating application coding or infra scaffolding.
   - If an ADR is `Pending`, stop and ask the user for approval.

3. **Register Required Subagent Roles (`define_subagent`):**
   For each role needed in the current workflow, read its `PROMPT.md` and register it:
   - `design-engineer` -> `agents/design-engineer/PROMPT.md` (`EnableWriteTools: true`)
   - `architecture-engineer` -> `agents/architecture-engineer/PROMPT.md` (`EnableWriteTools: true`, `EnableSubagentTools: true`)
   - `development-engineer` -> `agents/development-engineer/PROMPT.md` (`EnableWriteTools: true`)
   - `testing-engineer` -> `agents/testing-engineer/PROMPT.md` (`EnableWriteTools: true`)
   - `devops-engineer` -> `agents/devops-engineer/PROMPT.md` (`EnableWriteTools: true`)

4. **Delegate With Disjoint Write Scopes (`invoke_subagent`):**
   Every subagent prompt must include a structured Handoff Packet:
   - Task ID & Requirement reference (`PRD` / `ADR`)
   - Exact measurable acceptance criteria
   - Explicit owned file/directory scope (no overlapping edits across parallel subagents)
   - Required verification evidence

5. **Enforce Independent QA & Memory Sync:**
   - Always route completed Development or DevOps work through `testing-engineer` (and `browser` subagent for UI/WCAG 2.2 AA checks) before reporting done.
   - Update `MEMORIES.md` with verified discoveries and `DECISIONS.md` with any architectural changes.
