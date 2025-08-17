
import tkinter as tk
from tkinter import ttk
import math

# Función para dibujar un hexágono
def dibujar_hexagono(canvas, x, y, size, color):
    puntos = []
    for i in range(6):
        angulo = math.radians(60 * i + 30)  # Rotar 30° para que quede “aplanado”
        px = x + size * math.cos(angulo)
        py = y + size * math.sin(angulo)
        puntos.extend([px, py])
    canvas.create_polygon(puntos, fill=color, outline="white")

# Crear ventana principal
ventana = tk.Tk()
ventana.title("Práctica 02 Python")
ventana.geometry("520x480")

# Canvas para el fondo
canvas = tk.Canvas(ventana, width=520, height=480)
canvas.pack(fill="both", expand=True)

# Colores para el patrón de hexágonos
colores = ["#00e5e5", "#00b3b3", "#009999", "#007777"]

# Dibujar mosaico de hexágonos
size = 40  # Tamaño de los hexágonos
for row in range(0, 480, int(size * 1.5)):
    for col in range(0, 520, int(size * math.sqrt(3))):
        x = col + (size * math.sqrt(3)/2 if (row // int(size * 1.5)) % 2 else 0)
        y = row
        color = colores[(row // int(size * 1.5) + col // int(size * math.sqrt(3))) % len(colores)]
        dibujar_hexagono(canvas, x, y, size, color)

# Marco principal
frame = tk.Frame(canvas, bg="#00e5e5", bd=2, relief="groove")
frame.place(x=60, y=80, width=400, height=250)

# Etiquetas
etiqueta1 = tk.Label(frame, text="Ingrese Nombre:", bg="#00e5e5", fg="#004d4d", font=("Arial", 12))
etiqueta1.place(x=20, y=20)

etiqueta_resultado = tk.Label(frame, text="", bg="#00e5e5", fg="#004d4d", font=("Arial", 12, "bold"))
etiqueta_resultado.place(x=20, y=120)

# Entrada de texto
entrada = ttk.Entry(frame)
entrada.place(x=20, y=50, width=200)

# Botones
btn_aceptar = tk.Button(frame, text="Aceptar", command=lambda: etiqueta_resultado.config(text="Hola, {}!".format(entrada.get())),
                        bg="#00b3b3", fg="white", relief="raised")
btn_aceptar.place(x=20, y=80)

btn_cancelar = tk.Button(frame, text="Cancelar", command=lambda: [entrada.delete(0, tk.END), etiqueta_resultado.config(text="")],
                         bg="#009999", fg="white", relief="raised")
btn_cancelar.place(x=120, y=80)

ventana.mainloop()
