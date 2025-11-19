<#
Prepara y copia el proyecto actual a una unidad USB.
Uso: ejecutar desde la raíz del repo en PowerShell (Windows PowerShell 5.1):
  .\tools\prepare_usb.ps1

El script pedirá la letra de unidad del USB (por ejemplo `E`) y copiará
todo el contenido del repo a `E:\ACCESO_REMOTO`.
#>
param()

Write-Host "Preparando copia del proyecto al USB..." -ForegroundColor Cyan

$scriptRoot = Split-Path -Parent $MyInvocation.MyCommand.Definition
$repoRoot = Resolve-Path (Join-Path $scriptRoot "..")

Write-Host "Repo root: $repoRoot"

$drive = Read-Host "Introduce la letra de la unidad USB (ej: E)"
if (-not $drive) { Write-Host "Letra de unidad no proporcionada. Abortando." -ForegroundColor Red; exit 1 }

$targetRoot = "$($drive.ToUpper()):\ACCESO_REMOTO"
if (-not (Test-Path "$($drive.ToUpper()):\")) { Write-Host "No se detecta la unidad $drive:. Comprueba el USB y vuelve a intentarlo." -ForegroundColor Red; exit 1 }

if (Test-Path $targetRoot) {
    Write-Host "La carpeta $targetRoot ya existe. Se renombrará con sufijo _old." -ForegroundColor Yellow
    Rename-Item -Path $targetRoot -NewName "ACCESO_REMOTO_old_$(Get-Date -Format yyyyMMddHHmmss)"
}

Write-Host "Copiando archivos al USB (esto puede tardar)..." -ForegroundColor Cyan
Copy-Item -Path (Join-Path $repoRoot "*") -Destination $targetRoot -Recurse -Force -ErrorAction Stop

Write-Host "Copiado completado en: $targetRoot" -ForegroundColor Green
Write-Host "El USB contiene un archivo `USB_SETUP.bat` dentro de la carpeta `usb_payload`." -ForegroundColor Green
Write-Host "En la otra PC: inserta el USB y ejecuta `E:\ACCESO_REMOTO\usb_payload\USB_SETUP.bat` como administrador." -ForegroundColor Cyan

exit 0
