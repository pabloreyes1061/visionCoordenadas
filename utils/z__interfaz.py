import tkinter as tk
from tkinter import messagebox
import threading
from z__grabador import iniciar_grabacion
from z__reproductor import reproducir_acciones

# Funciones de cada botón
def grabar():
    hilo = threading.Thread(target=iniciar_grabacion)
    hilo.start()

def reproducir():
    hilo = threading.Thread(target=reproducir_acciones)
    hilo.start()

def castigar():
    print("❌ Castigo aplicado a la IA.")

def recompensar():
    print("✅ Recompensa otorgada a la IA.")

def resetear():
    print("🔁 Sistema reiniciado.")

# Crear la ventana principal
ventana = tk.Tk()
ventana.title("Entrenador de IA por Imitación")
ventana.geometry("400x300")

# Crear botones
boton_grabar = tk.Button(ventana, text="Grabar", command=grabar, bg="red", fg="white", height=2, width=20)
boton_reproducir = tk.Button(ventana, text="Reproducir", command=reproducir, bg="blue", fg="white", height=2, width=20)
boton_castigar = tk.Button(ventana, text="Castigo", command=castigar, bg="black", fg="white", height=2, width=20)
boton_recompensar = tk.Button(ventana, text="Recompensa", command=recompensar, bg="green", fg="white", height=2, width=20)
boton_resetear = tk.Button(ventana, text="Resetear", command=resetear, bg="gray", fg="white", height=2, width=20)

# Posicionar los botones
boton_grabar.pack(pady=5)
boton_reproducir.pack(pady=5)
boton_castigar.pack(pady=5)
boton_recompensar.pack(pady=5)
boton_resetear.pack(pady=5)

# Iniciar la interfaz
ventana.mainloop()
