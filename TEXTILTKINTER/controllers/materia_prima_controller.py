from tkinter import messagebox
from models.materia_prima_model import MateriaPrimaModel
from utils.helpers import fila_a_dict
from views.materia_prima_view_gui import MateriaPrimaViewGUI


class MateriaPrimaController:
    def __init__(self, vista: MateriaPrimaViewGUI):
        self.vista = vista
        self.modelo = MateriaPrimaModel()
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
            messagebox.showinfo("Éxito", "Materia prima guardada.")
        except Exception as e:
            messagebox.showerror("Error al guardar", str(e))

    def actualizar(self):
        datos = self.vista.obtener_datos()
        id_mp = datos.get("id_materia")
        if not id_mp:
            messagebox.showwarning("Atención", "Seleccione o ingrese el MateriaID.")
            return
        try:
            afectados = self.modelo.actualizar(id_mp, datos)
            self.cargar_datos()
            messagebox.showinfo("Éxito" if afectados else "Aviso", "Materia prima actualizada." if afectados else "Sin cambios.")
        except Exception as e:
            messagebox.showerror("Error al actualizar", str(e))

    def eliminar(self):
        datos = self.vista.obtener_datos()
        id_mp = datos.get("id_materia")
        if not id_mp:
            messagebox.showwarning("Atención", "Seleccione o ingrese el MateriaID.")
            return
        if not messagebox.askyesno("Confirmar", f"¿Eliminar materia prima {id_mp}?"):
            return
        try:
            afectados = self.modelo.eliminar(id_mp)
            self.cargar_datos()
            self.vista.limpiar()
            messagebox.showinfo("Éxito" if afectados else "Aviso", "Materia prima eliminada." if afectados else "No encontrada.")
        except Exception as e:
            messagebox.showerror("Error al eliminar", str(e))

    def buscar(self):
        id_mp = self.vista.obtener_datos().get("id_materia")
        if not id_mp:
            messagebox.showwarning("Atención", "Ingrese un MateriaID.")
            return
        try:
            fila = self.modelo.buscar_por_id(id_mp)
            if fila:
                self.vista.rellenar_datos(fila_a_dict(self.vista.CAMPOS, fila))
            else:
                messagebox.showinfo("Búsqueda", "Materia prima no encontrada.")
        except Exception as e:
            messagebox.showerror("Error al buscar", str(e))