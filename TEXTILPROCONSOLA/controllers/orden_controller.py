from models.orden_model import OrdenModel
from views.orden_view import OrdenView


class OrdenController:
    def __init__(self):
        self.modelo = OrdenModel()
        self.vista = OrdenView()

    def ejecutar(self):
        while True:
            op = self.vista.menu()
            if op == "0":
                break
            elif op == "1":
                self.listar()
            elif op == "2":
                self.guardar()
            elif op == "3":
                self.actualizar()
            elif op == "4":
                self.eliminar()
            elif op == "5":
                self.buscar()
            else:
                self.vista.mensaje("Opción no válida.")

    def listar(self):
        try:
            self.vista.mostrar_lista(self.modelo.obtener_todos())
        except Exception as e:
            self.vista.mensaje(f"Error al listar órdenes: {e}")

    def guardar(self):
        try:
            datos = self.vista.pedir_datos(omitir_id=True)
            self.modelo.guardar(datos)
            self.vista.mensaje("Orden guardada correctamente.")
        except Exception as e:
            self.vista.mensaje(f"Error al guardar orden: {e}")

    def actualizar(self):
        id_ord = self.vista.pedir_id()
        if not id_ord:
            self.vista.mensaje("ID inválido.")
            return
        try:
            actual = self.modelo.buscar_por_id(id_ord)
            if not actual:
                self.vista.mensaje("Orden no encontrada.")
                return
            dict_actual = {col: ("" if v is None else v) for (col, _), v in zip(self.vista.CAMPOS, actual)}
            datos = self.vista.pedir_datos(actual=dict_actual)
            if self.modelo.actualizar(id_ord, datos) > 0:
                self.vista.mensaje("Orden actualizada.")
            else:
                self.vista.mensaje("Sin cambios.")
        except Exception as e:
            self.vista.mensaje(f"Error al actualizar orden: {e}")

    def eliminar(self):
        id_ord = self.vista.pedir_id()
        if not id_ord or not self.vista.confirmar(f"¿Eliminar orden {id_ord}?"):
            return
        try:
            if self.modelo.eliminar(id_ord) > 0:
                self.vista.mensaje("Orden eliminada.")
            else:
                self.vista.mensaje("Orden no encontrada.")
        except Exception as e:
            self.vista.mensaje(f"Error al eliminar orden: {e}")

    def buscar(self):
        id_ord = self.vista.pedir_id()
        if not id_ord:
            return
        try:
            self.vista.mostrar_detalle(self.modelo.buscar_por_id(id_ord))
        except Exception as e:
            self.vista.mensaje(f"Error al buscar orden: {e}")