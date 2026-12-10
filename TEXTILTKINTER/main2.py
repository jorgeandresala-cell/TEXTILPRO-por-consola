import tkinter as tk
from controllers.asignacion_produccion_controller import AsignacionProduccionController
from controllers.cliente_gui_controller import ClienteGUIController
from controllers.empleado_controller import EmpleadoController
from controllers.maquina_controller import MaquinaController
from controllers.materia_prima_controller import MateriaPrimaController
from controllers.orden_controller import OrdenController
from controllers.orden_gui_controller import OrdenGUIController
from controllers.producto_gui_controller import ProductoGUIController
from utils.exportador_csv import exportar_treeview_a_csv
from views.asignacion_produccion_view_gui import AsignacionProduccionViewGUI
from views.cliente_view_gui import ClienteViewGUI
from views.empleado_view_gui import EmpleadoViewGUI
from views.maquina_view_gui import MaquinaViewGUI
from views.materia_prima_view_gui import MateriaPrimaViewGUI
from views.orden_toplevel_view import OrdenToplevelView
from views.orden_view_gui import OrdenViewGUI
from views.principal_view_gui import PrincipalViewGUI
from views.producto_view_gui import ProductoViewGUI


def main():
    root = tk.Tk()
    vista_principal = PrincipalViewGUI(root)

    pestanas = [
        ("Clientes", ClienteViewGUI, ClienteGUIController),
        ("Productos", ProductoViewGUI, ProductoGUIController),
        ("Órdenes", OrdenViewGUI, OrdenController),
        ("Materias Primas", MateriaPrimaViewGUI, MateriaPrimaController),
        ("Máquinas", MaquinaViewGUI, MaquinaController),
        ("Empleados", EmpleadoViewGUI, EmpleadoController),
        ("Asignaciones", AsignacionProduccionViewGUI, AsignacionProduccionController),
    ]

    for titulo, clase_vista, clase_ctrl in pestanas:
        pestana = clase_vista(vista_principal.notebook)
        vista_principal.notebook.add(pestana, text=titulo)
        clase_ctrl(pestana)

    def abrir_ordenes():
        ventana_ord = OrdenToplevelView(root)
        OrdenGUIController(ventana_ord)

    def exportar_actual():
        id_pestana = vista_principal.notebook.select()
        if not id_pestana:
            return
        widget_pestana = vista_principal.notebook.nametowidget(id_pestana)
        exportar_treeview_a_csv(widget_pestana.tree, parent=root)

    vista_principal.btn_ordenes.configure(command=abrir_ordenes)
    vista_principal.btn_exportar.configure(command=exportar_actual)

    root.mainloop()


if __name__ == "__main__":
    main()