import pyautogui
from pynput import keyboard
import csv
import time

kb = keyboard.Controller()

def reproducir_acciones():
    with open("acciones_grabadas.csv", mode="r") as archivo:
        reader = csv.DictReader(archivo)
        acciones = list(reader)

    print("▶️ Reproduciendo acciones...")
    tiempo_inicial = float(acciones[0]["timestamp"])

    for i, accion in enumerate(acciones):
        tipo = accion["tipo"]
        evento = accion["evento"]
        x = accion["x"]
        y = accion["y"]
        tecla = accion["tecla"]
        timestamp = float(accion["timestamp"])

        # Delay proporcional
        if i > 0:
            delay = timestamp - float(acciones[i - 1]["timestamp"])
            time.sleep(delay)

        if tipo == "mouse":
            if evento == "move":
                pyautogui.moveTo(float(x), float(y))
            elif evento == "click":
                pyautogui.click(float(x), float(y))
        elif tipo == "keyboard" and evento == "press":
            if tecla.startswith("Key."):
                key_name = tecla.split(".")[1]
                try:
                    key = getattr(keyboard.Key, key_name)
                    kb.press(key)
                    kb.release(key)
                except AttributeError:
                    print(f"⚠️ Tecla especial no reconocida: {tecla}")
            else:
                pyautogui.write(tecla)

    print("✅ Reproducción terminada.")
