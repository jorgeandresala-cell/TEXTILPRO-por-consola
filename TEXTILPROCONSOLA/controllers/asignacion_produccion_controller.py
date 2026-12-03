from models.asignacion_produccion_model import AsignacionProduccionModel
from views.asignacion_produccion_view import AsignacionProduccionView


class AsignacionProduccionController:
    def __init__(self):
        self.modelo = AsignacionProduccionModel()
        self.vista = AsignacionProduccionView()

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
            self.vista.mensaje(f"Error al listar asignaciones: {e}")

    def guardar(self):
        try:
            datos = self.vista.pedir_datos(omitir_id=True)
            self.modelo.guardar(datos)
            self.vista.mensaje("Asignación guardada correctamente.")
        except Exception as e:
            self.vista.mensaje(f"Error al guardar asignación: {e}")

    def actualizar(self):
        id_asig = self.vista.pedir_id()
        if not id_asig:
            self.vista.mensaje("ID inválido.")
            return
        try:
            actual = self.modelo.buscar_por_id(id_asig)
            if not actual:
                self.vista.mensaje("Asignación no encontrada.")
                return
            dict_actual = {col: ("" if v is None else v) for (col, _), v in zip(self.vista.CAMPOS, actual)}
            datos = self.vista.pedir_datos(actual=dict_actual)
            if self.modelo.actualizar(id_asig, datos) > 0:
                self.vista.mensaje("Asignación actualizada.")
            else:
                self.vista.mensaje("Sin cambios.")
        except Exception as e:
            self.vista.mensaje(f"Error al actualizar asignación: {e}")

    def eliminar(self):
        id_asig = self.vista.pedir_id()
        if not id_asig or not self.vista.confirmar(f"¿Eliminar asignación {id_asig}?"):
            return
        try:
            if self.modelo.eliminar(id_asig) > 0:
                self.vista.mensaje("Asignación eliminada.")
            else:
                self.vista.mensaje("Asignación no encontrada.")
        except Exception as e:
            self.vista.mensaje(f"Error al eliminar asignación: {e}")

    def buscar(self):
        id_asig = self.vista.pedir_id()
        if not id_asig:
            return
        try:
            self.vista.mostrar_detalle(self.modelo.buscar_por_id(id_asig))
        except Exception as e:
            self.vista.mensaje(f"Error al buscar asignación: {e}")