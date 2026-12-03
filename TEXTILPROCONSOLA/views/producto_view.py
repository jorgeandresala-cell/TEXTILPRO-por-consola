class ProductoView:
    CAMPOS = [
        ("id_producto", "ProductoID"),
        ("codigo", "Código"),
        ("nombre", "Nombre"),
        ("categoria", "Categoría"),
        ("subcategoria", "Subcategoría"),
        ("composicion", "Composición"),
        ("dimensiones", "Dimensiones"),
        ("peso", "Peso"),
        ("colores_disponibles", "Colores Disponibles"),
        ("procesos_fabricacion", "Procesos Fabricación"),
        ("tiempo_estandar_produccion", "Tiempo Estándar"),
        ("costo_objetivo", "Costo Objetivo"),
    ]

    def menu(self):
        print("\n--- GESTIÓN DE PRODUCTOS ---")
        print("1. Listar productos")
        print("2. Guardar producto")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Buscar producto por ID")
        print("0. Volver")
        return input("Opción: ").strip()

    def pedir_id(self):
        return input("Ingrese ID del producto: ").strip()

    def pedir_datos(self, actual=None, omitir_id=False):
        actual = actual or {}
        datos = {}
        for col, etiqueta in self.CAMPOS:
            if omitir_id and col == "id_producto":
                datos[col] = ""
                continue
            prev = actual.get(col, "")
            extra = f" [{prev}]" if prev != "" else ""
            val = input(f"  {etiqueta}{extra}: ").strip()
            datos[col] = str(prev) if (val == "" and prev != "") else val
        return datos

    def mostrar_lista(self, filas):
        if not filas:
            print("\nNo hay productos registrados.")
            return
        print("\n=== LISTA DE PRODUCTOS ===")
        for fila in filas:
            print(f"ID: {fila[0]} | Código: {fila[1]} | Nombre: {fila[2]} | Categoría: {fila[3]} | Costo: {fila[11]}")

    def mostrar_detalle(self, fila):
        if not fila:
            print("\nProducto no encontrado.")
            return
        print("\n=== DETALLE DEL PRODUCTO ===")
        for (_, etiqueta), val in zip(self.CAMPOS, fila):
            print(f"  {etiqueta}: {'' if val is None else val}")

    def confirmar(self, texto):
        return input(f"{texto} (s/n): ").strip().lower() in ("s", "si", "sí")

    def mensaje(self, texto):
        print(texto)