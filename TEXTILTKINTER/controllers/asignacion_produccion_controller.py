from tkinter import messagebox
from models.asignacion_produccion_model import AsignacionProduccionModel
from utils.helpers import fila_a_dict
from views.asignacion_produccion_view_gui import AsignacionProduccionViewGUI


class AsignacionProduccionController:
    def __init__(self, vista: AsignacionProduccionViewGUI):
        self.vista = vista
        self.modelo = AsignacionProduccionModel()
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
            self.vista.cargar_tabla(self.modelo.listar())
        except Exception as e:
            messagebox.showerror("Error BD", str(e))

    def on_seleccionar(self, _event):
        sel = self.vista.tree.selection()
        if not sel:
            return
        valores = self.vista.tree.item(sel[0], "values")
        self.vista.rellenar_datos({col: val for (col, _), val in zip(self.vista.CAMPOS, valores)})

    def guardar(self):
        try:
            self.modelo.guardar(self.vista.obtener_datos())
            self.cargar_datos()
            self.vista.limpiar()
            messagebox.showinfo("Éxito", "Asignación guardada.")
        except Exception as e:
            messagebox.showerror("Error al guardar", str(e))

    def actualizar(self):
        datos = self.vista.obtener_datos()
        id_asig = datos.get("id_asignacion")
        if not id_asig:
            messagebox.showwarning("Atención", "Seleccione o ingrese el AsignaciónID.")
            return
        try:
            afectados = self.modelo.actualizar(id_asig, datos)
            self.cargar_datos()
            messagebox.showinfo("Éxito" if afectados else "Aviso", "Asignación actualizada." if afectados else "Sin cambios.")
        except Exception as e:
            messagebox.showerror("Error al actualizar", str(e))

    def eliminar(self):
        datos = self.vista.obtener_datos()
        id_asig = datos.get("id_asignacion")
        if not id_asig:
            messagebox.showwarning("Atención", "Seleccione o ingrese el AsignaciónID.")
            return
        if not messagebox.askyesno("Confirmar", f"¿Eliminar asignación {id_asig}?"):
            return
        try:
            afectados = self.modelo.eliminar(id_asig)
            self.cargar_datos()
            self.vista.limpiar()
            messagebox.showinfo("Éxito" if afectados else "Aviso", "Asignación eliminada." if afectados else "No encontrada.")
        except Exception as e:
            messagebox.showerror("Error al eliminar", str(e))

    def buscar(self):
        id_asig = self.vista.obtener_datos().get("id_asignacion")
        if not id_asig:
            messagebox.showwarning("Atención", "Ingrese un AsignaciónID.")
            return
        try:
            fila = self.modelo.buscar_por_id(id_asig)
            if fila:
                self.vista.rellenar_datos(fila_a_dict(self.vista.CAMPOS, fila))
            else:
                messagebox.showinfo("Búsqueda", "Asignación no encontrada.")
        except Exception as e:
            messagebox.showerror("Error al buscar", str(e))