<#
Serve the `agent_build` folder over plain HTTP to allow the host to download the agent
without dealing with self-signed TLS certificates.

Usage (run as Administrator on the controller machine):
  PowerShell.exe -ExecutionPolicy Bypass -File .\tools\serve_agent_http.ps1

This script:
- checks for Python, opens firewall port 8000, then runs `python -m http.server 8000`
  with working directory `controller\agent_build`.

#>

Write-Host "Preparando servidor HTTP para servir agent.exe en el puerto 8000..." -ForegroundColor Cyan

$repoRoot = Resolve-Path (Join-Path (Split-Path -Parent $MyInvocation.MyCommand.Definition) "..")
$agentDir = Join-Path $repoRoot "controller\agent_build"

if (-not (Test-Path $agentDir)) {
    Write-Host "No se encontro la carpeta: $agentDir" -ForegroundColor Red
    Write-Host "Asegurate de haber compilado `agent.exe` y haberlo copiado a `controller\agent_build`." -ForegroundColor Yellow
    exit 1
}

Write-Host "Carpeta a servir: $agentDir" -ForegroundColor Green

Write-Host "Comprobando Python..." -ForegroundColor Cyan
where.exe python > $null 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "Python no encontrado en PATH. Instala Python 3.10+ o usa otra forma de servir archivos." -ForegroundColor Red
    exit 1
}

Write-Host "Abriendo puerto 8000 en el firewall (regla 'SmartLAN HTTP 8000')" -ForegroundColor Cyan
netsh advfirewall firewall add rule name="SmartLAN HTTP 8000" dir=in action=allow protocol=TCP localport=8000 | Out-Null

Write-Host "Iniciando servidor HTTP en http://0.0.0.0:8000/ (Ctrl+C para detener)" -ForegroundColor Green
Push-Location $agentDir

try {
    python -m http.server 8000
} finally {
    Pop-Location
}
