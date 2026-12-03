class ControladorConsola:
    def __init__(self, modulos, vista):
        self.modulos = modulos
        self.vista = vista

    def ejecutar(self):
        while True:
            opcion = self.vista.mostrar_menu_principal(self.modulos)
            if opcion == "0":
                self.vista.mensaje("\nSaliendo de TextilPro CRUD...")
                break
            if not opcion.isdigit() or not (1 <= int(opcion) <= len(self.modulos)):
                self.vista.mensaje("\n[!] Opción no válida.")
                continue

            modulo = self.modulos[int(opcion) - 1]
            self._menu_modulo(modulo)

    def _menu_modulo(self, modulo):
        modelo = modulo["modelo"]
        columnas = modulo["columnas"]
        etiquetas = modulo["etiquetas"]
        pk = modelo.pk

        while True:
            accion = self.vista.mostrar_menu_tabla(modulo["nombre"], pk)
            if accion == "0":
                break
            elif accion == "1":
                self._listar(modelo, columnas, etiquetas)
            elif accion == "2":
                self._guardar(modelo, columnas, etiquetas, pk)
            elif accion == "3":
                self._actualizar(modelo, columnas, etiquetas, pk)
            elif accion == "4":
                self._eliminar(modelo, pk)
            elif accion == "5":
                self._buscar(modelo, columnas, etiquetas, pk)
            else:
                self.vista.mensaje("\n[!] Acción no válida.")

    def _listar(self, modelo, columnas, etiquetas):
        try:
            filas = modelo.obtener_todos()
            self.vista.imprimir_tabla(columnas, etiquetas, filas)
        except Exception as e:
            self.vista.mensaje(f"\n[ERROR] Al listar: {e}")

    def _guardar(self, modelo, columnas, etiquetas, pk):
        try:
            omitir_pk = modelo.tabla != "clientes"
            datos = self.vista.pedir_datos_formulario(columnas, etiquetas, pk, omitir_pk=omitir_pk)
            modelo.insertar(datos)
            self.vista.mensaje("\n[OK] Registro guardado correctamente.")
        except Exception as e:
            self.vista.mensaje(f"\n[ERROR] Al guardar: {e}")

    def _actualizar(self, modelo, columnas, etiquetas, pk):
        valor_pk = self.vista.pedir_pk(pk)
        if not valor_pk:
            self.vista.mensaje("\n[!] Debe ingresar un ID válido.")
            return
        try:
            fila_actual = modelo.buscar_por_pk(valor_pk)
            if not fila_actual:
                self.vista.mensaje("\n[!] No existe un registro con ese ID.")
                return
            actual_dict = {col: ("" if v is None else v) for col, v in zip(columnas, fila_actual)}
            datos = self.vista.pedir_datos_formulario(columnas, etiquetas, pk, actual=actual_dict)
            afectados = modelo.actualizar(valor_pk, datos)
            if afectados > 0:
                self.vista.mensaje("\n[OK] Registro actualizado correctamente.")
            else:
                self.vista.mensaje("\n[!] No se realizaron cambios.")
        except Exception as e:
            self.vista.mensaje(f"\n[ERROR] Al actualizar: {e}")

    def _eliminar(self, modelo, pk):
        valor_pk = self.vista.pedir_pk(pk)
        if not valor_pk:
            self.vista.mensaje("\n[!] Debe ingresar un ID válido.")
            return
        if not self.vista.confirmar(f"¿Seguro que desea eliminar el registro con {pk}={valor_pk}?"):
            self.vista.mensaje("\nOperación cancelada.")
            return
        try:
            afectados = modelo.eliminar(valor_pk)
            if afectados > 0:
                self.vista.mensaje("\n[OK] Registro eliminado.")
            else:
                self.vista.mensaje("\n[!] No se encontró el registro.")
        except Exception as e:
            self.vista.mensaje(f"\n[ERROR] Al eliminar: {e}")

    def _buscar(self, modelo, columnas, etiquetas, pk):
        valor_pk = self.vista.pedir_pk(pk)
        if not valor_pk:
            self.vista.mensaje("\n[!] Debe ingresar un ID válido.")
            return
        try:
            fila = modelo.buscar_por_pk(valor_pk)
            self.vista.imprimir_registro(columnas, etiquetas, fila)
        except Exception as e:
            self.vista.mensaje(f"\n[ERROR] Al buscar: {e}")