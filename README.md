# BuddyFinder - Panel de Administración (PC)

> Módulo de escritorio del TFG BuddyFinder · Python · Tkinter

Herramienta de escritorio para el **administrador del sistema**. Permite gestionar los refugios registrados en la plataforma, consultar historiales de perros y gestionar las transferencias de animales entre refugios.

**Repositorio de la API (núcleo del sistema):** [TFG_BuddyFinderAPI](https://github.com/Andy-McFly/TFG_BuddyFinderAPI)

---

## Capturas de pantalla

<table>
  <tr>
    <td align="center"><img src="screenshots/01Login.png" width="220"/><br/><sub>Acceso admin</sub></td>
    <td align="center"><img src="screenshots/02Principal.png" width="220"/><br/><sub>Panel principal</sub></td>
    <td align="center"><img src="screenshots/03AltaRefugio.png" width="220"/><br/><sub>Nuevo refugio</sub></td>
  </tr>
  <tr>
    <td align="center"><img src="screenshots/04ListaRefugios.png" width="220"/><br/><sub>Listado de refugios</sub></td>
    <td align="center"><img src="screenshots/06HistorialPerro_Datos.png" width="220"/><br/><sub>Historial de un perro</sub></td>
    <td align="center"><img src="screenshots/08Transferencias.png" width="220"/><br/><sub>Transferencias pendientes</sub></td>
  </tr>
</table>

---

## Funcionalidades

- **Acceso con contraseña** de administrador
- **Gestión de refugios**: alta de nuevos refugios (nombre, ciudad, email, teléfono, dirección), listado completo con número de perros registrados y edición mediante doble clic
- **Historial de perros**: consulta por ID del historial completo de un animal - qué refugios ha pasado, fechas y motivo de cada baja (adopción o transferencia)
- **Historial de refugios**: registro de todas las bajas registradas en un refugio concreto
- **Transferencias pendientes**: listado de perros que han causado baja en su refugio actual y están pendientes de ser asignados a otro. Permite seleccionar el refugio de destino y ejecutar la transferencia

---

## Funcionamiento interno

Cada módulo de la aplicación es un archivo Python independiente que se abre como ventana nueva desde el panel principal. Todos se comunican con la API REST mediante la librería `requests`.

La tabla de listado de refugios usa `ttk.Treeview` con columnas configuradas, soporta selección y edición inline mediante doble clic.

---

## Tecnologías

| Tecnología | Uso |
|-----------|-----|
| **Python** | Lenguaje principal |
| **Tkinter / ttk** | Interfaz gráfica de escritorio |
| **requests** | Llamadas HTTP a la API REST |
| **JSON** | Formato de intercambio de datos con la API |

---

## Aprendizajes clave

- Consumo de una **API REST** desde Python con la librería `requests`
- Construcción de una **interfaz gráfica de escritorio** con Tkinter: ventanas, formularios, tablas (`Treeview`), eventos y navegación entre pantallas
- **Arquitectura modular**: cada pantalla en su propio archivo, con un punto de entrada central
- Diseño de un flujo de **transferencias entre entidades** que actualiza datos en la BD a través de la API

---

*Proyecto Final de Ciclo · CFGS DAM · Grupo Studium Formación, Sevilla · 2026*
