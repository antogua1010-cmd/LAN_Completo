@echo off
REM Host Listener Launcher - Ejecutar en la otra PC
REM Descarga y ejecuta el listener de control remoto

setlocal enabledelayedexpansion

echo.
echo ============================================================
echo SmartLAN - Host Listener
echo ============================================================
echo.

REM Verificar si Python está instalado
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python no está instalado o no está en PATH
    echo Descarga Python desde: https://www.python.org/downloads/
    echo Asegúrate de marcar "Add Python to PATH" durante la instalación
    pause
    exit /b 1
)

echo Verificando dependencias...
python -c "import socketio" >nul 2>&1
if errorlevel 1 (
    echo Instalando python-socketio y python-engineio...
    python -m pip install python-socketio python-engineio --quiet
    if errorlevel 1 (
        echo ERROR: No se pudo instalar dependencias
        pause
        exit /b 1
    )
)

echo.
echo ============================================================
echo Iniciando Host Listener...
echo Presiona Ctrl+C para detener
echo ============================================================
echo.

python host_listener.py

if errorlevel 1 (
    echo.
    echo ERROR: Problema al ejecutar el listener
    echo Asegúrate de:
    echo 1. Que el servidor (192.168.100.9:5000) está corriendo
    echo 2. Que estás en la misma red LAN
    echo 3. Que el firewall permite conexiones
    pause
)
