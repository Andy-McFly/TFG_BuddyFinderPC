import tkinter as tk
from tkinter import ttk, messagebox
import requests
from datetime import datetime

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

def abrir_transferencias(principal):
    ventana = tk.Toplevel()
    ventana.title("Transferencias Pendientes")
    ventana.configure(bg=COLOR_SECUNDARIO)
    centrar_ventana(ventana, 820, 570)

    titulo = tk.Label(
        ventana,
        text="Transferencias pendientes",
        bg=COLOR_SECUNDARIO,
        fg=COLOR_PRINCIPAL,
        font=("Arial", 18, "bold")
    )
    titulo.pack(pady=10)

    columnas = (
        "ID perro",
        "Nombre",
        "Último refugio",
        "Fecha baja"
    )
    frame_tabla = tk.Frame(ventana)
    frame_tabla.pack(fill="both", expand=True, padx=20, pady=10)
    scroll_y = tk.Scrollbar(frame_tabla, orient="vertical")
    tabla = ttk.Treeview(
        frame_tabla,
        columns=columnas,
        show="headings",
        yscrollcommand=scroll_y.set
    )
    scroll_y.config(command=tabla.yview)
    scroll_y.pack(side="right", fill="y")
    tabla.pack(fill="both", expand=True)
    for col in columnas:
        tabla.heading(col, text=col)
        tabla.column(col, anchor="center", width=150)
    tabla.pack(fill="both", expand=True, padx=20, pady=10)

    label_refugios = tk.Label(
        ventana,
        text="Selecciona un refugio:",
        bg=COLOR_SECUNDARIO,
        fg=COLOR_PRINCIPAL,
        font=("Calibri", 12, "bold")
    )
    label_refugios.pack(pady=(10, 0))

    refugios_combo = ttk.Combobox(ventana, state="readonly")
    refugios_combo.pack(pady=(0,40))

    def cargar_refugios():
        try:
            response = requests.get(BASE_URL + "/refugios")
            if response.status_code == 200:
                datos = response.json()
                nombres = []
                for refugio in datos:
                    if refugio["nombreRefugio"] != "Sistema":
                        nombres.append(str(refugio["idRefugio"]) + " - " + str(refugio["nombreRefugio"]))

                refugios_combo["values"] = nombres

        except:
            messagebox.showerror("Error", "No se pudieron cargar refugios")

    def cargar_transferencias():
        try:
            response = requests.get(BASE_URL + "/historico/transferencias-pendientes")
            if response.status_code == 200:
                datos = response.json()
                for registro in datos:
                    tabla.insert(
                        "",
                        "end",
                        values=(
                            registro["perro"]["idPerro"],
                            registro["perro"]["nombrePerro"],
                            registro["refugio"]["nombreRefugio"],
                            formatoFecha(registro["fechaHasta"])
                        )
                    )

        except:
            messagebox.showerror("Error", "No se pudieron cargar transferencias")

    def transferir():
        seleccionado = tabla.selection()
        if not seleccionado:
            messagebox.showerror("Error", "Selecciona un perro")
            return

        if refugios_combo.get() == "":
            messagebox.showerror("Error", "Selecciona un refugio destino")
            return

        id_perro = tabla.item(seleccionado)["values"][0]
        id_refugio = int(refugios_combo.get().split(" - ")[0])

        try:
            response = requests.put(BASE_URL + "/perros/" + str(id_perro) + "/transferir/" + str(id_refugio))
            if response.status_code == 200:
                messagebox.showinfo("Correcto", "Transferencia realizada correctamente")
                tabla.delete(seleccionado)
            else:
                messagebox.showerror("Error", "No se pudo transferir el perro")

        except:
            messagebox.showerror("Error", "Servidor no disponible")

    boton_transferir = tk.Button(
        ventana,
        text="Transferir",
        command=transferir,
        bg=COLOR_BOTON,
        fg=COLOR_PRINCIPAL,
        font=("Arial", 12, "bold"),
        width=20
    )
    boton_transferir.pack(pady=20)

    def volver():
        ventana.destroy()
        principal.deiconify()

    ventana.protocol("WM_DELETE_WINDOW", volver)

    boton_volver = tk.Button(
        ventana,
        text="Volver",
        command=volver,
        bg=COLOR_PRINCIPAL,
        fg=COLOR_BOTON,
        font=("Calibri", 12, "bold"),
        width=15,
        height=1
    )
    boton_volver.pack(pady=20)

    def formatoFecha(fecha):
        try:
            objeto_fecha = datetime.strptime(fecha, "%Y-%m-%d") 
            return objeto_fecha.strftime("%d/%m/%Y")
        except ValueError:
            return fecha

    cargar_refugios()
    cargar_transferencias()