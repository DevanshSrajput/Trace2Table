# `.config/` — Project Engineering & Tooling Configuration

This directory stores technology-neutral project configuration baselines, verified environment audits, MCP integration plans, and quality-gate templates.

## Files
- [`environment-audit.json`](./environment-audit.json) — Machine-readable snapshot of the Phase 1 verified toolchain, Antigravity plugins, MCPs, and missing dependencies.
- [`mcp-integration-plan.md`](./mcp-integration-plan.md) — Verified MCP status and optional Marketplace plugin recommendations (`ADR-0008`).
- [`quality-gates.template.yaml`](./quality-gates.template.yaml) — Technology-neutral SOLID OS quality gate matrix awaiting `ADR-0002` tool bindings.

*Stack-specific config files (e.g., `eslint`, `ruff`, `tsconfig`, `pyproject`) will only be added after `ADR-0002` and `ADR-0004` are accepted.*
