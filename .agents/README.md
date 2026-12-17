# `.agents/` — Antigravity Workspace Customizations

This directory stores native Antigravity customizations discovered automatically from the repository root (`c:\Personal Projects\Trace2Table`).

## Active Structure
- `skills/agent-orchestrator/SKILL.md` — Operational runbook enabling Antigravity to register and invoke the five specialized roles in [`../agents/`](../agents/README.md) via `define_subagent` and `invoke_subagent`.
- `skills/quality-gate-audit/SKILL.md` — Checklist and script invocation guide for running SOLID OS environment, secret, and readiness audits.
- `skills/decision-record/SKILL.md` — Procedure for updating `DECISIONS.md` and `MEMORIES.md` consistently without silent overwrites.

## Note on Root `AGENTS.md`
Antigravity automatically discovers and injects [`../AGENTS.md`](../AGENTS.md) as the repository-wide rule file (subject to Antigravity's 24 KB per-file cap). Keep `AGENTS.md` concise and place deep reference standards under `standards/`.
