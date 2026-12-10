from tkinter import messagebox
from models.cliente_model import ClienteModel
from utils.gestor_imagenes import guardar_imagen_registro, seleccionar_imagen
from utils.helpers import fila_a_dict
from views.cliente_view_gui import ClienteViewGUI


class ClienteGUIController:
    def __init__(self, vista: ClienteViewGUI):
        self.vista = vista
        self.modelo = ClienteModel()
        self._enlazar_eventos()
        self.cargar_datos()

    def _enlazar_eventos(self):
        self.vista.botones["guardar"].configure(command=self.guardar)
        self.vista.botones["actualizar"].configure(command=self.actualizar)
        self.vista.botones["eliminar"].configure(command=self.eliminar)
        self.vista.botones["buscar"].configure(command=self.buscar)
        self.vista.botones["limpiar"].configure(command=self.vista.limpiar)
        self.vista.visor_logo.btn_seleccionar.configure(command=self.cargar_logo)
        self.vista.tree.bind("<<TreeviewSelect>>", self.on_seleccionar)

    def cargar_logo(self):
        datos = self.vista.obtener_datos()
        id_cli = datos.get("id_cliente")
        if not id_cli:
            messagebox.showwarning(
                "Atención",
                "Seleccione o busque un cliente con ID antes de cargar su logo.",
            )
            return

        origen = seleccionar_imagen(parent=self.vista)
        if not origen:
            return

        ruta_guardada = guardar_imagen_registro(
            ruta_origen=origen,
            subcarpeta="clientes",
            identificador=f"cliente_{id_cli}",
            parent=self.vista,
        )
        if ruta_guardada:
            self.modelo.actualizar_imagen(id_cli, ruta_guardada)
            self.cargar_datos()
            fila = self.modelo.buscar_por_id(id_cli)
            if fila:
                self.vista.rellenar_datos(fila_a_dict(self.vista.CAMPOS, fila))
            messagebox.showinfo("Éxito", "Logo asociado al cliente.")

    def cargar_datos(self):
        try:
            self.vista.cargar_tabla(self.modelo.listar())
        except Exception as e:
            messagebox.showerror("Error BD", str(e))

    def on_seleccionar(self, _event):
        sel = self.vista.tree.selection()
        if not sel:
            return
        valores = self.vista.tree.item(sel[0], "values")
        datos = {col: val for (col, _), val in zip(self.vista.CAMPOS, valores)}
        self.vista.rellenar_datos(datos)

    def guardar(self):
        try:
            self.modelo.guardar(self.vista.obtener_datos())
            self.cargar_datos()
            self.vista.limpiar()
            messagebox.showinfo("Éxito", "Cliente guardado correctamente.")
        except Exception as e:
            messagebox.showerror("Error al guardar", str(e))

    def actualizar(self):
        datos = self.vista.obtener_datos()
        id_cli = datos.get("id_cliente")
        if not id_cli:
            messagebox.showwarning("Atención", "Seleccione o ingrese el ClienteID a actualizar.")
            return
        try:
            afectados = self.modelo.actualizar(id_cli, datos)
            self.cargar_datos()
            messagebox.showinfo(
                "Éxito" if afectados else "Aviso",
                "Cliente actualizado." if afectados else "No encontrado.",
            )
        except Exception as e:
            messagebox.showerror("Error al actualizar", str(e))

    def eliminar(self):
        datos = self.vista.obtener_datos()
        id_cli = datos.get("id_cliente")
        if not id_cli:
            messagebox.showwarning("Atención", "Seleccione o ingrese el ClienteID a eliminar.")
            return
        if not messagebox.askyesno("Confirmar", f"¿Eliminar el cliente con ID {id_cli}?"):
            return
        try:
            afectados = self.modelo.eliminar(id_cli)
            self.cargar_datos()
            self.vista.limpiar()
            messagebox.showinfo(
                "Éxito" if afectados else "Aviso",
                "Cliente eliminado." if afectados else "No encontrado.",
            )
        except Exception as e:
            messagebox.showerror("Error al eliminar", str(e))

    def buscar(self):
        datos = self.vista.obtener_datos()
        id_cli = datos.get("id_cliente")
        if not id_cli:
            messagebox.showwarning("Atención", "Ingrese un ClienteID para buscar.")
            return
        try:
            fila = self.modelo.buscar_por_id(id_cli)
            if fila:
                self.vista.rellenar_datos(fila_a_dict(self.vista.CAMPOS, fila))
            else:
                messagebox.showinfo("Búsqueda", "No se encontró el cliente.")
        except Exception as e:
            messagebox.showerror("Error al buscar", str(e))

import inspect
print("ClienteViewGUI viene de:", inspect.getfile(ClienteViewGUI))