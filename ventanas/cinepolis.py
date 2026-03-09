import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk

def procesar():
    try:
        cant_compradores = int(entry_compradores.get())
        cant_boletos = int(entry_boletos.get())
        usa_cineco = var_cineco.get()
        
        precio_boleto = 12
        max_permitido = cant_compradores * 7
        
        if cant_boletos > max_permitido:
            messagebox.showwarning("Límite", f"Máximo 7 boletos por persona.\nPara {cant_compradores} personas el límite es {max_permitido}.")
            return

        total_bruto = cant_boletos * precio_boleto
        descuento = 0
        if cant_boletos > 5:
            descuento = total_bruto * 0.15
        elif 3 <= cant_boletos <= 5:
            descuento = total_bruto * 0.10
        
        subtotal = total_bruto - descuento
        if usa_cineco == "Si":
            subtotal *= 0.90
        
        label_total_pagar.config(text=f"${subtotal:.2f}")
    except ValueError:
        messagebox.showerror("Error", "Ingrese valores numéricos válidos.")

root = tk.Tk()
root.title("Cinépolis - La Capital del Cine")
root.geometry("450x350")

color_cinepolis = "#001d51"

# Intentar cargar fondo
try:
    img = Image.open("fondo.jpg")
    img = img.resize((450, 350), Image.Resampling.LANCZOS)
    bg_image = ImageTk.PhotoImage(img)
    label_bg = tk.Label(root, image=bg_image)
    label_bg.place(x=0, y=0, relwidth=1, relheight=1)
except:
    root.configure(bg=color_cinepolis)

estilo = {"bg": color_cinepolis, "fg": "white"}

# --- ESTRUCTURA LIMPIA (SIN TÍTULOS NI BORDES) ---

# Entradas
frame_entradas = tk.Frame(root, bg=color_cinepolis)
frame_entradas.place(x=20, y=20, width=220, height=180)

tk.Label(frame_entradas, text="Nombre", **estilo).grid(row=0, column=0, padx=5, pady=5)
entry_nombre = tk.Entry(frame_entradas)
entry_nombre.grid(row=0, column=1)

tk.Label(frame_entradas, text="Compradores", **estilo).grid(row=1, column=0, padx=5, pady=5)
entry_compradores = tk.Entry(frame_entradas, width=5)
entry_compradores.grid(row=1, column=1)

tk.Label(frame_entradas, text="Cineco", **estilo).grid(row=2, column=0, padx=5, pady=5)
var_cineco = tk.StringVar(value="No")
tk.Radiobutton(frame_entradas, text="Si", variable=var_cineco, value="Si", **estilo, selectcolor=color_cinepolis).grid(row=2, column=1, sticky="w")
tk.Radiobutton(frame_entradas, text="No", variable=var_cineco, value="No", **estilo, selectcolor=color_cinepolis).grid(row=2, column=1, sticky="e")

tk.Label(frame_entradas, text="Boletos", **estilo).grid(row=3, column=0, padx=5, pady=5)
entry_boletos = tk.Entry(frame_entradas, width=5)
entry_boletos.grid(row=3, column=1)

# Salidas
frame_salidas = tk.Frame(root, bg=color_cinepolis)
frame_salidas.place(x=260, y=20, width=160, height=80)
tk.Label(frame_salidas, text="Total a Pagar", **estilo).pack()
label_total_pagar = tk.Label(frame_salidas, text="$0.00", width=15)
label_total_pagar.pack(pady=5)

# Acciones
frame_acciones = tk.Frame(root, bg=color_cinepolis)
frame_acciones.place(x=120, y=210, width=200, height=80)
btn_procesar = tk.Button(frame_acciones, text="Procesar", command=procesar)
btn_procesar.grid(row=0, column=0, padx=20, pady=10)
btn_salir = tk.Button(frame_acciones, text="Salir", command=root.quit)
btn_salir.grid(row=0, column=1, padx=20, pady=10)

root.mainloop()