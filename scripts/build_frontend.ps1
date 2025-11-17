param(
    [switch]$SkipInstall
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptDir
$frontendDir = Join-Path $repoRoot "frontend/dashboard"

Write-Host "==> Frontend build starting..."
Set-Location $frontendDir

if (-not $SkipInstall) {
    Write-Host "Installing npm dependencies"
    npm install
}

Write-Host "Running Vite production build"
npm run build

Write-Host "Frontend build complete. Preview with 'npm run preview'."
