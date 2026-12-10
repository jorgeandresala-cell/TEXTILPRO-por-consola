from tkinter import messagebox
from models.orden_model import OrdenModel
from utils.helpers import fila_a_dict, limpiar_valor
from views.orden_view_gui import OrdenViewGUI


class OrdenController:
    def __init__(self, vista: OrdenViewGUI):
        self.vista = vista
        self.modelo = OrdenModel()
        self._enlazar_eventos()
        self.cargar_datos()

    def _enlazar_eventos(self):
        self.vista.botones["guardar"].configure(command=self.guardar)
        self.vista.botones["actualizar"].configure(command=self.actualizar)
        self.vista.botones["eliminar"].configure(command=self.eliminar)
        self.vista.botones["buscar"].configure(command=self.buscar)
        self.vista.botones["limpiar"].configure(command=self.vista.limpiar)
        self.vista.tree.bind("<<TreeviewSelect>>", self.on_seleccionar)

    def cargar_datos(self):
        try:
            self.vista.cargar_tabla(self.modelo.listar_crud())
        except Exception as e:
            messagebox.showerror("Error BD", str(e))

    def on_seleccionar(self, _event):
        sel = self.vista.tree.selection()
        if not sel:
            return
        valores = self.vista.tree.item(sel[0], "values")
        self.vista.rellenar_datos({col: val for (col, _), val in zip(self.vista.CAMPOS, valores)})

    def guardar(self):
        datos = self.vista.obtener_datos()
        num_orden = limpiar_valor(datos.get("numero_orden"))
        id_prod = limpiar_valor(datos.get("id_producto"))
        cant = limpiar_valor(datos.get("cantidad"))
        if not num_orden or not id_prod or not cant:
            messagebox.showwarning("Validación", "Complete al menos N° Orden, ProductoID y Cantidad.")
            return
        try:
            self.modelo.guardar_orden(
                numero_orden=num_orden,
                id_cliente=limpiar_valor(datos.get("id_cliente")),
                id_producto=int(id_prod),
                cantidad=int(cant),
                prioridad=datos.get("prioridad") or "Media",
                estado_actual=datos.get("estado_actual") or "Pendiente",
            )
            self.cargar_datos()
            self.vista.limpiar()
            messagebox.showinfo("Éxito", "Orden guardada.")
        except Exception as e:
            messagebox.showerror("Error al guardar", str(e))

    def actualizar(self):
        datos = self.vista.obtener_datos()
        id_ord = datos.get("id_orden")
        if not id_ord:
            messagebox.showwarning("Atención", "Seleccione o ingrese el OrdenID.")
            return
        try:
            afectados = self.modelo.actualizar_orden(id_ord, datos)
            self.cargar_datos()
            messagebox.showinfo("Éxito" if afectados else "Aviso", "Orden actualizada." if afectados else "Sin cambios.")
        except Exception as e:
            messagebox.showerror("Error al actualizar", str(e))

    def eliminar(self):
        datos = self.vista.obtener_datos()
        id_ord = datos.get("id_orden")
        if not id_ord:
            messagebox.showwarning("Atención", "Seleccione o ingrese el OrdenID.")
            return
        if not messagebox.askyesno("Confirmar", f"¿Eliminar orden {id_ord}?"):
            return
        try:
            afectados = self.modelo.eliminar_orden(id_ord)
            self.cargar_datos()
            self.vista.limpiar()
            messagebox.showinfo("Éxito" if afectados else "Aviso", "Orden eliminada." if afectados else "No encontrada.")
        except Exception as e:
            messagebox.showerror("Error al eliminar", str(e))

    def buscar(self):
        id_ord = self.vista.obtener_datos().get("id_orden")
        if not id_ord:
            messagebox.showwarning("Atención", "Ingrese un OrdenID.")
            return
        try:
            fila = self.modelo.buscar_por_id(id_ord)
            if fila:
                self.vista.rellenar_datos(fila_a_dict(self.vista.CAMPOS, fila))
            else:
                messagebox.showinfo("Búsqueda", "Orden no encontrada.")
        except Exception as e:
            messagebox.showerror("Error al buscar", str(e))