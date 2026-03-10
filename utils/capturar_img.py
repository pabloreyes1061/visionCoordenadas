import pyautogui


def calcular_dimensiones(x1, y1, x2, y2):

    """"
    1. se toman coordenadas por medio de z__interfaz.py 
    2. se ingresan coordenadas en capturar_img.py para captura.
    3. las coordenadas son las que se deben comparar en las funciones tesseract_funciones\comparar_img.py
    """
    
    ancho = x2 - x1
    alto = y2 - y1
    centro_x = x1 + ancho // 2
    centro_y = y1 + alto // 2

    x= x1
    y=y1
    w=ancho
    h=alto

    pyautogui.screenshot("image.png", region=(x, y, w, h))
    print(f"Coordenada superior izquierda: ({x1}, {y1})")
    print(f"Ancho: {ancho} px")
    print(f"Alto: {alto} px")
    print(f"Punto medio del recuadro: ({centro_x}, {centro_y})")

# Ejemplo con tus datos
calcular_dimensiones(553,137,835,214)
