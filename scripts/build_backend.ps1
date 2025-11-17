param(
    [switch]$SkipInstall
)

$ErrorActionPreference = "Stop"
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$repoRoot = Split-Path -Parent $scriptDir
$backendDir = Join-Path $repoRoot "backend"
$venvDir = Join-Path $backendDir ".venv"
$python = "python"

Write-Host "==> Backend build starting..."
Set-Location $backendDir

if (-not $SkipInstall) {
    if (-not (Test-Path $venvDir)) {
        Write-Host "Creating virtual environment at $venvDir"
        & $python -m venv ".venv"
    }
    $envPath = Join-Path $venvDir "Scripts\Activate.ps1"
    Write-Host "Installing Python dependencies"
    & powershell -ExecutionPolicy Bypass -NoLogo -NoProfile -Command "& {`$ErrorActionPreference='Stop'; . '$envPath'; pip install -r requirements.txt }"
}

Write-Host "Training ESG models (artifacts -> backend/model_artifacts)"
& powershell -ExecutionPolicy Bypass -NoLogo -NoProfile -Command "& {`$ErrorActionPreference='Stop'; . '$venvDir\\Scripts\\Activate.ps1'; python -m app.models.trainer }"

Write-Host "Backend build complete."
