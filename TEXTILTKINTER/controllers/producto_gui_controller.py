from tkinter import messagebox
from models.producto_model import ProductoModel
from utils.helpers import fila_a_dict
from views.producto_view_gui import ProductoViewGUI


class ProductoGUIController:
    def __init__(self, vista: ProductoViewGUI):
        self.vista = vista
        self.modelo = ProductoModel()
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
        datos = {col: val for (col, _), val in zip(self.vista.CAMPOS, valores)}
        self.vista.rellenar_datos(datos)

    def guardar(self):
        try:
            self.modelo.guardar(self.vista.obtener_datos())
            self.cargar_datos()
            self.vista.limpiar()
            messagebox.showinfo("Éxito", "Producto guardado.")
        except Exception as e:
            messagebox.showerror("Error al guardar", str(e))

    def actualizar(self):
        datos = self.vista.obtener_datos()
        id_prod = datos.get("id_producto")
        if not id_prod:
            messagebox.showwarning("Atención", "Seleccione o ingrese el ProductoID.")
            return
        try:
            afectados = self.modelo.actualizar(id_prod, datos)
            self.cargar_datos()
            messagebox.showinfo("Éxito" if afectados else "Aviso", "Producto actualizado." if afectados else "Sin cambios.")
        except Exception as e:
            messagebox.showerror("Error al actualizar", str(e))

    def eliminar(self):
        datos = self.vista.obtener_datos()
        id_prod = datos.get("id_producto")
        if not id_prod:
            messagebox.showwarning("Atención", "Seleccione o ingrese el ProductoID.")
            return
        if not messagebox.askyesno("Confirmar", f"¿Eliminar producto {id_prod}?"):
            return
        try:
            afectados = self.modelo.eliminar(id_prod)
            self.cargar_datos()
            self.vista.limpiar()
            messagebox.showinfo("Éxito" if afectados else "Aviso", "Producto eliminado." if afectados else "No encontrado.")
        except Exception as e:
            messagebox.showerror("Error al eliminar", str(e))

    def buscar(self):
        datos = self.vista.obtener_datos()
        id_prod = datos.get("id_producto")
        if not id_prod:
            messagebox.showwarning("Atención", "Ingrese un ProductoID.")
            return
        try:
            fila = self.modelo.buscar_por_id(id_prod)
            if fila:
                self.vista.rellenar_datos(fila_a_dict(self.vista.CAMPOS, fila))
            else:
                messagebox.showinfo("Búsqueda", "Producto no encontrado.")
        except Exception as e:
            messagebox.showerror("Error al buscar", str(e))