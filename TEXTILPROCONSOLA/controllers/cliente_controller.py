from models.cliente_model import ClienteModel
from views.cliente_view import ClienteView


class ClienteController:
    def __init__(self):
        self.modelo = ClienteModel()
        self.vista = ClienteView()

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
            self.vista.mensaje(f"Error al listar clientes: {e}")

    def guardar(self):
        try:
            datos = self.vista.pedir_datos(omitir_id=True)
            self.modelo.guardar(datos)
            self.vista.mensaje("Cliente guardado correctamente.")
        except Exception as e:
            self.vista.mensaje(f"Error al guardar cliente: {e}")

    def actualizar(self):
        id_cli = self.vista.pedir_id()
        if not id_cli:
            self.vista.mensaje("ID inválido.")
            return
        try:
            actual = self.modelo.buscar_por_id(id_cli)
            if not actual:
                self.vista.mensaje("Cliente no encontrado.")
                return
            dict_actual = {col: ("" if v is None else v) for (col, _), v in zip(self.vista.CAMPOS, actual)}
            datos = self.vista.pedir_datos(actual=dict_actual)
            if self.modelo.actualizar(id_cli, datos) > 0:
                self.vista.mensaje("Cliente actualizado.")
            else:
                self.vista.mensaje("Sin cambios.")
        except Exception as e:
            self.vista.mensaje(f"Error al actualizar cliente: {e}")

    def eliminar(self):
        id_cli = self.vista.pedir_id()
        if not id_cli or not self.vista.confirmar(f"¿Eliminar cliente {id_cli}?"):
            return
        try:
            if self.modelo.eliminar(id_cli) > 0:
                self.vista.mensaje("Cliente eliminado.")
            else:
                self.vista.mensaje("Cliente no encontrado.")
        except Exception as e:
            self.vista.mensaje(f"Error al eliminar cliente: {e}")

    def buscar(self):
        id_cli = self.vista.pedir_id()
        if not id_cli:
            return
        try:
            self.vista.mostrar_detalle(self.modelo.buscar_por_id(id_cli))
        except Exception as e:
            self.vista.mensaje(f"Error al buscar cliente: {e}")