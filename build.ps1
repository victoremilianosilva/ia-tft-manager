$ErrorActionPreference = "Stop"

$projectRoot = $PSScriptRoot
$venvRoot = Join-Path $projectRoot ".venv"
$activateBat = Join-Path $venvRoot "Scripts\activate.bat"
$pythonExe = Join-Path $venvRoot "Scripts\python.exe"
$cppRoot = Join-Path $projectRoot "cpp"
$buildRoot = Join-Path $cppRoot "build"
$programFilesX86 = [Environment]::GetEnvironmentVariable("ProgramFiles(x86)")
$vswhere = Join-Path $programFilesX86 "Microsoft Visual Studio\Installer\vswhere.exe"

function Stop-Build([string]$Message, [int]$ExitCode = 1) {
    Write-Host ""
    Write-Host "BUILD FALHOU: $Message" -ForegroundColor Red
    exit $ExitCode
}

Write-Host ""
Write-Host "============================================" -ForegroundColor Cyan
Write-Host "       TFT AI - BUILD NATIVO C++" -ForegroundColor Cyan
Write-Host "============================================" -ForegroundColor Cyan

if (-not (Test-Path $pythonExe)) {
    Stop-Build "A venv do projeto não foi encontrada em '$venvRoot'. Crie a .venv antes de executar."
}
if (-not (Test-Path $activateBat)) {
    Stop-Build "O ativador da venv não foi encontrado: '$activateBat'."
}
if (-not (Test-Path $cppRoot)) {
    Stop-Build "Diretório C++ não encontrado: '$cppRoot'."
}
if (-not (Get-Command cmake -ErrorAction SilentlyContinue)) {
    Stop-Build "CMake não foi encontrado no PATH. Instale o CMake e abra um novo terminal."
}
if (-not (Test-Path $vswhere)) {
    Stop-Build "vswhere.exe não foi encontrado. Instale o Visual Studio 2022 ou Build Tools com o workload 'Desenvolvimento para desktop com C++'."
}

$vsInstall = (& $vswhere -latest -products '*' -requires Microsoft.VisualStudio.Component.VC.Tools.x86.x64 -property installationPath | Select-Object -First 1)
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace($vsInstall)) {
    Stop-Build "Nenhuma instalação do Visual Studio com MSVC C++ foi encontrada. Instale o componente 'MSVC x64/x86 build tools'."
}

$vcvars64 = Join-Path $vsInstall "VC\Auxiliary\Build\vcvars64.bat"
if (-not (Test-Path $vcvars64)) {
    Stop-Build "vcvars64.bat não foi encontrado na instalação '$vsInstall'."
}

# O Visual Studio Build Tools fornece VsDevCmd.bat, que configura PATH,
# INCLUDE, LIB e Windows SDK para o compilador nativo.
$vsDevCmd = Join-Path $vsInstall "Common7\Tools\VsDevCmd.bat"
if (-not (Test-Path $vsDevCmd)) {
    Stop-Build "VsDevCmd.bat não foi encontrado na instalação '$vsInstall'."
}

$tempBootstrap = Join-Path $env:TEMP ("tft_build_env_{0}.cmd" -f [guid]::NewGuid().ToString("N"))
$tempEnvironmentFile = Join-Path $env:TEMP ("tft_build_vars_{0}.txt" -f [guid]::NewGuid().ToString("N"))
$bootstrapContent = @"
@echo off
call "$vsDevCmd" -no_logo -arch=x64 -host_arch=x64
if errorlevel 1 exit /b %errorlevel%
call "$activateBat"
if errorlevel 1 exit /b %errorlevel%
chcp 65001 >nul
set > "$tempEnvironmentFile"
"@

try {
    Set-Content -LiteralPath $tempBootstrap -Value $bootstrapContent -Encoding ASCII
    & $env:ComSpec /d /c ('"' + $tempBootstrap + '"')
    $environmentExitCode = $LASTEXITCODE
}
finally {
    if (Test-Path $tempBootstrap) {
        Remove-Item -LiteralPath $tempBootstrap -Force
    }
}

if ($environmentExitCode -ne 0 -or -not (Test-Path $tempEnvironmentFile)) {
    Stop-Build "Falha ao inicializar o ambiente MSVC/venv (código $environmentExitCode)."
}

try {
    $environmentLines = Get-Content -LiteralPath $tempEnvironmentFile -Encoding UTF8
}
finally {
    if (Test-Path $tempEnvironmentFile) {
        Remove-Item -LiteralPath $tempEnvironmentFile -Force
    }
}

foreach ($line in $environmentLines) {
    if ($line -match '^([^=]+)=(.*)
$activePython = Get-Command python -ErrorAction SilentlyContinue
if (-not $activePython) {
    Stop-Build "Python não foi encontrado depois da ativação da venv."
}
python -c "import sys; raise SystemExit(0 if sys.prefix != sys.base_prefix else 1)"
if ($LASTEXITCODE -ne 0) {
    Stop-Build "A venv não foi ativada corretamente."
}

$compilerCommand = Get-Command cl.exe -CommandType Application -ErrorAction SilentlyContinue
if (-not $compilerCommand) {
    Stop-Build "O ambiente MSVC foi carregado, mas 'cl.exe' continua indisponível no PATH. Verifique se o componente MSVC x64/x86 está instalado e se vcvars64.bat foi executado corretamente."
}
$compilerPath = $compilerCommand.Source

Write-Host "Visual Studio: $vsInstall" -ForegroundColor Green
Write-Host "Compilador:    $compilerPath" -ForegroundColor Green
Write-Host "Python:        $((python -c 'import sys; print(sys.executable)'))" -ForegroundColor Green
Write-Host "CMake:         $((cmake --version | Select-Object -First 1))" -ForegroundColor Green

$pythonForCmake = (python -c "import sys; print(sys.executable)").Trim()
$pybindCmakeDir = (python -m pybind11 --cmakedir 2>$null)
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace(($pybindCmakeDir -join ""))) {
    Stop-Build "pybind11 não está instalado na venv. Execute: python -m pip install pybind11"
}
$pybindCmakeDir = ($pybindCmakeDir | Select-Object -Last 1).Trim()

Write-Host ""
Write-Host "Removendo build C++ anterior..." -ForegroundColor Yellow
if (Test-Path $buildRoot) {
    Remove-Item -LiteralPath $buildRoot -Recurse -Force
}
New-Item -ItemType Directory -Path $buildRoot -Force | Out-Null

Write-Host ""
Write-Host "[1/2] Configurando CMake (Visual Studio x64)..." -ForegroundColor Cyan
& cmake -S $cppRoot -B $buildRoot -A x64 "-DPython_EXECUTABLE=$pythonForCmake" "-DPYBIND11_PYTHON_EXECUTABLE=$pythonForCmake" "-Dpybind11_DIR=$pybindCmakeDir"
if ($LASTEXITCODE -ne 0) {
    Stop-Build "A configuração do CMake falhou." $LASTEXITCODE
}

Write-Host ""
Write-Host "[2/2] Compilando configuração Release..." -ForegroundColor Cyan
& cmake --build $buildRoot --config Release --parallel
if ($LASTEXITCODE -ne 0) {
    Stop-Build "A compilação C++ falhou." $LASTEXITCODE
}

Write-Host ""
Write-Host "BUILD C++ CONCLUÍDO COM SUCESSO!" -ForegroundColor Green
Write-Host "Saída: $buildRoot"
) {
        [Environment]::SetEnvironmentVariable($Matches[1], $Matches[2], "Process")
    }
}

# Fallback explícito para instalações Build Tools com layout/versionamento novo.
if (-not (Get-Command cl.exe -CommandType Application -ErrorAction SilentlyContinue)) {
    $clCompiler = Get-ChildItem (Join-Path $vsInstall "VC\Tools\MSVC") -Filter cl.exe -Recurse -ErrorAction SilentlyContinue |
        Where-Object { $_.FullName -match '\\bin\\Hostx64\\x64\\cl\.exe
$activePython = Get-Command python -ErrorAction SilentlyContinue
if (-not $activePython) {
    Stop-Build "Python não foi encontrado depois da ativação da venv."
}
python -c "import sys; raise SystemExit(0 if sys.prefix != sys.base_prefix else 1)"
if ($LASTEXITCODE -ne 0) {
    Stop-Build "A venv não foi ativada corretamente."
}

$compilerCommand = Get-Command cl.exe -CommandType Application -ErrorAction SilentlyContinue
if (-not $compilerCommand) {
    Stop-Build "O ambiente MSVC foi carregado, mas 'cl.exe' continua indisponível no PATH. Verifique se o componente MSVC x64/x86 está instalado e se vcvars64.bat foi executado corretamente."
}
$compilerPath = $compilerCommand.Source

Write-Host "Visual Studio: $vsInstall" -ForegroundColor Green
Write-Host "Compilador:    $compilerPath" -ForegroundColor Green
Write-Host "Python:        $((python -c 'import sys; print(sys.executable)'))" -ForegroundColor Green
Write-Host "CMake:         $((cmake --version | Select-Object -First 1))" -ForegroundColor Green

$pythonForCmake = (python -c "import sys; print(sys.executable)").Trim()
$pybindCmakeDir = (python -m pybind11 --cmakedir 2>$null)
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace(($pybindCmakeDir -join ""))) {
    Stop-Build "pybind11 não está instalado na venv. Execute: python -m pip install pybind11"
}
$pybindCmakeDir = ($pybindCmakeDir | Select-Object -Last 1).Trim()

Write-Host ""
Write-Host "Removendo build C++ anterior..." -ForegroundColor Yellow
if (Test-Path $buildRoot) {
    Remove-Item -LiteralPath $buildRoot -Recurse -Force
}
New-Item -ItemType Directory -Path $buildRoot -Force | Out-Null

Write-Host ""
Write-Host "[1/2] Configurando CMake (Visual Studio x64)..." -ForegroundColor Cyan
& cmake -S $cppRoot -B $buildRoot -A x64 "-DPython_EXECUTABLE=$pythonForCmake" "-DPYBIND11_PYTHON_EXECUTABLE=$pythonForCmake" "-Dpybind11_DIR=$pybindCmakeDir"
if ($LASTEXITCODE -ne 0) {
    Stop-Build "A configuração do CMake falhou." $LASTEXITCODE
}

Write-Host ""
Write-Host "[2/2] Compilando configuração Release..." -ForegroundColor Cyan
& cmake --build $buildRoot --config Release --parallel
if ($LASTEXITCODE -ne 0) {
    Stop-Build "A compilação C++ falhou." $LASTEXITCODE
}

Write-Host ""
Write-Host "BUILD C++ CONCLUÍDO COM SUCESSO!" -ForegroundColor Green
Write-Host "Saída: $buildRoot"
 } |
        Sort-Object FullName -Descending |
        Select-Object -First 1
    if ($clCompiler) {
        $compilerDirectory = Split-Path $clCompiler.FullName -Parent
        $env:PATH = "$compilerDirectory;$env:PATH"
    }
}

$activePython = Get-Command python -ErrorAction SilentlyContinue
if (-not $activePython) {
    Stop-Build "Python não foi encontrado depois da ativação da venv."
}
python -c "import sys; raise SystemExit(0 if sys.prefix != sys.base_prefix else 1)"
if ($LASTEXITCODE -ne 0) {
    Stop-Build "A venv não foi ativada corretamente."
}

$compilerCommand = Get-Command cl.exe -CommandType Application -ErrorAction SilentlyContinue
if (-not $compilerCommand) {
    Stop-Build "O ambiente MSVC foi carregado, mas 'cl.exe' continua indisponível no PATH. Verifique se o componente MSVC x64/x86 está instalado e se vcvars64.bat foi executado corretamente."
}
$compilerPath = $compilerCommand.Source

Write-Host "Visual Studio: $vsInstall" -ForegroundColor Green
Write-Host "Compilador:    $compilerPath" -ForegroundColor Green
Write-Host "Python:        $((python -c 'import sys; print(sys.executable)'))" -ForegroundColor Green
Write-Host "CMake:         $((cmake --version | Select-Object -First 1))" -ForegroundColor Green

$pythonForCmake = (python -c "import sys; print(sys.executable)").Trim()
$pybindCmakeDir = (python -m pybind11 --cmakedir 2>$null)
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace(($pybindCmakeDir -join ""))) {
    Stop-Build "pybind11 não está instalado na venv. Execute: python -m pip install pybind11"
}
$pybindCmakeDir = ($pybindCmakeDir | Select-Object -Last 1).Trim()

Write-Host ""
Write-Host "Removendo build C++ anterior..." -ForegroundColor Yellow
if (Test-Path $buildRoot) {
    Remove-Item -LiteralPath $buildRoot -Recurse -Force
}
New-Item -ItemType Directory -Path $buildRoot -Force | Out-Null

Write-Host ""
Write-Host "[1/2] Configurando CMake (Visual Studio x64)..." -ForegroundColor Cyan
& cmake -S $cppRoot -B $buildRoot -A x64 "-DPython_EXECUTABLE=$pythonForCmake" "-DPYBIND11_PYTHON_EXECUTABLE=$pythonForCmake" "-Dpybind11_DIR=$pybindCmakeDir"
if ($LASTEXITCODE -ne 0) {
    Stop-Build "A configuração do CMake falhou." $LASTEXITCODE
}

Write-Host ""
Write-Host "[2/2] Compilando configuração Release..." -ForegroundColor Cyan
& cmake --build $buildRoot --config Release --parallel
if ($LASTEXITCODE -ne 0) {
    Stop-Build "A compilação C++ falhou." $LASTEXITCODE
}

Write-Host ""
Write-Host "BUILD C++ CONCLUÍDO COM SUCESSO!" -ForegroundColor Green
Write-Host "Saída: $buildRoot"
