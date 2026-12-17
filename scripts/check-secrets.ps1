<#
.SYNOPSIS
  Lightweight repository secret hygiene check for Trace2Table.
  Scans source/config files for forbidden .env files and credential patterns,
  skipping ignored dependency, cache, build, and binary artifacts.
#>
[CmdletBinding()]
param()

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent $PSScriptRoot
$Findings = 0

Write-Host "=== Trace2Table Secret Hygiene Scan ===" -ForegroundColor Cyan

$ExcludedDirRegex = '\\(\.git|\.venv|venv|node_modules|\.next|\.pytest_cache|\.mypy_cache|\.ruff_cache|__pycache__|playwright-report|test-results)(\\|$)'
$BinaryExtensions = @('.exe', '.dll', '.pyd', '.so', '.dylib', '.jpg', '.jpeg', '.png', '.webp', '.gif', '.ico', '.pdf', '.woff', '.woff2', '.ttf', '.db', '.sqlite', '.sqlite3', '.pyc')

# Check for .env files outside excluded vendor/build dirs (excluding .env.example)
$EnvFiles = Get-ChildItem -Path $RepoRoot -Force -Recurse -File -ErrorAction SilentlyContinue |
    Where-Object {
        $_.FullName -notmatch $ExcludedDirRegex -and
        $_.Name -match "^\.env($|\.)" -and
        $_.Name -ne ".env.example" -and
        $_.Name -ne ".env.template"
    }

foreach ($f in $EnvFiles) {
    Write-Host "[FAIL] Forbidden env file present: $($f.FullName)" -ForegroundColor Red
    $Findings++
}

$Patterns = @(
    '-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----',
    'ghp_[A-Za-z0-9]{20,}',
    'gho_[A-Za-z0-9]{20,}',
    'AKIA[0-9A-Z]{16}',
    'sk_live_[0-9a-zA-Z]{16,}',
    'shpat_[0-9a-fA-F]{20,}'
)

$Files = Get-ChildItem -Path $RepoRoot -Recurse -File -ErrorAction SilentlyContinue |
    Where-Object {
        $_.FullName -notmatch $ExcludedDirRegex -and
        $_.FullName -notmatch "\\scripts\\check-secrets\.ps1$" -and
        ($BinaryExtensions -notcontains $_.Extension.ToLowerInvariant())
    }

foreach ($file in $Files) {
    foreach ($pattern in $Patterns) {
        $matches = Select-String -LiteralPath $file.FullName -Pattern $pattern -ErrorAction SilentlyContinue
        if ($matches) {
            foreach ($m in $matches) {
                Write-Host "[FAIL] Potential secret pattern in $($file.FullName):$($m.LineNumber)" -ForegroundColor Red
                $Findings++
            }
        }
    }
}

if ($Findings -eq 0) {
    Write-Host "[PASS] Scanned $($Files.Count) source/config files: no forbidden .env files or secret patterns detected." -ForegroundColor Green
    exit 0
} else {
    Write-Host "[FAIL] Detected $Findings potential secret hygiene issue(s)." -ForegroundColor Red
    exit 1
}
