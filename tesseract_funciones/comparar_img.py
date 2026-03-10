import cv2
import numpy as np
import pyautogui
import re
import time
import pytesseract

# Si estás en Windows y Tesseract no está en PATH:
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'


def buscar_img_click(url:str, x, y, w, h):

    """
    realiza verificacion IMG VAR = URL, compar imagenes si hay un umbral de coincidencia realiza un click
    """

    template = cv2.imread(url, cv2.IMREAD_COLOR)
    template_h, template_w = template.shape[:2]

    umbral = 0.8  # Umbral de similitud

    print("🔍 Buscando imagen...")

    while True:
        # Capturar solo esa zona de la pantalla
        captura = pyautogui.screenshot(region=(x, y, w, h))
        zona = cv2.cvtColor(np.array(captura), cv2.COLOR_RGB2BGR)

        # Buscar coincidencias en la zona capturada
        resultado = cv2.matchTemplate(zona, template, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(resultado)

        if max_val >= umbral:
            centro_x = x + w // 2
            centro_y = y + h // 2  
            print("✅ Imagen encontrada en la zona especificada.")
            pyautogui.click(float(centro_x), float(centro_y))
            break
        else:
            print("❌ Imagen NO encontrada. Reintentando en 1 segundo...")
            time.sleep(2)


def buscar_img_ver(url:str,x,y,w,h):  # verifica si existe la imagen en las coordenadas

    """
        verifica si existe la imagen VAR = URL, en las coordenadas / solo compara IMG
    """

    template = cv2.imread(url, cv2.IMREAD_COLOR)
    template_h, template_w = template.shape[:2]

    umbral = 0.8  # Umbral de similitud

    print("🔍 Buscando imagen...")
    while True:
        # Capturar solo esa zona de la pantalla
        captura = pyautogui.screenshot(region=(x, y, w, h))
        zona = cv2.cvtColor(np.array(captura), cv2.COLOR_RGB2BGR)

        # Buscar coincidencias en la zona capturada
        resultado = cv2.matchTemplate(zona, template, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(resultado)

        if max_val >= umbral:
            print("✅ Imagen encontrada en la zona especificada.")
            return True
            
        else:
            print("❌ Imagen NO encontrada. Reintentando en 1 segundo...")
            time.sleep(2)
            return False


def buscar_palabra_click(x, y, w, h): # palabra encontrada y presiona click en coordenadas centro /2

    """
       realiza la busqueda de palabra y si es encontrada presiona click en coordenadas centro /2,coordenadas especificas
    """

    patron = r"[a-zA-Z0-9]+"  #expresion regulkar

    print(f"🔍 Buscando coincidencias con el patrón: '{patron}'...")

    while True:
        captura = pyautogui.screenshot(region=(x, y, w, h))
        imagen = cv2.cvtColor(np.array(captura), cv2.COLOR_RGB2BGR)

        gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
        texto_detectado = pytesseract.image_to_string(gris)

        print("📄 Texto detectado:", texto_detectado.strip())

        
        coincidencia = re.search(patron, texto_detectado)

        if coincidencia:
            palabra_encontrada = coincidencia.group()
            centro_x = x + w // 2
            centro_y = y + h // 2
            print(f"✅ Palabra encontrada: '{palabra_encontrada}'")
            pyautogui.click(centro_x, centro_y)
            return True
        else:
            print("❌ No se encontró ninguna palabra. Reintentando en 1 segundo...")
            time.sleep(2)

def buscar_palabra_ver(x, y, w, h): # busca cualquier tipo de palabra por medio de una expresion regular

    """
        busca una palabra usando una expresion regular como base, coordenadas especificas
    """

    patron = r"[a-zA-Z0-9]+"  #expresion regulkar

    print(f"🔍 Buscando coincidencias con el patrón: '{patron}'...")

    while True:
        captura = pyautogui.screenshot(region=(x, y, w, h))
        imagen = cv2.cvtColor(np.array(captura), cv2.COLOR_RGB2BGR)

        gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
        texto_detectado = pytesseract.image_to_string(gris)

        print("📄 Texto detectado:", texto_detectado.strip())

        
        coincidencia = re.search(patron, texto_detectado)

        if coincidencia:
            palabra_encontrada = coincidencia.group()
            print(f"✅ Palabra encontrada: '{palabra_encontrada}'")
            return True
        else:
            print("❌ No se encontró ninguna palabra. Reintentando en 1 segundo...")
            time.sleep(2)


def buscar_palabra_esp(palabra:str,x, y, w, h): #busca el tipo de palabra especifica

    """
    busca la palabra especifica VAR en las coordenadas especificas
    """

    patron = palabra  

    print(f"🔍 Buscando coincidencias con el patrón: '{patron}'...")

    while True:
        captura = pyautogui.screenshot(region=(x, y, w, h))
        imagen = cv2.cvtColor(np.array(captura), cv2.COLOR_RGB2BGR)

        gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
        texto_detectado = pytesseract.image_to_string(gris)

        print("📄 Texto detectado:", texto_detectado.strip())

        
        coincidencia = re.search(patron, texto_detectado)

        if coincidencia:
            palabra_encontrada = coincidencia.group()
            print(f"✅ Palabra encontrada: '{palabra_encontrada}'")
            return True
        else:
            return False