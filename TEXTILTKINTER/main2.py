import os
import sys
import tkinter as tk
from tkinter import ttk

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)
os.chdir(BASE_DIR)

from controllers.cliente_gui_controller import ClienteGUIController
from views.cliente_view_gui import ClienteViewGUI


def _registrar_pestana(notebook, titulo, mod_vista_path, nombre_vista, mod_ctrl_path, nombre_ctrl):
    try:
        mod_vista = __import__(mod_vista_path, fromlist=[nombre_vista])
        mod_ctrl = __import__(mod_ctrl_path, fromlist=[nombre_ctrl])
        clase_vista = getattr(mod_vista, nombre_vista)
        clase_ctrl = getattr(mod_ctrl, nombre_ctrl)

        pestana = clase_vista(notebook)
        notebook.add(pestana, text=titulo)
        clase_ctrl(pestana)
    except Exception as e:
        print(f"[Aviso] No se pudo cargar la pestaña '{titulo}' ({mod_vista_path} / {mod_ctrl_path}): {e}")


def main():
    root = tk.Tk()
    root.title("TEXTILPRO — Interfaz Gráfica Tkinter")
    root.geometry("1280x760")
    root.minsize(1100, 680)

    barra_superior = tk.Frame(root, bg="#1f2d3d", padx=12, pady=8)
    barra_superior.pack(fill=tk.X)

    tk.Label(
        barra_superior,
        text="TEXTILPRO CRUD",
        fg="white",
        bg="#1f2d3d",
        font=("Arial", 13, "bold"),
    ).pack(side=tk.LEFT)

    notebook = ttk.Notebook(root)
    notebook.pack(fill=tk.BOTH, expand=True, padx=6, pady=6)

    # 1. Clientes (con visor de logo)
    pestana_clientes = ClienteViewGUI(notebook)
    notebook.add(pestana_clientes, text="Clientes")
    ClienteGUIController(pestana_clientes)

    # 2. Resto de pestañas según tus archivos actuales en views/ y controllers/
    pestanas = [
        ("Productos", "views.producto_view_gui", "ProductoViewGUI", "controllers.producto_gui_controller", "ProductoGUIController"),
        ("Órdenes", "views.orden_view_gui", "OrdenViewGUI", "controllers.orden_gui_controller", "OrdenGUIController"),
        ("Materias Primas", "views.materia_prima_view_gui", "MateriaPrimaViewGUI", "controllers.materia_prima_controller", "MateriaPrimaController"),
        ("Máquinas", "views.maquina_view_gui", "MaquinaViewGUI", "controllers.maquina_controller", "MaquinaController"),
        ("Empleados", "views.empleado_view_gui", "EmpleadoViewGUI", "controllers.empleado_controller", "EmpleadoController"),
        ("Asignación Producción", "views.asignacion_produccion_view_gui", "AsignacionProduccionViewGUI", "controllers.asignacion_produccion_controller", "AsignacionProduccionController"),
    ]

    for titulo, mv, cv, mc, cc in pestanas:
        _registrar_pestana(notebook, titulo, mv, cv, mc, cc)

    root.mainloop()


if __name__ == "__main__":
    main()