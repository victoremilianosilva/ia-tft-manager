$ErrorActionPreference = "Stop"

$projectRoot = $PSScriptRoot
$venvRoot = Join-Path $projectRoot ".venv"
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

if (-not (Test-Path $pythonExe)) { Stop-Build "A venv nao foi encontrada em '$venvRoot'." }
if (-not (Test-Path $cppRoot)) { Stop-Build "Diretorio C++ nao encontrado: '$cppRoot'." }
if (-not (Get-Command cmake -ErrorAction SilentlyContinue)) { Stop-Build "CMake nao foi encontrado no PATH." }
if (-not (Test-Path $vswhere)) { Stop-Build "vswhere.exe nao foi encontrado. Instale Visual Studio Build Tools." }

$vsInstall = $null
$vsDevCmd = $null
$msvcRoot = $null

# Nao filtre pelo ID de componente do vswhere: algumas versoes do Build Tools
# reportam o MSVC instalado mesmo quando esse filtro nao retorna a instancia.
$vsInstallCandidates = @(& $vswhere -all -products '*' -property installationPath)
$vswhereExitCode = $LASTEXITCODE
if ($vswhereExitCode -ne 0 -or $vsInstallCandidates.Count -eq 0) {
    Stop-Build "vswhere nao encontrou nenhuma instalacao do Visual Studio Build Tools."
}

foreach ($candidate in $vsInstallCandidates) {
    if ([string]::IsNullOrWhiteSpace($candidate)) { continue }
    $candidateMsvcRoot = Join-Path $candidate "VC\Tools\MSVC"
    $candidateVsDevCmd = Join-Path $candidate "Common7\Tools\VsDevCmd.bat"
    if ((Test-Path $candidateMsvcRoot) -and (Test-Path $candidateVsDevCmd)) {
        $candidateCompiler = Get-ChildItem $candidateMsvcRoot -Filter cl.exe -Recurse -ErrorAction SilentlyContinue |
            Where-Object { $_.FullName.Contains("\bin\Hostx64\x64\cl.exe") } |
            Select-Object -First 1
        if ($candidateCompiler) {
            $vsInstall = $candidate
            $vsDevCmd = $candidateVsDevCmd
            $msvcRoot = $candidateMsvcRoot
            break
        }
    }
}

if (-not $vsInstall) {
    Stop-Build "Visual Studio foi localizado, mas nenhuma instancia possui VsDevCmd.bat e o compilador MSVC x64."
}

# Inicializa somente o ambiente oficial do Visual Studio. A venv e usada pelo caminho absoluto do python.exe,\n# sem depender de activate.bat, PATH, prompt ou da sessao PowerShell do usuario.
$tempBootstrap = Join-Path $env:TEMP ("tft_build_env_{0}.cmd" -f [guid]::NewGuid().ToString("N"))
$tempEnvironmentFile = Join-Path $env:TEMP ("tft_build_vars_{0}.txt" -f [guid]::NewGuid().ToString("N"))
$bootstrapContent = @"
@echo off
call "$vsDevCmd" -no_logo -arch=x64 -host_arch=x64
if errorlevel 1 exit /b %errorlevel%
set > "$tempEnvironmentFile"
"@

try {
    Set-Content -LiteralPath $tempBootstrap -Value $bootstrapContent -Encoding ASCII
    & $env:ComSpec /d /c ('"' + $tempBootstrap + '"')
    $environmentExitCode = $LASTEXITCODE
}
finally {
    if (Test-Path $tempBootstrap) { Remove-Item -LiteralPath $tempBootstrap -Force }
}

if ($environmentExitCode -ne 0 -or -not (Test-Path $tempEnvironmentFile)) {
    Stop-Build "Falha ao inicializar o ambiente MSVC (codigo $environmentExitCode)."
}

try {
    $environmentLines = Get-Content -LiteralPath $tempEnvironmentFile
}
finally {
    if (Test-Path $tempEnvironmentFile) { Remove-Item -LiteralPath $tempEnvironmentFile -Force }
}

foreach ($line in $environmentLines) {
    $separator = $line.IndexOf("=")
    if ($separator -gt 0) {
        $name = $line.Substring(0, $separator)
        $value = $line.Substring($separator + 1)
        [Environment]::SetEnvironmentVariable($name, $value, "Process")
    }
}

# Verificacao e fallback: localiza o compilador x64 caso o PATH nao tenha sido importado.
$compilerCommand = Get-Command cl.exe -CommandType Application -ErrorAction SilentlyContinue
if (-not $compilerCommand) {
    $msvcRoot = Join-Path $vsInstall "VC\Tools\MSVC"
    $compilerCandidates = @(Get-ChildItem $msvcRoot -Filter cl.exe -Recurse -ErrorAction SilentlyContinue |
        Where-Object { $_.FullName.Contains("\bin\Hostx64\x64\cl.exe") } |
        Sort-Object FullName -Descending)
    if ($compilerCandidates.Count -gt 0) {
        $compilerDirectory = Split-Path $compilerCandidates[0].FullName -Parent
        $env:PATH = "$compilerDirectory;$env:PATH"
        $compilerCommand = Get-Command cl.exe -CommandType Application -ErrorAction SilentlyContinue
    }
}
if (-not $compilerCommand) {
    Stop-Build "MSVC foi encontrado em '$vsInstall', mas cl.exe nao ficou disponivel no PATH apos VsDevCmd. Verifique a instalacao do Windows SDK e do MSVC."
}

# Nao dependa de ativacao da venv: executar o interpretador pelo caminho absoluto e
# deterministico entre PowerShell, cmd.exe, VS Code e maquinas com Python no WindowsApps.
$pythonProbe = & $pythonExe -c "import sys; print(sys.prefix); print(sys.base_prefix); print(sys.executable)"
if ($LASTEXITCODE -ne 0 -or $pythonProbe.Count -lt 3) {
    Stop-Build "Nao foi possivel executar o Python da venv em '$pythonExe'. Recrie a venv e instale as dependencias."
}
$venvPrefix = $pythonProbe[0].Trim()
$basePrefix = $pythonProbe[1].Trim()
if ([string]::Equals($venvPrefix, $basePrefix, [StringComparison]::OrdinalIgnoreCase)) {
    Stop-Build "O interpretador em '$pythonExe' nao pertence a uma venv valida. Recrie a venv."
}
$pythonForCmake = $pythonProbe[2].Trim()

$pybindCmakeDir = & $pythonExe -m pybind11 --cmakedir 2>$null
if ($LASTEXITCODE -ne 0 -or [string]::IsNullOrWhiteSpace(($pybindCmakeDir -join ""))) {
    Stop-Build "pybind11 nao esta instalado na venv. Execute: & '$pythonExe' -m pip install pybind11"
}
$pybindCmakeDir = ($pybindCmakeDir | Select-Object -Last 1).Trim()

Write-Host "Visual Studio: $vsInstall" -ForegroundColor Green
Write-Host "Compilador:    $($compilerCommand.Source)" -ForegroundColor Green
Write-Host "Python:        $pythonForCmake" -ForegroundColor Green
Write-Host "CMake:         $((cmake --version | Select-Object -First 1))" -ForegroundColor Green

Write-Host ""
Write-Host "Removendo build C++ anterior..." -ForegroundColor Yellow
if (Test-Path $buildRoot) { Remove-Item -LiteralPath $buildRoot -Recurse -Force }
New-Item -ItemType Directory -Path $buildRoot -Force | Out-Null

Write-Host ""
Write-Host "[1/2] Configurando CMake (Visual Studio x64)..." -ForegroundColor Cyan
& cmake -S $cppRoot -B $buildRoot -A x64 "-DPython_EXECUTABLE=$pythonForCmake" "-DPYBIND11_PYTHON_EXECUTABLE=$pythonForCmake" "-Dpybind11_DIR=$pybindCmakeDir"
if ($LASTEXITCODE -ne 0) { Stop-Build "A configuracao do CMake falhou." $LASTEXITCODE }

Write-Host ""
Write-Host "[2/2] Compilando configuracao Release..." -ForegroundColor Cyan
& cmake --build $buildRoot --config Release --parallel
if ($LASTEXITCODE -ne 0) { Stop-Build "A compilacao C++ falhou." $LASTEXITCODE }

Write-Host ""
Write-Host "BUILD C++ CONCLUIDO COM SUCESSO!" -ForegroundColor Green
Write-Host "Saida: $buildRoot"
