param(
    [int]$Updates = 160,
    [int]$Lobbies = 4,
    [int]$RolloutSteps = 128,
    [int]$BatchSize = 64,
    [int]$PpoEpochs = 4,
    [int]$Seed = 42
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if ($Updates -le 0 -or $Lobbies -le 0 -or $RolloutSteps -le 0 -or $BatchSize -le 0 -or $PpoEpochs -le 0) {
    throw "Updates, Lobbies, RolloutSteps, BatchSize e PpoEpochs devem ser maiores que zero."
}
if ($Seed -lt 0) { throw "Seed deve ser maior ou igual a zero." }

$venvPython = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (Test-Path $venvPython) { $python = $venvPython }
else {
    $pythonCommand = Get-Command python -ErrorAction SilentlyContinue
    if (-not $pythonCommand) { throw "Python não encontrado. Crie/ative o ambiente virtual do projeto." }
    $python = $pythonCommand.Source
}

$logDirectory = Join-Path $PSScriptRoot "logs\training"
New-Item -ItemType Directory -Force -Path $logDirectory | Out-Null
$logFile = Join-Path $logDirectory ("native_training_{0}.log" -f (Get-Date -Format "yyyyMMdd_HHmmss"))

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "       TFT AI - TREINAMENTO PPO NATIVO" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "Updates adicionais: $Updates"
Write-Host "Lobbies:            $Lobbies"
Write-Host "Rollout:            $RolloutSteps"
Write-Host "Batch size:         $BatchSize"
Write-Host "Épocas PPO:         $PpoEpochs"
Write-Host "Seed:               $Seed"
Write-Host "Checkpoint global:  $(Join-Path $PSScriptRoot 'native_ppo_checkpoint.pt')"
Write-Host ""

$trainingExitCode = 1
Start-Transcript -Path $logFile -Force | Out-Null
try {
    $arguments = @(
        "scripts/train_main.py",
        "--updates", "$Updates",
        "--lobbies", "$Lobbies",
        "--rollout-steps", "$RolloutSteps",
        "--batch-size", "$BatchSize",
        "--ppo-epochs", "$PpoEpochs",
        "--seed", "$Seed"
    )
    & $python @arguments
    $trainingExitCode = $LASTEXITCODE
}
finally { Stop-Transcript | Out-Null }

if ($trainingExitCode -ne 0) {
    Write-Host "TREINAMENTO FALHOU (código $trainingExitCode)." -ForegroundColor Red
    Write-Host "O checkpoint global anterior é preservado quando uma gravação não termina."
    Write-Host "Consulte: $logFile"
    exit $trainingExitCode
}

Write-Host "TREINAMENTO CONCLUÍDO." -ForegroundColor Green
Write-Host "Checkpoint global: $(Join-Path $PSScriptRoot 'native_ppo_checkpoint.pt')"
Write-Host "Backups:           $(Join-Path $PSScriptRoot 'training_runs')"
Write-Host "Log:               $logFile"
