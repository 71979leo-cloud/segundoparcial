import tkinter as tk
from tkinter import messagebox

def sumar():
    try:
        num1=float(entrada1.get())
        num2=float(entrada2.get())
        resultado= num1 + num2
        etiqueta_resultado.config(text=f"Resultado: {resultado}")
    except ValueError:
        messagebox.showerror("Error", "Por favor ingresa numeros validos")

#crear menu principal
ventana= tk.Tk()
ventana.title("calculadora de suma")
ventana.geometry("300x200")

#etiquetas y entradas
tk.Label(ventana, text="Primer Numero:").pack(pady=5)
entrada1=tk.Entry(ventana)
entrada1.pack()

tk.Label(ventana, text="Segundo Numero:").pack(pady=5)
entrada2=tk.Entry(ventana)
entrada2.pack()

#boton para sumar 
tk.Button(ventana, text="sumar", command=sumar).pack(pady=10)
#Etiqueta para mostrar resultado 
etiqueta_resultado= tk.Label(ventana, text="Resultado: ")
etiqueta_resultado.pack()

#Ejecutar la aplicacion 
ventana.mainloop()
