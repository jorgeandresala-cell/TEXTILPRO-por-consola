class EmpleadoView:
    CAMPOS = [
        ("id_empleado", "EmpleadoID"),
        ("numero_empleado", "Número Empleado"),
        ("nombres", "Nombres"),
        ("apellidos", "Apellidos"),
        ("documento_identidad", "Documento Identidad"),
        ("especialidad", "Especialidad"),
        ("nivel_habilidad", "Nivel Habilidad"),
        ("area_asignada", "Área Asignada"),
        ("turno_trabajo", "Turno Trabajo"),
        ("fecha_contratacion", "Fecha Contratación (YYYY-MM-DD)"),
        ("productividad_promedio", "Productividad Promedio"),
    ]

    def menu(self):
        print("\n--- GESTIÓN DE EMPLEADOS ---")
        print("1. Listar empleados")
        print("2. Guardar empleado")
        print("3. Actualizar empleado")
        print("4. Eliminar empleado")
        print("5. Buscar empleado por ID")
        print("0. Volver")
        return input("Opción: ").strip()

    def pedir_id(self):
        return input("Ingrese ID del empleado: ").strip()

    def pedir_datos(self, actual=None, omitir_id=False):
        actual = actual or {}
        datos = {}
        for col, etiqueta in self.CAMPOS:
            if omitir_id and col == "id_empleado":
                datos[col] = ""
                continue
            prev = actual.get(col, "")
            extra = f" [{prev}]" if prev != "" else ""
            val = input(f"  {etiqueta}{extra}: ").strip()
            datos[col] = str(prev) if (val == "" and prev != "") else val
        return datos

    def mostrar_lista(self, filas):
        if not filas:
            print("\nNo hay empleados registrados.")
            return
        print("\n=== LISTA DE EMPLEADOS ===")
        for fila in filas:
            print(f"ID: {fila[0]} | N°: {fila[1]} | Nombre: {fila[2]} {fila[3]} | Área: {fila[7]} | Turno: {fila[8]}")

    def mostrar_detalle(self, fila):
        if not fila:
            print("\nEmpleado no encontrado.")
            return
        print("\n=== DETALLE DEL EMPLEADO ===")
        for (_, etiqueta), val in zip(self.CAMPOS, fila):
            print(f"  {etiqueta}: {'' if val is None else val}")

    def confirmar(self, texto):
        return input(f"{texto} (s/n): ").strip().lower() in ("s", "si", "sí")

    def mensaje(self, texto):
        print(texto)