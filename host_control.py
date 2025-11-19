#!/usr/bin/env python3
"""
Host Control Server
Ejecuta en la otra PC para recibir comandos de control remoto vía HTTP
"""

import pyautogui
import time
from flask import Flask, request, jsonify

app = Flask(__name__)

# Desabilitar seguridad para CORS
pyautogui.FAIL_SAFE = False

@app.route('/control/mouse_move', methods=['POST'])
def mouse_move():
    try:
        data = request.get_json()
        x = data.get('x', 0)
        y = data.get('y', 0)
        pyautogui.moveTo(x, y, duration=0)
        return jsonify({'status': 'ok'})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/control/mouse_click', methods=['POST'])
def mouse_click():
    try:
        data = request.get_json()
        button = data.get('button', 'left')
        action = data.get('action', 'down')
        
        if action == 'down':
            pyautogui.mouseDown(button=button)
        elif action == 'up':
            pyautogui.mouseUp(button=button)
        elif action == 'double':
            pyautogui.click(button=button, clicks=2)
        else:
            pyautogui.click(button=button)
        
        return jsonify({'status': 'ok'})
    except Exception as e:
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
        elif action == 'up':
            pyautogui.keyUp(mapped_key)
        
        return jsonify({'status': 'ok'})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'ok', 'message': 'Host Control Server corriendo'})

if __name__ == '__main__':
    print("\n" + "="*50)
    print("Host Control Server iniciado")
    print("Escuchando en http://localhost:5001")
    print("="*50 + "\n")
    app.run(host='0.0.0.0', port=5001, debug=False)
