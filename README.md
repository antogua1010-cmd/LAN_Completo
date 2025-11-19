# SmartLAN - Control Remoto

## Configuración

### PC del Controlador (Tu PC - 192.168.100.9)

1. Asegúrate de tener Python 3 instalado.

2. Instala dependencias:

```bash
pip install -r controller/requirements.txt
```

3. Ejecuta el servidor:

```bash
python controller\controller.py
```

4. Abre el dashboard:

```
https://192.168.100.9:5000
```

### PC del Host (Otra PC - 192.168.100.8)

**Opción A: Forma Manual (Recomendado)**

1. Copia los archivos `host_listener.py` a la otra PC.

2. Abre PowerShell en esa carpeta y ejecuta:

```powershell
python host_listener.py
```

**Opción B: Forma Automática (Más fácil)**

1. Copia `iniciar_listener.bat` a la otra PC.

2. Haz doble clic en `iniciar_listener.bat`.

   - Automáticamente instalará dependencias si no las tiene.
   - Iniciará el listener que recibirá comandos de control.

## Uso

### Flujo de Control Remoto

1. **En tu PC (Controlador)**:

   - Abre `https://192.168.100.9:5000` en el navegador.
   - Haz clic en "Generar PIN" (ej: 812059).
   - Espera a que el host se conecte.

2. **En la otra PC (Host)**:

   - Abre `https://192.168.100.9:5000/ingresar` en el navegador.
   - Introduce el PIN que generaste.
   - Haz clic en "Permitir tu acceso".
   - Acepta compartir pantalla (getDisplayMedia).
   - **Importante**: Ten `iniciar_listener.bat` ejecutándose en la otra PC.

3. **En tu PC (Dashboard)**:
   - Deberías ver "Host conectado!" en el estado.
   - Haz clic en "Controlar Host".
   - Mueve el mouse en el canvas → verás que el mouse se mueve en la otra PC.
   - Escribe/clicks → se envían a la otra PC.

### Botones del Dashboard

- **Generar PIN**: Crea un nuevo código de 6 dígitos para autorizar al host.
- **Ver Pantalla**: Muestra la pantalla compartida del host.
- **Controlar Host**: Activa el control remoto (mouse + teclado).
- **Pantalla Completa**: Agranda el canvas a tamaño completo (aparece cuando host está conectado).
- **Extender Sesión**: Prolonga el tiempo de acceso.
- **Revocar Acceso**: Desconecta inmediatamente al host.

## Solución de Problemas

### El listener no se conecta

- Verifica que el servidor está corriendo (`https://192.168.100.9:5000`).
- Comprueba que ambas PCs están en la misma red LAN.
- Asegúrate de que el firewall no bloquea conexiones entre PCs.

### El mouse no se mueve en la otra PC

- Verifica que `iniciar_listener.bat` o `host_listener.py` está ejecutándose.
- Revisa que el estado dice "Host conectado!" en el dashboard.
- Asegúrate de haber hecho clic en "Controlar Host" (debe estar resaltado).

### No puedo ver la pantalla del host

- Verifica que aceptaste el permiso de `getDisplayMedia` en la otra PC.
- Prueba recargar la página `https://192.168.100.9:5000/ingresar`.
- Si falla, carga manualmente una imagen de pantalla usando el botón "Cargar imagen".

### Certificado SSL no confiable

- Es normal: el certificado es autofirmado para desarrollo.
- Haz clic en "Avanzado" → "Continuar de todos modos".

## Arquitectura

```
┌─────────────────────────────────────────────────┐
│  Tu PC (Controlador)                            │
│  ┌────────────────────────────────────────────┐ │
│  │ Browser → Dashboard (https://...:5000)     │ │
│  └────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────┐ │
│  │ Servidor Flask-SocketIO (puerto 5000)      │ │
│  └────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────┘
            ↑                           ↑
            │ WebSocket (Socket.IO)    │ HTTP (compartir pantalla)
            ↓                           ↓
┌─────────────────────────────────────────────────┐
│  Otra PC (Host)                                 │
│  ┌────────────────────────────────────────────┐ │
│  │ Browser → /ingresar (https://...:5000)     │ │
│  └────────────────────────────────────────────┘ │
│  ┌────────────────────────────────────────────┐ │
│  │ host_listener.py (Socket.IO client)        │ │
│  │ → Ejecuta pyautogui (mouse/teclado)        │ │
│  └────────────────────────────────────────────┘ │
└─────────────────────────────────────────────────┘
```

## Archivos Principales

- `controller/controller.py` - Servidor principal (Flask + SocketIO).
- `controller/templates/index.html` - Dashboard del controlador.
- `controller/templates/ingresar.html` - Página de autorización del host.
- `controller/static/js/dashboard.js` - Lógica del dashboard.
- `host_listener.py` - Cliente Socket.IO que ejecuta comandos en el host.
- `iniciar_listener.bat` - Lanzador automático para Windows.
- `server.crt` + `server.key` - Certificados SSL autofirmados.

## Notas Importantes

1. **Seguridad**: Este proyecto es para desarrollo/LAN local. Para producción, usa autenticación real y encriptación.
2. **Permisos**: Necesitas permisos de administrador para que `pyautogui` funcione correctamente.
3. **Requisitos**: Python 3.10+, conexión LAN estable.
