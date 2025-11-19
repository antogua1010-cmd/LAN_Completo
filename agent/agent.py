import socketio
import pyautogui
import mss
import mss.tools
import threading
import base64
import time
import socket
import tkinter as tk
from tkinter import simpledialog, messagebox
import traceback
import os
import sys
import subprocess

# ---- Detectar IP del servidor en la LAN ----
def find_server_ip():
    """Busca el servidor SmartLAN en la LAN probando IPs comunes o usando ping."""
    try:
        # Obtener IP local de la máquina sin depender de acceso a Internet.
        # Conectar UDP a una IP no enrutable permite obtener la IP de la interfaz.
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            s.connect(("10.255.255.255", 1))
            local_ip = s.getsockname()[0]
        except Exception:
            # Fallback: intentar resolver el hostname (puede devolver 127.0.0.1)
            try:
                local_ip = socket.gethostbyname(socket.gethostname())
            except Exception:
                local_ip = None
        finally:
            s.close()
        
        # Si no logramos obtener la IP local, devolver None
        if not local_ip:
            return None

        # Extraer el prefijo de red (e.g., 192.168.100.x)
        network_prefix = ".".join(local_ip.split(".")[:-1])

        # Probar IPs en el rango (ampliado a .1 a .50 para mayor probabilidad)
        for i in range(1, 51):
            test_ip = f"{network_prefix}.{i}"
            try:
                # Intentar conectar a puerto 5000 (el servidor)
                sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                sock.settimeout(0.2)
                result = sock.connect_ex((test_ip, 5000))
                sock.close()
                if result == 0:
                    return test_ip
            except:
                pass
        
        # Si no encuentra en .1-.10, devolver None y el usuario debe especificar
        return None
    except Exception as e:
        print(f"Error detectando servidor: {e}")
        return None

# ---- Interfaz gráfica para PIN ----
root = tk.Tk()
root.withdraw()  # Oculta la ventana principal
root.attributes('-topmost', True)

# Detectar IP automáticamente
CONTROLLER_IP = find_server_ip()

if not CONTROLLER_IP:
    # Si no se detecta, pedir al usuario
    CONTROLLER_IP = simpledialog.askstring("SmartLAN Agent", "No se detectó servidor automáticamente.\n\nIngresa la IP del Dashboard:\n(Ejemplo: 192.168.100.9)")
    if not CONTROLLER_IP:
        messagebox.showerror("Error", "Debes ingresar la IP del Dashboard")
        sys.exit(1)
else:
    messagebox.showinfo("SmartLAN Agent", f"✓ Servidor encontrado en:\n{CONTROLLER_IP}")

# Pedir solo el PIN
PIN = simpledialog.askstring("SmartLAN Agent", "Ingresa el PIN del Dashboard:")

if not PIN:
    messagebox.showerror("Error", "Debes ingresar el PIN")
    sys.exit(1)

# ---- Configuración SocketIO ----

sio = socketio.Client(
    reconnection=True, 
    reconnection_attempts=10, 
    reconnection_delay=2
)

@sio.event
def connect():
    try:
        host_ip = socket.gethostbyname(socket.gethostname())
    except:
        host_ip = "Desconocida"
    
    print(f"[Host] Conectado al dashboard desde IP {host_ip}")
    sio.emit('host_connect', {'pin': PIN, 'ip': host_ip})

@sio.event
def disconnect():
    print("[Host] Desconectado del dashboard")
    messagebox.showwarning("Desconexión", "Se perdió la conexión con el dashboard")

@sio.on('mouse_move')
def on_mouse_move(data):
    try:
        pyautogui.moveTo(data['x'], data['y'])
    except Exception as e:
        print(f"Error moviendo mouse: {e}")

@sio.on('mouse_click')
def on_mouse_click(data):
    try:
        button = data.get('button', 'left')
        # If coordinates provided, click at position; otherwise click at current position
        x = data.get('x')
        y = data.get('y')
        if x is not None and y is not None:
            pyautogui.click(x=int(x), y=int(y), button=button)
        else:
            pyautogui.click(button=button)
    except Exception as e:
        print(f"Error en click: {e}")

@sio.on('keyboard_input')
def on_keyboard_input(data):
    try:
        text = data.get('text', '')
        pyautogui.typewrite(text)
    except Exception as e:
        print(f"Error escribiendo: {e}")

# ---- Enviar pantalla ----
def send_screen():
    with mss.mss() as sct:
        monitor = sct.monitors[1]
        while True:
            try:
                img = sct.grab(monitor)
                img_bytes = mss.tools.to_png(img.rgb, img.size)
                img_b64 = base64.b64encode(img_bytes).decode('utf-8')
                sio.emit('screen_update', img_b64)
                time.sleep(0.3)
            except Exception as e:
                print(f"Error capturando pantalla: {e}")
                time.sleep(1)

# Hilo para enviar pantalla
screen_thread = threading.Thread(target=send_screen)
screen_thread.daemon = True
screen_thread.start()

# ---- Conectar al dashboard ----
try:
    print(f"[Host] Intentando conectar a http://{CONTROLLER_IP}:5000")
    sio.connect(f"http://{CONTROLLER_IP}:5000", wait_timeout=10, headers={'User-Agent': 'SmartLAN-Agent'})
    print("[Host] ✓ Conectado y esperando eventos...")
    sio.wait()
except Exception as e:
    error_msg = str(e)
    print(f"[Error] {error_msg}")
    
    # Guardar traza completa a un archivo para diagnóstico
    try:
        base_dir = os.path.dirname(os.path.abspath(__file__))
        log_path = os.path.join(base_dir, 'agent_error.log')
        with open(log_path, 'w', encoding='utf-8') as f:
            f.write('Error al conectar al dashboard\n')
            f.write(f'URL: http://{CONTROLLER_IP}:5000\n')
            f.write(f'PIN: {PIN}\n')
            f.write('Traceback:\n')
            f.write(traceback.format_exc())
    except:
        pass

    messagebox.showerror(
        "Error de conexión", 
        f"No se pudo conectar a:\nhttp://{CONTROLLER_IP}:5000\n\nError: {error_msg}\n\n"
        "Verifica:\n"
        "1. El servidor está corriendo en la PC controladora\n"
        "2. La IP es correcta\n"
        "3. El PIN es correcto"
    )
    sys.exit(1)
