from pynput import mouse, keyboard
import time
import csv

acciones = []
grabando = False

def guardar_acciones():
    with open("acciones_grabadas.csv", mode="w", newline="") as archivo:
        writer = csv.writer(archivo)
        writer.writerow(["tipo", "evento", "x", "y", "tecla", "timestamp"])
        for accion in acciones:
            writer.writerow(accion)
    print("✅ Acciones guardadas en acciones_grabadas.csv")


def on_click(x, y, button, pressed):
    if grabando:
        acciones.append(["mouse", "click" if pressed else "release", x, y, "", time.time()])

def on_move(x, y):
    # if grabando:
    #     acciones.append(["mouse", "move", x, y, "", time.time()])
    pass

def on_press(key):
    global grabando
    if grabando:
        try:
            acciones.append(["keyboard", "press", "", "", key.char, time.time()])
        except AttributeError:
            acciones.append(["keyboard", "press", "", "", str(key), time.time()])
    
    if key == keyboard.Key.esc:
        detener_grabacion()
        return False  

def iniciar_grabacion():
    global grabando
    grabando = True
    print("🔴 Iniciando grabación... (presiona ESC para terminar)")

    with mouse.Listener(on_click=on_click, on_move=on_move) as mouse_listener, \
         keyboard.Listener(on_press=on_press) as keyboard_listener:
        keyboard_listener.join()
        mouse_listener.stop()

def detener_grabacion():
    global grabando
    grabando = False
    print("🛑 Grabación detenida.")
    guardar_acciones()

if __name__ == "__main__":
    iniciar_grabacion()

