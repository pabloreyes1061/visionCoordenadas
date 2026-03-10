from urls.path_urls import neps_url
from tesseract_funciones.comparar_img import *
from tesseract_funciones.interactuar_pag import simular_entrada_teclado
import time
import pyautogui
import os

user = os.getenv("NEPS_USER")
password = os.getenv("NEPS_PASS")

def proceso_neps():
    print("Llamando a neps_url()...")
    neps_url()

    print("Esperando 5 segundos...")
    time.sleep(4)
    pyautogui.click(467, 618)
    time.sleep(1)


    print("Verificando palabra en pantalla...")
    if buscar_palabra_esp(user,645, 382, 251, 61):
        pyautogui.click(967, 618)
        print("Palabra encontrada. Haciendo clic...")
    else:
        print("credenciales NO encontradas. digitando credenciales...")
        pyautogui.click(719,413)
        simular_entrada_teclado(user)
        pyautogui.click(718,491)
        simular_entrada_teclado(password)
        pyautogui.click(967, 618)

# proceso_neps()
