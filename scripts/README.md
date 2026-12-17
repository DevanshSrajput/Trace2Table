# Scripts Directory (`scripts/`)

Technology-neutral workspace validation and hygiene scripts executable on Windows PowerShell 5.1+.

## Inventory
- [`validate-environment.ps1`](./validate-environment.ps1) — Verifies foundational files, directory structure, `Initial_Docs/` preservation, Git status, local toolchain availability, and `AGENTS.md` byte budget (< 24,000 bytes).
- [`check-secrets.ps1`](./check-secrets.ps1) — Scans repository files for accidental `.env` commits or common credential/token patterns.

## Usage
```powershell
powershell -ExecutionPolicy Bypass -File ./scripts/validate-environment.ps1
powershell -ExecutionPolicy Bypass -File ./scripts/check-secrets.ps1
```
