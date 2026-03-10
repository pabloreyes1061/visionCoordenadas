from urls.path_urls import aic_url
from tesseract_funciones.comparar_img import *
from tesseract_funciones.interactuar_pag import simular_entrada_teclado,teclas_esp
import time
import pyautogui
import os
import webbrowser



# user = os.getenv("AIC_USER")
# password = os.getenv("AIC_PASS")


user = "817005385.1"
password = "CFB817005385**"

def proceso_aic_login():
    print("Llamando a aic_url()...")
    aic_url()

    print("Esperando 5 segundos...")
    time.sleep(4)
    pyautogui.click(467, 618)  # autoclick al azar
    time.sleep(1)

    while True:

        print("Verificando palabra en pantalla...")
        if buscar_palabra_esp(user, 1069, 382, 139, 39):
            pyautogui.click(1133, 537)
            print("Palabra encontrada. Haciendo clic...")
            break  # Salir del bucle al detectar login
        else:
            print("Credenciales NO encontradas. Digitando credenciales...")
            pyautogui.click(1130, 401)
            simular_entrada_teclado(user)
            pyautogui.click(1115, 444)
            simular_entrada_teclado(password)
            pyautogui.click(1131, 537)

            print("Esperando a que cargue la sesión...")
            time.sleep(5)  # Da tiempo para que el sistema actualice la pantalla
        if buscar_palabra_esp("boxalud",553, 137,282,77):
            print("entrando if boxalud")
            return

def proceso_aic_excel():
    print("proceso_aic_excel--------------------------------------")
    if buscar_palabra_ver(553, 137,282,77):#coordenadas boxsalud
        print("Palabra encontrada.")
        url = "https://salud.aicsalud.org.co/Externo/BoxaludExterno/CuentasMedicas/CuentasMedicasGestionar"
        webbrowser.open(url)
        
    else:
        print("credenciales NO b . digitando credenciales...")


proceso_aic_login()
proceso_aic_excel()