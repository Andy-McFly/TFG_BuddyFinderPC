import tkinter as tk
from tkinter import ttk, messagebox
import requests
from modificar_refugio import abrir_modificar_refugio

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

def abrir_consulta_refugios(principal):
    ventana = tk.Toplevel()
    ventana.title("Lista de Refugios")
    ventana.configure(bg=COLOR_SECUNDARIO)
    centrar_ventana(ventana, 1100, 720)

    titulo = tk.Label(
        ventana,
        text="Listado de refugios",
        bg=COLOR_SECUNDARIO,
        fg=COLOR_PRINCIPAL,
        font=("Calibri", 18, "bold")
    )
    titulo.pack(pady=15)

    label_refugios = tk.Label(
        ventana,
        text="(Doble click para editar)",
        bg=COLOR_SECUNDARIO,
        fg=COLOR_PRINCIPAL,
        font=("Calibri", 11, "bold")
    )
    label_refugios.pack()

    style = ttk.Style(ventana)
    style.theme_use('default')
    style.configure("Treeview.Heading", font=("Calibri", 11, "bold"), background="#f9f9f9")
    style.map("Custom.Treeview.Heading", font=[('active', ("Calibri", 11, "bold"))])
    
    columnas = (
        "ID",
        "Nombre",
        "Ciudad",
        "Email",
        "Teléfono",
        "Dirección",
        "Perros Registrados"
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
    anchos = (50, 120, 100, 180, 100, 200, 100)
    for i, col in enumerate(columnas):
        tabla.heading(col, text=col)
        tabla.column(col, anchor="center", width=anchos[i])
    tabla.pack(fill="both", expand=True, padx=20, pady=10)
    tabla.bind("<Double-1>", lambda event: editar_refugio(event, tabla, cargar_refugios))
    
    cargar_refugios(tabla)

    def volver():
        ventana.destroy()
        principal.deiconify()

    ventana.protocol("WM_DELETE_WINDOW", volver)

    btn_volver = tk.Button(
        ventana,
        text="Volver",
        bg=COLOR_PRINCIPAL,
        fg=COLOR_BOTON,
        font=("Calibri", 12, "bold"),
        width=15,
        height=1,
        command=volver
    )
    btn_volver.pack(pady=20)

def cargar_refugios(tabla):
    try:
        tabla.delete(*tabla.get_children())
        response = requests.get(BASE_URL + "/refugios/con-perros")
        if response.status_code == 200:
            datos = response.json()
            for fila in datos:
                tabla.insert("", "end",
                    values=(
                        fila[0],
                        fila[1],
                        fila[2],
                        fila[3],
                        fila[4],
                        fila[5],
                        fila[6]
                    )
                )
        else:
            messagebox.showerror("Error", "No se pudieron cargar los refugios")

    except:
        messagebox.showerror("Error", "Servidor no disponible")

def editar_refugio(event, tabla, cargar_refugios):
    item = tabla.selection()
    if not item:
        return
    datos = tabla.item(item)["values"]
    id_refugio = datos[0]
    abrir_modificar_refugio(id_refugio, tabla, cargar_refugios)
