import tkinter as tk
from tkinter import messagebox
import requests
from consultar_refugios import abrir_consulta_refugios
from alta_refugio import abrir_alta_refugio
from historico_perro import abrir_historico_perro
from historico_refugio import abrir_historico_refugio
from transferencias import abrir_transferencias

BASE_URL = "http://localhost:8080"
ADMIN_ID = 5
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

# ===== Login (función) =====
def comprobar_login():
    password = entry_password.get()
    try:
        respuesta = requests.get(BASE_URL + "/usuarios/" + str(ADMIN_ID))

        if respuesta.status_code == 200:
            usuario = respuesta.json()
            if usuario["passwordUsuario"] == password:
                abrir_panel()
            else:
                messagebox.showerror("Error", "Contraseña incorrecta")
        else:
            messagebox.showerror("Error", "No se pudo conectar con el servidor")

    except:
        messagebox.showerror("Error", "Servidor no disponible")

# ===== Panel Principal =====
def alta_refugio(panel):
    panel.withdraw()
    abrir_alta_refugio(panel)

def consultar_refugios(panel):
    panel.withdraw()
    abrir_consulta_refugios(panel)

def historico_perro(panel):
    panel.withdraw()
    abrir_historico_perro(panel)

def historico_refugio(panel):
    panel.withdraw()
    abrir_historico_refugio(panel)

def transferencias(panel):
    panel.withdraw()
    abrir_transferencias(panel)

def abrir_panel():
    ventana.destroy()
    panel = tk.Tk()
    panel.title("BuddyFinder Admin")
    panel.configure(bg=COLOR_SECUNDARIO)
    centrar_ventana(panel, 540, 585)

    titulo = tk.Label(
        panel,
        text="Panel Administrador",
        bg=COLOR_SECUNDARIO,
        fg=COLOR_PRINCIPAL,
        font=("Calibri", 22, "bold")
    )
    titulo.pack(pady=30)

    label_refugios = tk.Label(
        panel,
        text="Gestión de refugios",
        bg=COLOR_SECUNDARIO,
        fg=COLOR_PRINCIPAL,
        font=("Calibri", 14, "bold")
    )
    label_refugios.pack()

    frame_refugios = tk.Frame(panel, bg=COLOR_SECUNDARIO)
    frame_refugios.pack(pady=10)

    label2_refugios = tk.Label(
        panel,
        text="Historiales y Transferencias",
        bg=COLOR_SECUNDARIO,
        fg=COLOR_PRINCIPAL,
        font=("Calibri", 14, "bold")
    )
    label2_refugios.pack(pady=(20, 0))

    def boton_pequeno(texto, comando):
        return tk.Button(
            frame_refugios,
            text=texto,
            command=comando,
            bg=COLOR_BOTON,
            fg=COLOR_PRINCIPAL,
            font=("Calibri", 12, "bold"),
            width=18,
            height=2,
            cursor="hand2"
    )
    def boton_estilo(texto, comando):
        return tk.Button(
            panel,
            text=texto,
            command=comando,
            bg=COLOR_BOTON,
            fg=COLOR_PRINCIPAL,
            font=("Calibri", 13, "bold"),
            width=28,
            height=2,
            cursor="hand2"
        )
    def boton_volver(texto, comando):
        return tk.Button(
            panel,
            text=texto,
            command=comando,
            bg=COLOR_PRINCIPAL,
            fg=COLOR_BOTON,
            font=("Calibri", 12, "bold"),
            width=15,
            height=1,
            cursor="hand2"
        )

    boton_pequeno("Nuevo Refugio", lambda: alta_refugio(panel)).grid(row=0, column=0, padx=5)
    boton_pequeno("Lista de Refugios", lambda: consultar_refugios(panel)).grid(row=0, column=1, padx=5)
    boton_estilo("Historial Perros", lambda: historico_perro(panel)).pack(pady=(15,0))
    boton_estilo("Historial Refugios", lambda: historico_refugio(panel)).pack(pady=(15,0))
    boton_estilo("Transferencias Pendientes", lambda: transferencias(panel)).pack(pady=15)
    boton_volver("Salir", panel.destroy).pack(pady=(35,0))

    panel.mainloop()

# ===== Login (ventana) =====
ventana = tk.Tk()
ventana.title("BuddyFinder Admin: Acceso")
ventana.configure(bg=COLOR_SECUNDARIO)
centrar_ventana(ventana, 400, 250)

titulo = tk.Label(
    ventana,
    text="BuddyFinder Admin",
    bg=COLOR_SECUNDARIO,
    fg=COLOR_PRINCIPAL,
    font=("Calibri", 20, "bold")
)
titulo.pack(pady=20)

label_password = tk.Label(
    ventana,
    text="Contraseña:",
    bg=COLOR_SECUNDARIO,
    fg=COLOR_PRINCIPAL,
    font=("Calibri", 12)
)
label_password.pack()

entry_password = tk.Entry(
    ventana,
    show="*",
    font=("Calibri", 12),
    width=25
)
entry_password.pack(pady=10)
entry_password.focus_set()

boton_login = tk.Button(
    ventana,
    text="Entrar",
    bg=COLOR_BOTON,
    fg=COLOR_PRINCIPAL,
    font=("Calibri", 13, "bold"),
    width=15,
    cursor="hand2",
    command=comprobar_login
)
boton_login.pack(pady=15)
ventana.mainloop()