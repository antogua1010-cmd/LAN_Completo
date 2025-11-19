@echo off
REM USB setup batch para preparar la otra PC como controlador
REM Ejecutar COMO ADMINISTRADOR desde el USB: E:\ACCESO_REMOTO\usb_payload\USB_SETUP.bat

SETLOCAL ENABLEDELAYEDEXPANSION
echo Preparando la PC destino...

REM 1) Copiar proyecto al disco local (C:\ACCESO_REMOTO)
if exist "C:\ACCESO_REMOTO" (
  echo Existe C:\ACCESO_REMOTO - renombrando a C:\ACCESO_REMOTO_old_%date:~10,4%%date:~4,2%%date:~7,2%_%time:~0,2%%time:~3,2%%time:~6,2%
  ren "C:\ACCESO_REMOTO" "ACCESO_REMOTO_old_%date:~10,4%%date:~4,2%%date:~7,2%_%time:~0,2%%time:~3,2%%time:~6,2%"
)
xcopy "%~d0\ACCESO_REMOTO" "C:\ACCESO_REMOTO" /E /I /H /Y

REM 2) Crear entorno virtual e instalar dependencias (si hay Python)
where python >nul 2>&1
IF %ERRORLEVEL% EQU 0 (
  echo Python detectado: creando entorno virtual
  python -m venv "C:\ACCESO_REMOTO\.venv"
  call "C:\ACCESO_REMOTO\.venv\Scripts\activate.bat"
  if exist "C:\ACCESO_REMOTO\requirements.txt" (
    echo Instalando dependencias...
    pip install -r "C:\ACCESO_REMOTO\requirements.txt"
  ) else (
    echo No se encontro requirements.txt, saltando instalacion.
  )
  call "C:\ACCESO_REMOTO\.venv\Scripts\deactivate.bat"
) ELSE (
  echo Python no detectado. Para ejecutar el servidor es necesario instalar Python 3.10+.
)

REM 3) Sugerencia: abrir el firewall para el puerto 5000
echo Abriendo puerto 5000 TCP en el firewall (requiere permisos de administrador)
netsh advfirewall firewall add rule name="SmartLAN 5000" dir=in action=allow protocol=TCP localport=5000 >nul 2>&1

echo Hecho. Para iniciar el servidor en esta PC:
echo    cd C:\ACCESO_REMOTO\controller
echo    C:\ACCESO_REMOTO\.venv\Scripts\python.exe controller.py  (si creo el .venv)
echo o
echo    python controller\controller.py

pause
