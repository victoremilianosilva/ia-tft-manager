param(
    [int]$Updates = 4,
    [int[]]$Lobbies = @(1, 2, 4),
    [int]$RolloutSteps = 16,
    [int]$BatchSize = 256,
    [int]$PpoEpochs = 4,
    [int]$Seed = 20261217,
    [string]$Device = "auto",
    [int]$Repeats = 3,
    [int]$TopOperators = 40
)

$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

if ($Updates -le 0 -or $RolloutSteps -le 0 -or $BatchSize -le 0 -or $PpoEpochs -le 0 -or $Repeats -le 0 -or $TopOperators -le 0) {
    throw "Updates, RolloutSteps, BatchSize, PpoEpochs, Repeats e TopOperators devem ser maiores que zero."
}
if ($Seed -lt 0) { throw "Seed deve ser maior ou igual a zero." }
if ($Lobbies.Count -eq 0 -or @($Lobbies | Where-Object { $_ -le 0 }).Count -gt 0) {
    throw "Lobbies deve conter apenas valores maiores que zero."
}

$profilerScript = Join-Path $PSScriptRoot "scripts\profile_training_pipeline.py"
if (-not (Test-Path $profilerScript)) {
    throw "Profiler não encontrado: $profilerScript"
}

$venvPython = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
if (Test-Path $venvPython) { $python = $venvPython }
else {
    $pythonCommand = Get-Command python -ErrorAction SilentlyContinue
    if (-not $pythonCommand) { throw "Python não encontrado. Crie/ative o ambiente virtual do projeto." }
    $python = $pythonCommand.Source
}

$stamp = Get-Date -Format "yyyyMMdd_HHmmss"
$profileDirectory = Join-Path $PSScriptRoot "artifacts\profiles\detailed_$stamp"
$reportPath = Join-Path $profileDirectory "profile.json"
$logDirectory = Join-Path $PSScriptRoot "logs\profiling"
New-Item -ItemType Directory -Force -Path $profileDirectory | Out-Null
New-Item -ItemType Directory -Force -Path $logDirectory | Out-Null
$logFile = Join-Path $logDirectory ("detailed_profile_{0}.log" -f $stamp)

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "       TFT AI - PROFILING DETALHADO PPO" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "Updates:            $Updates"
Write-Host "Lobbies:            $($Lobbies -join ', ')"
Write-Host "Rollout:            $RolloutSteps"
Write-Host "Batch size:         $BatchSize"
Write-Host "Épocas PPO:         $PpoEpochs"
Write-Host "Repetições:         $Repeats"
Write-Host "Seed:               $Seed"
Write-Host "Device:             $Device"
Write-Host "Top operadores:     $TopOperators"
Write-Host "Saída:              $profileDirectory"
Write-Host ""

$profilerExitCode = 1
Start-Transcript -Path $logFile -Force | Out-Null
try {
    $arguments = @(
        $profilerScript,
        "--output-dir", $profileDirectory,
        "--report", $reportPath,
        "--seed", "$Seed",
        "--repeats", "$Repeats",
        "--updates", "$Updates",
        "--lobbies"
    ) + @($Lobbies | ForEach-Object { "$_" }) + @(
        "--rollout-steps", "$RolloutSteps",
        "--batch-size", "$BatchSize",
        "--ppo-epochs", "$PpoEpochs",
        "--device", $Device,
        "--torch-profiler",
        "--torch-profiler-top-ops", "$TopOperators"
    )

    & $python @arguments
    $profilerExitCode = $LASTEXITCODE
}
finally { Stop-Transcript | Out-Null }

if ($profilerExitCode -ne 0) {
    Write-Host "PROFILING FALHOU (código $profilerExitCode)." -ForegroundColor Red
    Write-Host "Consulte: $logFile"
    exit $profilerExitCode
}

Write-Host "PROFILING CONCLUÍDO." -ForegroundColor Green
Write-Host "Relatório: $reportPath"
Write-Host "Traces e operadores: $profileDirectory"
Write-Host "Log: $logFile"
