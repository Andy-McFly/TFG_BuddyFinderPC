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

def abrir_historico_perro(principal):
    ventana = tk.Toplevel()
    ventana.title("Historial de Perros")
    ventana.configure(bg=COLOR_SECUNDARIO)
    centrar_ventana(ventana, 700, 450)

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
        text="ID Perro:",
        bg=COLOR_SECUNDARIO,
        fg=COLOR_PRINCIPAL,
        font=("Calibri", 12, "bold")
    ).pack(side="left", padx=5)

    entry_id = tk.Entry(frame_busqueda, width=10)
    entry_id.pack(side="left", padx=5)

    columnas = (
        "Refugio",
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
        tabla.column(col, anchor="center", width=150)
    tabla.pack(fill="both", expand=True, padx=20, pady=10)

    def buscar():
        id_perro = entry_id.get().strip()
        if id_perro == "":
            messagebox.showerror("Error", "Introduce un ID válido")
            return
        tabla.delete(*tabla.get_children())

        try:
            response = requests.get(BASE_URL + "/historico/perro/" + id_perro)
            if response.status_code == 200:
                datos = response.json()
                if len(datos) == 0:
                    messagebox.showinfo("Información","El perro con ID " + id_perro + " aún no tiene registros por baja.")
                    return

                for registro in datos:
                    refugio = registro["refugio"]["nombreRefugio"]
                    fecha_desde = registro["fechaDesde"]
                    fecha_hasta = registro["fechaHasta"]
                    motivo = registro.get("motivoBaja", "")
                    tabla.insert(
                        "",
                        "end",
                        values=(
                            refugio,
                            formatoFecha(fecha_desde),
                            formatoFecha(fecha_hasta),
                            motivo
                        )
                    )
                comprobar_estado_actual(id_perro)

            else:
                messagebox.showerror("Error", "No se pudo consultar el histórico")

        except:
            messagebox.showerror("Error", "Servidor no disponible")

    def comprobar_estado_actual(id_perro):
        try:
            response = requests.get(BASE_URL + "/perros/" + str(id_perro))
            if response.status_code == 200:
                perro = response.json()
                refugio_actual = perro["refugio"]["nombreRefugio"]
                messagebox.showinfo("Refugio actual", "El perro está actualmente en:\n" + str(refugio_actual))
        except:
            pass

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

    def formatoFecha(fecha_sql):
        try:
            fecha_eur = datetime.strptime(fecha_sql, "%Y-%m-%d") 
            return fecha_eur.strftime("%d/%m/%Y")
        
        except ValueError:
            return fecha_sql