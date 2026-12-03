from models.empleado_model import EmpleadoModel
from views.empleado_view import EmpleadoView


class EmpleadoController:
    def __init__(self):
        self.modelo = EmpleadoModel()
        self.vista = EmpleadoView()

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
            self.vista.mensaje(f"Error al listar empleados: {e}")

    def guardar(self):
        try:
            datos = self.vista.pedir_datos(omitir_id=True)
            self.modelo.guardar(datos)
            self.vista.mensaje("Empleado guardado correctamente.")
        except Exception as e:
            self.vista.mensaje(f"Error al guardar empleado: {e}")

    def actualizar(self):
        id_emp = self.vista.pedir_id()
        if not id_emp:
            self.vista.mensaje("ID inválido.")
            return
        try:
            actual = self.modelo.buscar_por_id(id_emp)
            if not actual:
                self.vista.mensaje("Empleado no encontrado.")
                return
            dict_actual = {col: ("" if v is None else v) for (col, _), v in zip(self.vista.CAMPOS, actual)}
            datos = self.vista.pedir_datos(actual=dict_actual)
            if self.modelo.actualizar(id_emp, datos) > 0:
                self.vista.mensaje("Empleado actualizado.")
            else:
                self.vista.mensaje("Sin cambios.")
        except Exception as e:
            self.vista.mensaje(f"Error al actualizar empleado: {e}")

    def eliminar(self):
        id_emp = self.vista.pedir_id()
        if not id_emp or not self.vista.confirmar(f"¿Eliminar empleado {id_emp}?"):
            return
        try:
            if self.modelo.eliminar(id_emp) > 0:
                self.vista.mensaje("Empleado eliminado.")
            else:
                self.vista.mensaje("Empleado no encontrado.")
        except Exception as e:
            self.vista.mensaje(f"Error al eliminar empleado: {e}")

    def buscar(self):
        id_emp = self.vista.pedir_id()
        if not id_emp:
            return
        try:
            self.vista.mostrar_detalle(self.modelo.buscar_por_id(id_emp))
        except Exception as e:
            self.vista.mensaje(f"Error al buscar empleado: {e}")