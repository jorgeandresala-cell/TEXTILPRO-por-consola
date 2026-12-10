from tkinter import messagebox
from models.orden_model import OrdenModel
from views.orden_toplevel_view import OrdenToplevelView


class OrdenGUIController:
    def __init__(self, vista: OrdenToplevelView):
        self.vista = vista
        self.modelo = OrdenModel()
        self.mapa_clientes = {}
        self.mapa_productos = {}

        self.vista.btn_guardar.configure(command=self.guardar)
        self._cargar_combos()
        self._cargar_ordenes()

    def _cargar_combos(self):
        try:
            valores_cli = []
            for id_c, cod, razon in self.modelo.obtener_opciones_clientes():
                etq = f"{cod} - {razon}"
                self.mapa_clientes[etq] = id_c
                valores_cli.append(etq)
            self.vista.cb_cliente["values"] = valores_cli
            if valores_cli:
                self.vista.cb_cliente.current(0)

            valores_prod = []
            for id_p, cod, nom in self.modelo.obtener_opciones_productos():
                etq = f"{cod} - {nom}"
                self.mapa_productos[etq] = id_p
                valores_prod.append(etq)
            self.vista.cb_producto["values"] = valores_prod
            if valores_prod:
                self.vista.cb_producto.current(0)
        except Exception as e:
            messagebox.showerror("Error al cargar combos", str(e), parent=self.vista)

    def _cargar_ordenes(self):
        try:
            self.vista.cargar_ordenes(self.modelo.listar_ordenes_detalle())
        except Exception as e:
            messagebox.showerror("Error al listar órdenes", str(e), parent=self.vista)

    def guardar(self):
        num_orden = self.vista.ent_num_orden.get().strip()
        cant_txt = self.vista.ent_cantidad.get().strip()
        id_cliente = self.mapa_clientes.get(self.vista.cb_cliente.get())
        id_producto = self.mapa_productos.get(self.vista.cb_producto.get())

        if not num_orden or not cant_txt.isdigit():
            messagebox.showwarning("Validación", "Ingrese un N° de orden y una cantidad numérica válida.", parent=self.vista)
            return
        if not id_producto:
            messagebox.showwarning("Validación", "Debe seleccionar un producto.", parent=self.vista)
            return

        try:
            self.modelo.guardar_orden(
                numero_orden=num_orden,
                id_cliente=id_cliente,
                id_producto=id_producto,
                cantidad=int(cant_txt),
                prioridad=self.vista.cb_prioridad.get(),
                estado_actual=self.vista.cb_estado.get(),
            )
            self.vista.ent_num_orden.delete(0, "end")
            self.vista.ent_cantidad.delete(0, "end")
            self._cargar_ordenes()
            messagebox.showinfo("Éxito", "Orden de producción registrada.", parent=self.vista)
        except Exception as e:
            messagebox.showerror("Error al guardar orden", str(e), parent=self.vista)