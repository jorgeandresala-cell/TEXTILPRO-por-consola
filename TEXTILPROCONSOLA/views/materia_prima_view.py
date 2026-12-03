class MateriaPrimaView:
    CAMPOS = [
        ("id_materia", "MateriaID"),
        ("codigo", "Código"),
        ("descripcion", "Descripción"),
        ("tipo", "Tipo"),
        ("unidad_medida", "Unidad de Medida"),
        ("caracteristicas_tecnicas", "Características Técnicas"),
        ("proveedor_principal", "Proveedor Principal"),
        ("pais_origen", "País de Origen"),
        ("precio_unitario", "Precio Unitario"),
        ("stock_minimo", "Stock Mínimo"),
    ]

    def menu(self):
        print("\n--- GESTIÓN DE MATERIAS PRIMAS ---")
        print("1. Listar materias primas")
        print("2. Guardar materia prima")
        print("3. Actualizar materia prima")
        print("4. Eliminar materia prima")
        print("5. Buscar materia prima por ID")
        print("0. Volver")
        return input("Opción: ").strip()

    def pedir_id(self):
        return input("Ingrese ID de la materia prima: ").strip()

    def pedir_datos(self, actual=None, omitir_id=False):
        actual = actual or {}
        datos = {}
        for col, etiqueta in self.CAMPOS:
            if omitir_id and col == "id_materia":
                datos[col] = ""
                continue
            prev = actual.get(col, "")
            extra = f" [{prev}]" if prev != "" else ""
            val = input(f"  {etiqueta}{extra}: ").strip()
            datos[col] = str(prev) if (val == "" and prev != "") else val
        return datos

    def mostrar_lista(self, filas):
        if not filas:
            print("\nNo hay materias primas registradas.")
            return
        print("\n=== LISTA DE MATERIAS PRIMAS ===")
        for fila in filas:
            print(f"ID: {fila[0]} | Código: {fila[1]} | Descripción: {fila[2]} | Precio: {fila[8]} | Stock Mín: {fila[9]}")

    def mostrar_detalle(self, fila):
        if not fila:
            print("\nMateria prima no encontrada.")
            return
        print("\n=== DETALLE DE MATERIA PRIMA ===")
        for (_, etiqueta), val in zip(self.CAMPOS, fila):
            print(f"  {etiqueta}: {'' if val is None else val}")

    def confirmar(self, texto):
        return input(f"{texto} (s/n): ").strip().lower() in ("s", "si", "sí")

    def mensaje(self, texto):
        print(texto)