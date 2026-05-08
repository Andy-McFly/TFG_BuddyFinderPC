import tkinter as tk
from tkinter import messagebox
import requests
import random
import string

BASE_URL = "http://localhost:8080"
COLOR_PRINCIPAL = "#4a2b00"
COLOR_SECUNDARIO = "#f3e4cc"
COLOR_BOTON = "#FF9800"

def centrar_ventana(ventana, ancho, alto):
    pantalla_ancho = ventana.winfo_screenwidth()
    pantalla_alto = ventana.winfo_screenheight()
    x = (pantalla_ancho // 2) - (ancho // 2)
    y = (pantalla_alto // 2) - (alto // 2)
    ventana.geometry(str(ancho) + "x" + str(alto) + "+" + str(x) + "+" + str(y))
    ventana.resizable(False, False)

def generar_password():
    caracteres = string.ascii_letters + string.digits
    password = ""
    password += password.join(random.choice(caracteres) for _ in range(8))
    return password

def abrir_alta_refugio(principal):
    ventana = tk.Toplevel()
    ventana.configure(bg=COLOR_SECUNDARIO)
    centrar_ventana(ventana, 500, 560)

    titulo = tk.Label(
        ventana,
        text="Nuevo Refugio",
        bg=COLOR_SECUNDARIO,
        fg=COLOR_PRINCIPAL,
        font=("Calibri", 18, "bold")
    )
    titulo.pack(pady=(20,10))

    campos = {}
    etiquetas = [
        ("Nombre", "nombreRefugio"),
        ("Ciudad", "ciudadRefugio"),
        ("Email", "emailRefugio"),
        ("Teléfono", "telefonoRefugio"),
        ("Dirección", "direccionRefugio")
    ]

    for texto, clave in etiquetas:
        frame = tk.Frame(ventana, bg=COLOR_SECUNDARIO)
        frame.pack(pady=6)

        label = tk.Label(
            frame,
            text=texto + ":",
            bg=COLOR_SECUNDARIO,
            fg=COLOR_PRINCIPAL,
            font=("Calibri", 13)
        )
        label.pack()

        entry = tk.Entry(frame, width=35, font=("Calibri", 13))
        entry.pack()
        campos[clave] = entry

    def guardar_refugio():
        datos = {}
        for clave in campos:
            valor = campos[clave].get().strip()
            if valor == "":
                messagebox.showerror("Error", "Todos los campos son obligatorios")
                return
            datos[clave] = valor

        password_provisional = generar_password()
        datos["passwordRefugio"] = password_provisional
        datos["primerLogin"] = True

        try:
            response = requests.post(BASE_URL + "/refugios", json=datos)

            if response.status_code == 200:
                messagebox.showinfo("Refugio creado", "Refugio registrado correctamente.\n\n" + "Contraseña provisional:\n" + password_provisional)
                volver()
            else:
                messagebox.showerror("Error", "Email duplicado")

        except:
            messagebox.showerror("Error", "Servidor no disponible")

    def volver():
        ventana.destroy()
        principal.deiconify()

    ventana.protocol("WM_DELETE_WINDOW", volver)

    boton_guardar = tk.Button(
        ventana,
        text="Crear Refugio",
        command=guardar_refugio,
        bg=COLOR_BOTON,
        fg=COLOR_PRINCIPAL,
        font=("Calibri", 13, "bold"),
        width=20
    )
    boton_guardar.pack(pady=20)

    boton_volver = tk.Button(
        ventana,
        text="Cancelar",
        command=volver,
        bg=COLOR_PRINCIPAL,
        fg=COLOR_BOTON,
        font=("Calibri", 12, "bold"),
        width=15,
        height=1
    )
    boton_volver.pack(pady=20)