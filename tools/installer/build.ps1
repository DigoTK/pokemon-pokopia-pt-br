[CmdletBinding()]
param(
    [Parameter(Mandatory=$true)][string]$RomFS,
    [string]$Python = "py",
    [string]$OutputDirectory = (Join-Path $PSScriptRoot "dist")
)

$ErrorActionPreference = "Stop"

$buildRoot = Join-Path $env:TEMP "PokemonPokopiaPTBRInstallerBuild300"
$venvPath = Join-Path $buildRoot "venv"
$pythonPath = Join-Path $venvPath "Scripts\python.exe"
$sourcePath = Join-Path $PSScriptRoot "pokopia_installer.py"
$outputPath = [System.IO.Path]::GetFullPath($OutputDirectory)

if (-not (Get-Command $Python -ErrorAction SilentlyContinue)) {
    throw "Informe o caminho do Python 3.12 com -Python."
}

New-Item -ItemType Directory -Force -Path $buildRoot, $outputPath | Out-Null

if (-not (Test-Path -LiteralPath $pythonPath)) {
    & $Python -m venv $venvPath
    if ($LASTEXITCODE -ne 0) {
        throw "Não foi possível criar o ambiente virtual de compilação."
    }
}

& $pythonPath -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) {
    throw "Não foi possível preparar o pip no ambiente de compilação."
}

& $pythonPath -m pip install pyinstaller==6.22.3 zstandard==0.26.0 ispc_texcomp==1.0.1
if ($LASTEXITCODE -ne 0) {
    throw "Não foi possível instalar o PyInstaller."
}

$version = [regex]::Match((Get-Content -LiteralPath $sourcePath -Raw), 'APP_VERSION = "([^"]+)"').Groups[1].Value
if (-not $version) { throw "Versão do instalador ausente." }
$name = "Pokemon-Pokopia-PT-BR-Installer-v$version"
$credit = Join-Path $buildRoot "credit.rgba"
& (Join-Path $PSScriptRoot "title_credit.ps1") -Version $version -Destination $credit
$workPath = Join-Path $buildRoot "work"
$specPath = Join-Path $buildRoot "spec"
New-Item -ItemType Directory -Force -Path $workPath, $specPath | Out-Null

$patch = Join-Path $PSScriptRoot "ptbr.zip"
& $pythonPath (Join-Path $PSScriptRoot "build_patch.py") $RomFS $patch $credit
if ($LASTEXITCODE -ne 0) { throw "Falha ao criar o pacote de tradução." }
$pyinstallerArgs = @(

    "-m", "PyInstaller",
    "--onefile",
    "--paths", (Join-Path $PSScriptRoot "../text-editor"),
    "--windowed",
    "--add-data", ("${patch};."),
    "--clean",
    "--noconfirm",
    "--name", $name,
    "--distpath", $outputPath,
    "--workpath", $workPath,
    "--specpath", $specPath,
    $sourcePath
)
& $pythonPath @pyinstallerArgs

if ($LASTEXITCODE -ne 0) {
    throw "A compilação do instalador falhou."
}

$exePath = Join-Path $outputPath ($name + ".exe")
if (-not (Test-Path -LiteralPath $exePath)) {
    throw "A compilação terminou sem gerar o executável esperado: $exePath"
}

Write-Output $exePath
