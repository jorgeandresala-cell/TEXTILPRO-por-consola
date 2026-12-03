from models.materia_prima_model import MateriaPrimaModel
from views.materia_prima_view import MateriaPrimaView


class MateriaPrimaController:
    def __init__(self):
        self.modelo = MateriaPrimaModel()
        self.vista = MateriaPrimaView()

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
            self.vista.mensaje(f"Error al listar materias primas: {e}")

    def guardar(self):
        try:
            datos = self.vista.pedir_datos(omitir_id=True)
            self.modelo.guardar(datos)
            self.vista.mensaje("Materia prima guardada correctamente.")
        except Exception as e:
            self.vista.mensaje(f"Error al guardar materia prima: {e}")

    def actualizar(self):
        id_mp = self.vista.pedir_id()
        if not id_mp:
            self.vista.mensaje("ID inválido.")
            return
        try:
            actual = self.modelo.buscar_por_id(id_mp)
            if not actual:
                self.vista.mensaje("Materia prima no encontrada.")
                return
            dict_actual = {col: ("" if v is None else v) for (col, _), v in zip(self.vista.CAMPOS, actual)}
            datos = self.vista.pedir_datos(actual=dict_actual)
            if self.modelo.actualizar(id_mp, datos) > 0:
                self.vista.mensaje("Materia prima actualizada.")
            else:
                self.vista.mensaje("Sin cambios.")
        except Exception as e:
            self.vista.mensaje(f"Error al actualizar materia prima: {e}")

    def eliminar(self):
        id_mp = self.vista.pedir_id()
        if not id_mp or not self.vista.confirmar(f"¿Eliminar materia prima {id_mp}?"):
            return
        try:
            if self.modelo.eliminar(id_mp) > 0:
                self.vista.mensaje("Materia prima eliminada.")
            else:
                self.vista.mensaje("Materia prima no encontrada.")
        except Exception as e:
            self.vista.mensaje(f"Error al eliminar materia prima: {e}")

    def buscar(self):
        id_mp = self.vista.pedir_id()
        if not id_mp:
            return
        try:
            self.vista.mostrar_detalle(self.modelo.buscar_por_id(id_mp))
        except Exception as e:
            self.vista.mensaje(f"Error al buscar materia prima: {e}")