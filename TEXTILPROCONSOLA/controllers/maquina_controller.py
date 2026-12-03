from models.maquina_model import MaquinaModel
from views.maquina_view import MaquinaView


class MaquinaController:
    def __init__(self):
        self.modelo = MaquinaModel()
        self.vista = MaquinaView()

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
            self.vista.mensaje(f"Error al listar máquinas: {e}")

    def guardar(self):
        try:
            datos = self.vista.pedir_datos(omitir_id=True)
            self.modelo.guardar(datos)
            self.vista.mensaje("Máquina guardada correctamente.")
        except Exception as e:
            self.vista.mensaje(f"Error al guardar máquina: {e}")

    def actualizar(self):
        id_maq = self.vista.pedir_id()
        if not id_maq:
            self.vista.mensaje("ID inválido.")
            return
        try:
            actual = self.modelo.buscar_por_id(id_maq)
            if not actual:
                self.vista.mensaje("Máquina no encontrada.")
                return
            dict_actual = {col: ("" if v is None else v) for (col, _), v in zip(self.vista.CAMPOS, actual)}
            datos = self.vista.pedir_datos(actual=dict_actual)
            if self.modelo.actualizar(id_maq, datos) > 0:
                self.vista.mensaje("Máquina actualizada.")
            else:
                self.vista.mensaje("Sin cambios.")
        except Exception as e:
            self.vista.mensaje(f"Error al actualizar máquina: {e}")

    def eliminar(self):
        id_maq = self.vista.pedir_id()
        if not id_maq or not self.vista.confirmar(f"¿Eliminar máquina {id_maq}?"):
            return
        try:
            if self.modelo.eliminar(id_maq) > 0:
                self.vista.mensaje("Máquina eliminada.")
            else:
                self.vista.mensaje("Máquina no encontrada.")
        except Exception as e:
            self.vista.mensaje(f"Error al eliminar máquina: {e}")

    def buscar(self):
        id_maq = self.vista.pedir_id()
        if not id_maq:
            return
        try:
            self.vista.mostrar_detalle(self.modelo.buscar_por_id(id_maq))
        except Exception as e:
            self.vista.mensaje(f"Error al buscar máquina: {e}")