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

def abrir_historico_refugio(principal):
    ventana = tk.Toplevel()
    ventana.title("Historial de Refugios")
    ventana.configure(bg=COLOR_SECUNDARIO)
    centrar_ventana(ventana, 800, 450)

    titulo = tk.Label(
        ventana,
        text="Historial de bajas registradas",
        bg=COLOR_SECUNDARIO,
        fg=COLOR_PRINCIPAL,
        font=("Calibri", 18, "bold")
    )
    titulo.pack(pady=10)

    frame_busqueda = tk.Frame(ventana, bg=COLOR_SECUNDARIO)
    frame_busqueda.pack(pady=10)

    tk.Label(
        frame_busqueda,
        text="ID Refugio:",
        bg=COLOR_SECUNDARIO,
        fg=COLOR_PRINCIPAL,
        font=("Calibri", 12, "bold")
    ).pack(side="left", padx=5)

    entry_id = tk.Entry(frame_busqueda, width=10)
    entry_id.pack(side="left", padx=5)

    columnas = (
        "ID perro",
        "Nombre perro",
        "Fecha desde",
        "Fecha hasta",
        "Motivo baja"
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
        tabla.column(col, anchor="center", width=140)
    tabla.pack(fill="both", expand=True, padx=20, pady=10)

    def buscar():
        id_refugio = entry_id.get().strip()
        if id_refugio == "":
            messagebox.showerror("Error", "Introduce un ID válido")
            return

        tabla.delete(*tabla.get_children())

        try:
            response = requests.get(BASE_URL + "/historico/refugio/" + str(id_refugio))
            if response.status_code == 200:
                datos = response.json()
                if len(datos) == 0:
                    messagebox.showinfo("Información", "Este refugio no tiene bajas registradas")
                    return

                for registro in datos:
                    perro_id = registro["perro"]["idPerro"]
                    nombre = registro["perro"]["nombrePerro"]
                    fecha_desde = registro["fechaDesde"]
                    fecha_hasta = registro["fechaHasta"]
                    motivo = registro.get("motivoBaja", "")
                    if fecha_hasta is None:
                        fecha_hasta = "Actual"

                    tabla.insert(
                        "",
                        "end",
                        values=(
                            perro_id,
                            nombre,
                            formatoFecha(fecha_desde),
                            formatoFecha(fecha_hasta),
                            motivo
                        )
                    )

            else:
                messagebox.showerror("Error", "No se pudo consultar el histórico")

        except:
            messagebox.showerror("Error", "Servidor no disponible")

    boton_buscar = tk.Button(
        frame_busqueda,
        text="Buscar",
        command=buscar,
        bg=COLOR_BOTON,
        fg=COLOR_PRINCIPAL,
        width=8,
        font=("Calibri", 11, "bold")
    )
    boton_buscar.pack(side="left", padx=10)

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
    boton_volver.pack(pady=10)

    def formatoFecha(fecha):
        try:
            objeto_fecha = datetime.strptime(fecha, "%Y-%m-%d") 
            return objeto_fecha.strftime("%d/%m/%Y")
        except ValueError:
            return fecha