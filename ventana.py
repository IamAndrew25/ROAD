import tkinter as tk
from tkinter import messagebox
import registro_db as registro
from trabajo import Trabajo

def guardar():
    titulo = entrada_titulo.get()
    tipo = entrada_tipo.get()
    try:
        ano = int(entrada_ano.get())
    except ValueError:
        messagebox.showerror("Error", "El año debe ser un número")
        return
    descripcion = entrada_descripcion.get("1.0", "end").strip()
    trabajo = Trabajo(titulo, tipo, ano, descripcion)
    registro.agregar_trabajo(trabajo.to_dict())
    messagebox.showinfo("Listo", "Trabajo guardado")
    entrada_titulo.delete(0, "end")
    entrada_tipo.delete(0, "end")
    entrada_ano.delete(0, "end")
    entrada_descripcion.delete("1.0", "end")

def mostrar():
    lista.delete(0, "end")
    for t in registro.cargar_trabajos():
        lista.insert("end", f"{t['titulo']} - {t['ano']}")

ventana = tk.Tk()
ventana.title("Registro de trabajos")
ventana.columnconfigure(1, weight=1)
ventana.rowconfigure(3, weight=1)
ventana.rowconfigure(6, weight=1)

tk.Label(ventana, text="Título:").grid(row=0, column=0)
entrada_titulo = tk.Entry(ventana, relief="solid", bd=1)
entrada_titulo.grid(row=0, column=1, sticky="ew")

tk.Label(ventana, text="Tipo:").grid(row=1, column=0)
entrada_tipo = tk.Entry(ventana, relief="solid", bd=1)
entrada_tipo.grid(row=1, column=1, sticky="ew")

tk.Label(ventana, text="Año:").grid(row=2, column=0)
entrada_ano = tk.Entry(ventana, relief="solid", bd=1)
entrada_ano.grid(row=2, column=1, sticky="ew")

tk.Label(ventana, text="Descripción:").grid(row=3, column=0)
entrada_descripcion = tk.Text(ventana, height=5, relief="solid", bd=1)
entrada_descripcion.grid(row=3, column=1, sticky="nsew")

boton = tk.Button(ventana, text="Guardar", command=guardar)
boton.grid(row=4, column=1)

tk.Button(ventana, text="Mostrar", command=mostrar).grid(row=5, column=1)

lista = tk.Listbox(ventana, height=8)
lista.grid(row=6, column=0, columnspan=2, sticky="nsew")

ventana.mainloop()

