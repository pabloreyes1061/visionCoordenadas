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

time.sleep(4)
teclas_esp(1)