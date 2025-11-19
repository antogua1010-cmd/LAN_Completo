# Instrucciones de uso desde USB

1. Inserta el USB en la PC destino.
2. Abre el Explorador y navega a `E:\ACCESO_REMOTO\usb_payload` (sustituye E por la letra real del USB).
3. Haz clic derecho en `USB_SETUP.bat` y selecciona "Ejecutar como administrador".
   - El script copiará el proyecto a `C:\ACCESO_REMOTO`, intentará crear un entorno virtual si hay Python,
     e intentará abrir el puerto 5000 en el firewall.
4. Tras finalizar, sigue las instrucciones en pantalla para iniciar el servidor:
   - `cd C:\ACCESO_REMOTO\controller`
   - `python controller.py` o usar el `python.exe` dentro de `.venv` si fue creado.

Notas y advertencias:

- El script intenta automatizar lo mínimo necesario; puede pedir permisos de administrador.
- Si la PC destino no tiene Python, debes instalar Python 3.10+ o usar la copia del `agent.exe` para el host.
- El servidor por defecto usa HTTPS con certificado autofirmado. Para evitar problemas de TLS al descargar
  el `agent.exe`, puedes ejecutar un servidor HTTP temporal (ve instrucciones en el repo o usa el script `serve_agent_http.ps1`).
