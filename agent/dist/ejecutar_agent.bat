@echo off
REM SmartLAN Agent Launcher
REM Ejecuta agent.exe con manejo de errores

setlocal enabledelayedexpansion

REM Obtener la ruta del script
cd /d "%~dp0"

echo.
echo ========================================
echo     SmartLAN Agent - Control Remoto
echo ========================================
echo.

REM Verificar que agent.exe existe
if not exist "agent.exe" (
    echo [ERROR] agent.exe no encontrado en esta carpeta.
    echo.
    echo Por favor, asegurate de que agent.exe est„ en:
    echo   %cd%\agent.exe
    echo.
    pause
    exit /b 1
)

REM Ejecutar el agente
echo [INFO] Iniciando agente...
echo.
start "" agent.exe

REM Si el agente se cierra, mostrar un mensaje
if %errorlevel% neq 0 (
    echo.
    echo [ERROR] El agente se cerr… con error: %errorlevel%
    pause
) else (
    echo.
    echo [INFO] Agente ejecutado correctamente.
)
