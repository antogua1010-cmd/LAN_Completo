#!/usr/bin/env python3
"""
Host Listener - Ejecutar en la PC que quieres controlar
Recibe comandos via HTTP y ejecuta con pyautogui
"""

import pyautogui
import sys
from flask import Flask, request, jsonify

try:
    from flask import Flask
except ImportError:
    print("ERROR: Falta instalar Flask")
    print("Ejecuta: pip install flask")
    sys.exit(1)

# Desabilitar fail-safe de pyautogui
pyautogui.FAIL_SAFE = False

app = Flask(__name__)

@app.route('/control/mouse_move', methods=['POST'])
def mouse_move():
    try:
        data = request.get_json()
        x = data.get('x', 0)
        y = data.get('y', 0)
        pyautogui.moveTo(x, y, duration=0)
        print(f"[Host] Mouse movido a ({x}, {y})")
        return jsonify({'status': 'ok'})
    except Exception as e:
        print(f"[Host] Error: {e}")
        return jsonify({'error': str(e)}), 400

@app.route('/control/mouse_click', methods=['POST'])
def mouse_click():
    try:
        data = request.get_json()
        button = data.get('button', 'left')
        action = data.get('action', 'down')
        
        if action == 'down':
            pyautogui.mouseDown(button=button)
            print(f"[Host] Mouse {button} presionado")
        elif action == 'up':
            pyautogui.mouseUp(button=button)
            print(f"[Host] Mouse {button} soltado")
        elif action == 'double':
            pyautogui.click(button=button, clicks=2)
            print(f"[Host] Double-click {button}")
        else:
            pyautogui.click(button=button)
            print(f"[Host] Click {button}")
        
        return jsonify({'status': 'ok'})
    except Exception as e:
        print(f"[Host] Error: {e}")
        return jsonify({'error': str(e)}), 400

@app.route('/control/keyboard', methods=['POST'])
def keyboard_input():
    try:
        data = request.get_json()
        key = data.get('key', '')
        action = data.get('action', 'down')
        
        key_map = {
            'Enter': 'return',
            'Escape': 'esc',
            'Tab': 'tab',
            'Backspace': 'backspace',
            'Delete': 'delete',
            'ArrowUp': 'up',
            'ArrowDown': 'down',
            'ArrowLeft': 'left',
            'ArrowRight': 'right',
            'Control': 'ctrl',
            'Alt': 'alt',
            'Shift': 'shift',
            'Meta': 'win',
            ' ': 'space',
        }
        
        mapped_key = key_map.get(key, key)
        
        if action == 'down':
            pyautogui.keyDown(mapped_key)
            print(f"[Host] Tecla {mapped_key} presionada")
        elif action == 'up':
            pyautogui.keyUp(mapped_key)
            print(f"[Host] Tecla {mapped_key} soltada")
        
        return jsonify({'status': 'ok'})
    except Exception as e:
        print(f"[Host] Error: {e}")
        return jsonify({'error': str(e)}), 400

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

if __name__ == '__main__':
    print("\n" + "="*60)
    print("Host Control Listener")
    print("="*60)
    print(f"Escuchando en http://0.0.0.0:5001")
    print("Presiona Ctrl+C para salir\n")
    
    try:
        app.run(host='0.0.0.0', port=5001, debug=False, threaded=True)
    except KeyboardInterrupt:
        print("\n[Host] Saliendo...")
    except Exception as e:
        print(f"[Host] Error: {e}")

