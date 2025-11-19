# 🎮 SmartLAN Agent - Control Total Remoto

## ¿Qué es esto?

`agent.exe` es un pequeño programa que corre en la **otra PC** y te permite **controlar 100% el sistema** desde tu PC (como AnyDesk).

---

## 📋 Pasos para usar

### **Paso 1: En la otra PC (Host)**

1. **Descarga o copia `agent.exe`** desde:

   - Tu servidor (si lo compartes): descárgalo en la otra PC
   - O copia el archivo `C:\Users\Usuario\Desktop\ACCESO REMOTO\agent\dist\agent.exe` a la otra PC

2. **Haz doble clic en `agent.exe`**

   - El agent automáticamente buscará el servidor en la LAN
   - Si lo encuentra: mostrará "✓ Servidor encontrado en: 192.168.100.X"
   - Si NO lo encuentra: te pedirá que ingrese la IP manualmente

3. **Ingresa solo el PIN**
   - Se abrirá una ventana pidiendo el PIN (ej: 305302)
   - El agent se conectará automáticamente
   - Si dice "✓ Conectado", el agente está listo

### **Paso 2: En tu PC (Controladora)**

1. **Abre PowerShell** en `C:\Users\Usuario\Desktop\ACCESO REMOTO\`

2. **Inicia el servidor:**

   ```powershell
   python controller\controller.py
   ```

3. **Abre el dashboard en tu navegador:**

   - Ve a `https://localhost:5000` (o tu IP: `https://192.168.100.9:5000`)
   - Acepta la advertencia del certificado autofirmado

4. **Genera un PIN:**

   - Haz clic en **"Generar PIN"** (ej: 305302)
   - Dale el PIN a la otra PC

5. **Cuando el agente se conecte:**
   - Verás "✓ Host conectado!" en el dashboard
   - Haz clic en **"Controlar Host"**
   - ¡Ahora puedes mover el mouse, hacer clic y escribir en la otra PC!

---

## 🎯 Comandos rápidos en la otra PC

- **Instalar Python** (si no lo tiene): descargar de python.org (no necesario para agent.exe)
- **Ejecutar agent.exe**: solo doble clic
- **Cerrar sesión**: cierra la ventana del agente

---

## 🐛 Solución de problemas

| Problema                  | Solución                                                          |
| ------------------------- | ----------------------------------------------------------------- |
| "No se puede conectar"    | Verifica que el servidor está corriendo y la IP es correcta       |
| "PIN incorrecto"          | Asegúrate de ingresar el PIN que dice el dashboard                |
| "Los clicks no funcionan" | Reinicia el agente y vuelve a generar PIN                         |
| El agente no inicia       | El servidor tal vez no está corriendo; inicia primero el servidor |

---

## ⚡ Tamaño y requisitos

- **Tamaño:** ~69 MB (todo incluido, sin dependencias externas)
- **Requisitos:** Windows 7/10/11 (64 bits)
- **No necesita instalación:** es portátil

---

## 🔐 Seguridad

- ✅ PIN requerido para conectar
- ✅ Solo funciona dentro de tu LAN
- ✅ Se desconecta al cerrar la ventana

---

## 📞 Preguntas

- ¿Puedo usar esto sin el agent.exe? Sí, con control limitado (solo navegador) — ver `INSTRUCCIONES_SIMPLE.md`
- ¿Funciona en Mac/Linux? No, `agent.exe` es solo para Windows. El servidor Flask sí funciona en cualquier OS.
