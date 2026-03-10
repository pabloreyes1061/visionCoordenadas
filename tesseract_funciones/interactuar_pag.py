from pynput.keyboard import Key, Controller
import time

keyboard = Controller()

def simular_entrada_teclado(texto: str):
    """Simula la entrada de teclado escribiendo el texto dado."""
    time.sleep(2)
    for caracter in texto:
        keyboard.type(caracter)

def teclas_esp(tecla):
    tecla_str = str(tecla)
    with keyboard.pressed(Key.ctrl):
        keyboard.press(tecla_str)
        keyboard.release(tecla_str)



def presionar_tecla(tecla: str, n_veces: int = 1, retardo: float = 0.1):
    """
    Presiona la tecla especificada un número determinado de veces.
    
    Parámetros:
    - tecla: nombre de la tecla (por ejemplo, "esc", "enter", "a")
    - n_veces: cuántas veces presionar la tecla (por defecto 1)
    - retardo: tiempo en segundos entre cada pulsación (por defecto 0.1s)
    """
    # Diccionario para teclas especiales
    teclas_especiales = {
        "esc": Key.esc,
        "enter": Key.enter,
        "space": Key.space,
        "tab": Key.tab,
        "shift": Key.shift,
        "ctrl": Key.ctrl,
        "alt": Key.alt,
        "backspace": Key.backspace,
        "delete": Key.delete,
        "up": Key.up,
        "down": Key.down,
        "left": Key.left,
        "right": Key.right
    }

    tecla_obj = teclas_especiales.get(tecla.lower(), tecla)  # usa el string si no es especial

    for _ in range(n_veces):
        keyboard.press(tecla_obj)
        keyboard.release(tecla_obj)
        time.sleep(retardo)

