import tkinter as tk
import ctypes
# ctypes.windll.shcore.SetProcessDpiAwareness(1)  # Corrige el DPI


# Coordenadas de la región (x, y, ancho, alto)
x, y, w, h = 260, 258, 788, 448  # <-- Cámbialo por tus coordenadas

# Crear ventana sin bordes, arriba de todo
ventana = tk.Tk()
ventana.overrideredirect(True)  # Quita borde
ventana.attributes("-topmost", True)  # Siempre arriba
ventana.attributes("-alpha", 0.4)  # Transparencia

# Posicionar la ventana en la zona dada
ventana.geometry(f"{w}x{h}+{x}+{y}")

# Crear canvas para dibujar el borde rojo
canvas = tk.Canvas(ventana, width=w, height=h)
canvas.pack()
canvas.create_rectangle(0, 0, w, h, outline="red", width=4)

# Cerrar al presionar cualquier tecla o clic
ventana.bind("<Key>", lambda e: ventana.destroy())
ventana.bind("<Button-1>", lambda e: ventana.destroy())

ventana.mainloop()
