import tkinter as tk
from tkinter import messagebox
import requests

BASE_URL = "http://localhost:8080"
COLOR_PRINCIPAL = "#4a2b00"
COLOR_SECUNDARIO = "#e9e9e9"
COLOR_BOTON = "#FF9800"

def centrar_ventana(ventana, ancho, alto):
    pantalla_ancho = ventana.winfo_screenwidth()
    pantalla_alto = ventana.winfo_screenheight()
    x = (pantalla_ancho // 2) - (ancho // 2)
    y = (pantalla_alto // 2) - (alto // 2)
    ventana.geometry(str(ancho) + "x" + str(alto) + "+" + str(x) + "+" + str(y))
    ventana.resizable(False, False)

def abrir_modificar_refugio(id_refugio, tabla, cargar_refugios):
    ventana = tk.Toplevel()
    ventana.configure(bg=COLOR_SECUNDARIO)
    ventana.overrideredirect(True)
    centrar_ventana(ventana, 500, 500)

    titulo = tk.Label(
        ventana,
        text="Modificar refugio ID " + str(id_refugio),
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
        frame.pack(pady=5)
        label = tk.Label(
            frame,
            text=texto,
            bg=COLOR_SECUNDARIO,
            fg=COLOR_PRINCIPAL,
            font=("Calibri", 13)
        )
        label.pack()
        entry = tk.Entry(frame, width=35)
        entry.pack()
        campos[clave] = entry

    cargar_datos_refugio(id_refugio, campos)

    def guardar_cambios():
        datos = {
            "nombreRefugio": campos["nombreRefugio"].get(),
            "ciudadRefugio": campos["ciudadRefugio"].get(),
            "emailRefugio": campos["emailRefugio"].get(),
            "telefonoRefugio": campos["telefonoRefugio"].get(),
            "direccionRefugio": campos["direccionRefugio"].get()
        }

        if any(not valor.strip() for valor in datos.values()):
            messagebox.showwarning("Atención", "Todos los campos son obligatorios")
            return

        try:
            response = requests.put(BASE_URL + "/refugios/" + str(id_refugio), json=datos)
            if response.status_code == 200:
                messagebox.showinfo("Correcto", "Refugio actualizado correctamente")
                cargar_refugios(tabla)
                ventana.destroy()
            else:
                messagebox.showerror("Error", "No se pudo actualizar el refugio")

        except:
            messagebox.showerror("Error", "Servidor no disponible")

    boton_guardar = tk.Button(
        ventana,
        text="Guardar cambios",
        command=guardar_cambios,
        bg=COLOR_BOTON,
        fg=COLOR_PRINCIPAL,
        font=("Calibri", 12, "bold"),
        width=20
    )
    boton_guardar.pack(pady=20)

    btn_volver = tk.Button(
        ventana,
        text="Cancelar",
        bg=COLOR_PRINCIPAL,
        fg=COLOR_BOTON,
        font=("Calibri", 12, "bold"),
        width=15,
        height=1,
        command=lambda: volver(ventana)
    )
    btn_volver.pack(pady=20)
    ventana.mainloop()


def cargar_datos_refugio(id_refugio, campos):
    try:
        response = requests.get(BASE_URL + "/refugios/" + str(id_refugio))
        if response.status_code == 200:
            datos = response.json()
            campos["nombreRefugio"].insert(0, datos["nombreRefugio"])
            campos["ciudadRefugio"].insert(0, datos["ciudadRefugio"])
            campos["emailRefugio"].insert(0, datos["emailRefugio"])
            campos["telefonoRefugio"].insert(0, datos["telefonoRefugio"])
            campos["direccionRefugio"].insert(0, datos["direccionRefugio"])
        else:
            messagebox.showerror("Error", "No se pudieron cargar los datos")

    except:
        messagebox.showerror("Error", "Servidor no disponible")

def volver(ventana_actual):
    ventana_actual.destroy()