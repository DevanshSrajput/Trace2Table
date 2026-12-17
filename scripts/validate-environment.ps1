<#
.SYNOPSIS
  Validates Trace2Table's greenfield engineering environment, required files,
  Antigravity rules byte budget, Initial_Docs preservation, and local CLI tools.
#>
[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$Failures = 0

function Test-RequiredPath {
    param([string]$RelativePath, [string]$Kind = "File")
    $FullPath = Join-Path $RepoRoot $RelativePath
    $Exists = if ($Kind -eq "Directory") { Test-Path -Path $FullPath -PathType Container } else { Test-Path -Path $FullPath -PathType Leaf }
    if ($Exists) {
        Write-Host "[PASS] $Kind exists: $RelativePath" -ForegroundColor Green
    } else {
        Write-Host "[FAIL] Missing $Kind`: $RelativePath" -ForegroundColor Red
        $script:Failures++
    }
}

Write-Host "=== Trace2Table Greenfield Environment Validation ===" -ForegroundColor Cyan

# 1. Core Knowledge Files
$RequiredFiles = @(
    "AGENTS.md",
    "MEMORIES.md",
    "DECISIONS.md",
    "WORKFLOWS.md",
    "README.md",
    ".gitignore",
    ".gitattributes",
    ".editorconfig",
    ".config/environment-audit.json",
    ".config/mcp-integration-plan.md",
    ".config/quality-gates.template.yaml"
)
foreach ($f in $RequiredFiles) { Test-RequiredPath -RelativePath $f -Kind "File" }

# 2. Initial_Docs preservation
$InitialDocs = @(
    "Initial_Docs/README.md",
    "Initial_Docs/PRD.md",
    "Initial_Docs/TRD.md",
    "Initial_Docs/BACKEND_SCHEMA.md",
    "Initial_Docs/UI_UX_PLAN.md",
    "Initial_Docs/IMPLEMENTATION_PLAN.md"
)
foreach ($f in $InitialDocs) { Test-RequiredPath -RelativePath $f -Kind "File" }

# 3. Directory & Agent Structure
$RequiredDirs = @(
    "agents/design-engineer",
    "agents/architecture-engineer",
    "agents/development-engineer",
    "agents/testing-engineer",
    "agents/devops-engineer",
    "standards/engineering",
    "standards/accessibility",
    "standards/security",
    "standards/architecture",
    "standards/production-readiness",
    "references/architecture",
    "references/engineering-standards",
    "references/accessibility",
    "references/security",
    "references/frameworks",
    "references/programming-languages",
    "references/apis",
    "references/mcp",
    "references/devops",
    "references/tools",
    "workflows/development",
    "workflows/testing",
    "workflows/debugging",
    "workflows/deployment",
    ".agents/skills/agent-orchestrator",
    ".agents/skills/quality-gate-audit",
    ".agents/skills/decision-record"
)
foreach ($d in $RequiredDirs) { Test-RequiredPath -RelativePath $d -Kind "Directory" }

# 4. Antigravity AGENTS.md 24,000-byte limit check
$AgentsPath = Join-Path $RepoRoot "AGENTS.md"
if (Test-Path $AgentsPath) {
    $Bytes = (Get-Item $AgentsPath).Length
    if ($Bytes -le 24000) {
        Write-Host "[PASS] AGENTS.md size ($Bytes bytes) is within Antigravity 24,000-byte cap." -ForegroundColor Green
    } else {
        Write-Host "[FAIL] AGENTS.md size ($Bytes bytes) exceeds Antigravity 24,000-byte cap." -ForegroundColor Red
        $Failures++
    }
}

# 5. Git repository check
if (Test-Path (Join-Path $RepoRoot ".git")) {
    Write-Host "[PASS] Git repository initialized." -ForegroundColor Green
} else {
    Write-Host "[FAIL] .git directory missing." -ForegroundColor Red
    $Failures++
}

# 6. Informational Toolchain Status
Write-Host "`n=== Local CLI Toolchain Status (Informational) ===" -ForegroundColor Cyan
foreach ($cmd in @("git", "gh", "node", "npm", "pnpm", "python", "uv", "docker", "rtk")) {
    $found = Get-Command $cmd -ErrorAction SilentlyContinue
    if ($found) {
        Write-Host "[INFO] $cmd -> $($found.Source)"
    } else {
        Write-Host "[WARN] $cmd -> NOT INSTALLED" -ForegroundColor Yellow
    }
}

Write-Host "`nValidation complete. Failures: $Failures" -ForegroundColor Cyan
if ($Failures -gt 0) { exit 1 }
exit 0
