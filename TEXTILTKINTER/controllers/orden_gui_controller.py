from tkinter import messagebox
from models.orden_model import OrdenModel


class OrdenGUIController:
    def __init__(self, vista):
        self.vista = vista
        self.modelo = OrdenModel()
        self._conectar_eventos()
        self.cargar_ordenes()

    def _conectar_eventos(self):
        self.vista.btn_guardar.configure(command=self.guardar)
        self.vista.btn_actualizar.configure(command=self.actualizar)
        self.vista.btn_eliminar.configure(command=self.eliminar)
        self.vista.btn_buscar.configure(command=self.buscar)
        self.vista.btn_limpiar.configure(command=self.limpiar)
        self.vista.tree.bind("<<TreeviewSelect>>", self._on_seleccionar_fila)

    def cargar_ordenes(self):
        try:
            filas = self.modelo.listar_crud()
            self.vista.cargar_tabla(filas or [])
        except Exception as e:
            messagebox.showerror("Error al cargar órdenes", str(e))

    def _on_seleccionar_fila(self, _event=None):
        seleccion = self.vista.tree.selection()
        if not seleccion:
            return
        valores = self.vista.tree.item(seleccion[0], "values")
        columnas = [c[0] for c in self.vista.CAMPOS]
        datos = dict(zip(columnas, valores))
        self.vista.rellenar_datos(datos)

    def guardar(self):
        datos = self.vista.obtener_datos()
        numero_orden = datos.get("numero_orden", "").strip()
        id_cliente = datos.get("id_cliente", "").strip()
        id_producto = datos.get("id_producto", "").strip()
        cantidad = datos.get("cantidad", "").strip()
        prioridad = datos.get("prioridad", "").strip() or "Media"
        estado_actual = datos.get("estado_actual", "").strip() or "Pendiente"

        if not numero_orden or not id_cliente or not id_producto or not cantidad:
            messagebox.showwarning("Campos obligatorios", "Completa N° Orden, ClienteID, ProductoID y Cantidad.")
            return

        try:
            self.modelo.guardar_orden(
                numero_orden=numero_orden,
                id_cliente=int(id_cliente),
                id_producto=int(id_producto),
                cantidad=float(cantidad),
                prioridad=prioridad,
                estado_actual=estado_actual,
            )
            messagebox.showinfo("Éxito", "Orden guardada correctamente.")
            self.limpiar()
            self.cargar_ordenes()
        except Exception as e:
            messagebox.showerror("Error al guardar", str(e))

    def actualizar(self):
        datos = self.vista.obtener_datos()
        id_orden = datos.get("id_orden", "").strip()
        if not id_orden:
            messagebox.showwarning("Selección requerida", "Selecciona o indica un OrdenID para actualizar.")
            return

        try:
            filas_afectadas = self.modelo.actualizar_orden(int(id_orden), datos)
            if filas_afectadas:
                messagebox.showinfo("Éxito", "Orden actualizada correctamente.")
                self.cargar_ordenes()
            else:
                messagebox.showwarning("Sin cambios", "No se encontró ninguna orden con ese OrdenID.")
        except Exception as e:
            messagebox.showerror("Error al actualizar", str(e))

    def eliminar(self):
        datos = self.vista.obtener_datos()
        id_orden = datos.get("id_orden", "").strip()
        if not id_orden:
            messagebox.showwarning("Selección requerida", "Selecciona o indica un OrdenID para eliminar.")
            return

        if not messagebox.askyesno("Confirmar eliminación", f"¿Eliminar la orden con ID {id_orden}?"):
            return

        try:
            filas_afectadas = self.modelo.eliminar_orden(int(id_orden))
            if filas_afectadas:
                messagebox.showinfo("Éxito", "Orden eliminada correctamente.")
                self.limpiar()
                self.cargar_ordenes()
            else:
                messagebox.showwarning("No encontrada", "No se encontró ninguna orden con ese OrdenID.")
        except Exception as e:
            messagebox.showerror("Error al eliminar", str(e))

    def buscar(self):
        datos = self.vista.obtener_datos()
        id_orden = datos.get("id_orden", "").strip()
        if not id_orden:
            self.cargar_ordenes()
            return

        try:
            fila = self.modelo.buscar_por_id(int(id_orden))
            if fila:
                columnas = [c[0] for c in self.vista.CAMPOS]
                self.vista.rellenar_datos(dict(zip(columnas, fila)))
                self.vista.cargar_tabla([fila])
            else:
                messagebox.showinfo("Sin resultados", "No se encontró ninguna orden con ese OrdenID.")
        except Exception as e:
            messagebox.showerror("Error al buscar", str(e))

    def limpiar(self):
        self.vista.limpiar()