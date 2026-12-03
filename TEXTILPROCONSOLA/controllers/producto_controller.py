from models.producto_model import ProductoModel
from views.producto_view import ProductoView


class ProductoController:
    def __init__(self):
        self.modelo = ProductoModel()
        self.vista = ProductoView()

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
            self.vista.mensaje(f"Error al listar productos: {e}")

    def guardar(self):
        try:
            datos = self.vista.pedir_datos(omitir_id=True)
            self.modelo.guardar(datos)
            self.vista.mensaje("Producto guardado correctamente.")
        except Exception as e:
            self.vista.mensaje(f"Error al guardar producto: {e}")

    def actualizar(self):
        id_prod = self.vista.pedir_id()
        if not id_prod:
            self.vista.mensaje("ID inválido.")
            return
        try:
            actual = self.modelo.buscar_por_id(id_prod)
            if not actual:
                self.vista.mensaje("Producto no encontrado.")
                return
            dict_actual = {col: ("" if v is None else v) for (col, _), v in zip(self.vista.CAMPOS, actual)}
            datos = self.vista.pedir_datos(actual=dict_actual)
            if self.modelo.actualizar(id_prod, datos) > 0:
                self.vista.mensaje("Producto actualizado.")
            else:
                self.vista.mensaje("Sin cambios.")
        except Exception as e:
            self.vista.mensaje(f"Error al actualizar producto: {e}")

    def eliminar(self):
        id_prod = self.vista.pedir_id()
        if not id_prod or not self.vista.confirmar(f"¿Eliminar producto {id_prod}?"):
            return
        try:
            if self.modelo.eliminar(id_prod) > 0:
                self.vista.mensaje("Producto eliminado.")
            else:
                self.vista.mensaje("Producto no encontrado.")
        except Exception as e:
            self.vista.mensaje(f"Error al eliminar producto: {e}")

    def buscar(self):
        id_prod = self.vista.pedir_id()
        if not id_prod:
            return
        try:
            self.vista.mostrar_detalle(self.modelo.buscar_por_id(id_prod))
        except Exception as e:
            self.vista.mensaje(f"Error al buscar producto: {e}")