param(
    [switch]$SkipInstall
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptDir

Write-Host "=== Full-stack build starting ==="

& "$repoRoot/scripts/build_backend.ps1" @(if ($SkipInstall) { "-SkipInstall" })
& "$repoRoot/scripts/build_frontend.ps1" @(if ($SkipInstall) { "-SkipInstall" })

Write-Host "=== Build finished successfully ==="
