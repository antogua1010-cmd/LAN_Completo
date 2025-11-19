# SmartLAN - Control Remoto Simple (Solo Navegador)

## 📋 Resumen

Controla la otra PC desde tu navegador **sin instalar nada** en la máquina remota. Solo necesitas que la otra PC abra una página web.

---

## 🚀 Pasos rápidos

### En tu PC (Controladora):

1. **Abre PowerShell** en `C:\Users\Usuario\Desktop\ACCESO REMOTO\`
2. **Inicia el servidor:**
   ```powershell
   python controller\controller.py
   ```
   Verás algo como:
   ```
   SmartLAN Dashboard iniciado
   URL Local: https://localhost:5000
   URL Red:  https://192.168.43.153:5000 (red actual) - O IP:5000
   ```
3. **Abre tu dashboard:** Ve a `https://localhost:5000` en tu navegador
4. **Genera un PIN:** Haz clic en "Generar PIN" (ej: 305302)

### En la otra PC (Host/Cliente):

1. **Abre un navegador** (Chrome, Edge, Firefox, Safari)
2. **Ve a:**  https://192.168.43.153:5000/ingresar (red actual) - O IP:5000/ingresar (usa TU IP de controladora)
   - Acepta el aviso del certificado autofirmado (no es peligroso, es local)
3. **Ingresa el PIN** que generaste (ej: 305302)
4. **Haz clic en "Permitir tu acceso"**
5. **Comparte tu pantalla** cuando el navegador lo solicite
6. ¡Listo! Tu pantalla aparecerá en el dashboard

---

## 🎮 Usando el control

### En tu PC (Dashboard):

- **Genera PIN** → La otra PC lo introduce en `/ingresar`
- **Cuando el host se conecta:**
  - Verás la pantalla remota en el canvas
  - Puedes **mover el mouse** (move)
  - Puedes **hacer clic** (left, right, middle)
  - Puedes **escribir** (teclado)

### Limitaciones:

- ⚠️ Solo controlas lo que ve en el navegador de la otra PC
- ⚠️ No puedes controlar otras aplicaciones del SO (para eso necesitarías instalar un agente)
- ✅ Perfecto para: compartir pantalla, hacer presentaciones, ayuda técnica limitada

---

## 🔐 Seguridad

- **PIN de autorización:** Solo quién tenga el PIN puede autorizar
- **Certificado autofirmado:** Es seguro en LAN local
- **Sin registro:** Nada se guarda en el servidor

---

## 🐛 Troubleshooting

| Problema                      | Solución                                                                       |
| ----------------------------- | ------------------------------------------------------------------------------ |
| "No encuentra el dashboard"   | Verifica que el servidor está corriendo en tu PC y usa la IP correcta          |
| "Certificado rechazado"       | Normal con autofirmado. Acepta/continúa la advertencia del navegador           |
| "getDisplayMedia no funciona" | Usa HTTPS (debería estar automático) o carga un screenshot manualmente         |
| "Los clicks no registran"     | El servidor simula los clics localmente. Verifica que el server está corriendo |

---

