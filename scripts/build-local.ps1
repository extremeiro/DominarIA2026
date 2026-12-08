<#
.SYNOPSIS
    Build local de los documentos del libro en Windows (PDF, DOCX, EPUB, HTML).

.DESCRIPTION
    Prepara las dependencias que tools/build_book.py necesita y que no suelen
    estar instaladas en Windows, sin modificar el sistema de forma permanente:

      1. mermaid-cli (versión fija, la misma que la CI) en una caché de usuario,
         usado mediante la variable MMDC.
      2. Fuente Symbola (iconografía del PDF), extraída del paquete oficial de
         Debian y verificada con SHA-256.
      3. Para el PDF con MiKTeX: añade temporalmente la carpeta de Symbola a
         localfonts2.conf de MiKTeX y lo restaura al terminar, aunque la build
         falle.

    La lógica de build sigue siendo la de tools/build_book.py; en Linux y en la
    CI se usa scripts/build.sh y .github/actions/entorno-build.

.PARAMETER Target
    all (por defecto), docx, epub, html o pdf.

.PARAMETER ToolsDir
    Caché de herramientas. Por defecto %LOCALAPPDATA%\DominarIA2026\build-tools.

.PARAMETER Limpiar
    Borra la caché de herramientas y termina.

.EXAMPLE
    pwsh scripts/build-local.ps1
    pwsh scripts/build-local.ps1 -Target pdf
#>
[CmdletBinding()]
param(
    [ValidateSet('all', 'docx', 'epub', 'html', 'pdf')]
    [string]$Target = 'all',
    [string]$ToolsDir = (Join-Path $env:LOCALAPPDATA 'DominarIA2026\build-tools'),
    [switch]$Limpiar
)

$ErrorActionPreference = 'Stop'
$Root = Split-Path -Parent $PSScriptRoot

# Versiones fijadas (mantener alineadas con .github/actions/entorno-build).
$MermaidCliVersion = '11.16.0'
$SymbolaDebUrl     = 'https://deb.debian.org/debian/pool/main/t/ttf-ancient-fonts/fonts-symbola_2.60-5_all.deb'
$SymbolaDebSha256  = 'deecec10efa70f382f7bae63872dca6ef8c86d9e24617a5d00b0642f00fb294d'

function Write-Paso([string]$Texto) { Write-Host "==> $Texto" -ForegroundColor Cyan }

if ($Limpiar) {
    if (Test-Path $ToolsDir) { Remove-Item -Recurse -Force $ToolsDir -Confirm:$false }
    Write-Host "Caché eliminada: $ToolsDir"
    return
}

# --- Python -------------------------------------------------------------------
if (Get-Command py -ErrorAction SilentlyContinue) { $PyExe = 'py'; $PyArgs = @('-3') }
elseif (Get-Command python -ErrorAction SilentlyContinue) { $PyExe = 'python'; $PyArgs = @() }
else { throw 'No se encuentra Python 3 (py o python).' }
function Invoke-Python {
    & $PyExe @PyArgs @args
    if ($LASTEXITCODE) { throw "Python terminó con código $LASTEXITCODE" }
}

if (-not (Get-Command pandoc -ErrorAction SilentlyContinue)) { throw 'No se encuentra Pandoc.' }
New-Item -ItemType Directory -Force $ToolsDir | Out-Null

# --- 1. mermaid-cli -------------------------------------------------------------
Write-Paso "mermaid-cli $MermaidCliVersion"
$mmdc = Join-Path $ToolsDir 'node_modules\.bin\mmdc.cmd'
$instalada = if (Test-Path $mmdc) { (& $mmdc --version 2>$null | Select-Object -Last 1) } else { '' }
if ($instalada -ne $MermaidCliVersion) {
    if (-not (Get-Command npm -ErrorAction SilentlyContinue)) { throw 'No se encuentra npm (Node.js).' }
    if (-not (Test-Path (Join-Path $ToolsDir 'package.json'))) {
        Push-Location $ToolsDir; try { npm init -y | Out-Null } finally { Pop-Location }
    }
    npm install --prefix $ToolsDir --no-audit --no-fund "@mermaid-js/mermaid-cli@$MermaidCliVersion"
    if ($LASTEXITCODE) { throw 'Falló la instalación de mermaid-cli.' }
}
$env:MMDC = $mmdc

# --- 2. Motor PDF y fuentes -----------------------------------------------------
$necesitaPdf = $Target -in @('all', 'pdf')
$localfonts = $null; $copiaLocalfonts = $null

try {
    if ($necesitaPdf) {
        Write-Paso 'Motor PDF y fuentes'
        $xelatex = Get-Command xelatex -ErrorAction SilentlyContinue
        $tectonic = Get-Command tectonic -ErrorAction SilentlyContinue
        if (-not $xelatex -and -not $tectonic) { throw 'No se encuentra tectonic ni xelatex (MiKTeX).' }

        $fcMatch = Get-Command fc-match -ErrorAction SilentlyContinue
        $tieneSymbola = $fcMatch -and ((& fc-match Symbola 2>$null) -match 'Symbola')
        if ($tectonic -and -not $xelatex) {
            Write-Host 'Tectonic: se usan las fuentes del sistema. Si falta Symbola o DejaVu, instálalas.'
        }
        elseif (-not $tieneSymbola) {
            $fuentes = Join-Path $ToolsDir 'fuentes'
            if (-not (Get-ChildItem $fuentes -Filter 'Symbola*' -ErrorAction SilentlyContinue)) {
                $deb = Join-Path $ToolsDir 'fonts-symbola.deb'
                Invoke-WebRequest -Uri $SymbolaDebUrl -OutFile $deb -UseBasicParsing
                $hash = (Get-FileHash $deb -Algorithm SHA256).Hash.ToLowerInvariant()
                if ($hash -ne $SymbolaDebSha256) {
                    Remove-Item $deb -Force -Confirm:$false
                    throw "SHA-256 inesperado para fonts-symbola: $hash"
                }
                Invoke-Python (Join-Path $Root 'tools\extraer_fuente_deb.py') $deb $fuentes
            }
            # MiKTeX no lee FONTCONFIG_FILE: se usa su fichero de carpetas locales.
            $localfonts = Join-Path $env:APPDATA 'MiKTeX\fontconfig\config\localfonts2.conf'
            if (-not (Test-Path $localfonts)) { throw "No se encuentra $localfonts (¿MiKTeX instalado?)." }
            $copiaLocalfonts = Join-Path $ToolsDir 'localfonts2.conf.original'
            Copy-Item $localfonts $copiaLocalfonts -Force
            Set-Content -Path $localfonts -Encoding utf8 -Value @(
                '<?xml version="1.0"?>', '<fontconfig>', "<dir>$fuentes</dir>", '</fontconfig>')
            & fc-cache -f 2>$null | Out-Null
            if (-not ((& fc-match Symbola 2>$null) -match 'Symbola')) { throw 'MiKTeX no detecta la fuente Symbola.' }
            Write-Host 'Symbola disponible temporalmente para MiKTeX.'
        }
        else {
            Write-Host 'Symbola ya está disponible en el sistema.'
        }
    }

    # --- 3. Build -----------------------------------------------------------------
    Write-Paso "tools/build_book.py $Target"
    $env:PYTHONIOENCODING = 'utf-8'
    Push-Location $Root
    try { Invoke-Python 'tools\build_book.py' $Target } finally { Pop-Location }
    Write-Host "`nDocumentos en $(Join-Path $Root 'exports')" -ForegroundColor Green
}
finally {
    if ($copiaLocalfonts -and (Test-Path $copiaLocalfonts)) {
        Copy-Item $copiaLocalfonts $localfonts -Force
        & fc-cache -f 2>$null | Out-Null
        Write-Host 'Configuración de fuentes de MiKTeX restaurada.'
    }
}
