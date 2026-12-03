class OrdenView:
    CAMPOS = [
        ("id_orden", "OrdenID"),
        ("numero_orden", "N° Orden"),
        ("fecha_emision", "Fecha Emisión (YYYY-MM-DD)"),
        ("id_cliente", "ClienteID"),
        ("id_producto", "ProductoID"),
        ("cantidad", "Cantidad"),
        ("especificaciones_especiales", "Especificaciones"),
        ("fecha_entrega_comprometida", "Fecha Entrega (YYYY-MM-DD)"),
        ("prioridad", "Prioridad"),
        ("estado_actual", "Estado Actual"),
    ]

    def menu(self):
        print("\n--- GESTIÓN DE ÓRDENES DE PRODUCCIÓN ---")
        print("1. Listar órdenes")
        print("2. Guardar orden")
        print("3. Actualizar orden")
        print("4. Eliminar orden")
        print("5. Buscar orden por ID")
        print("0. Volver")
        return input("Opción: ").strip()

    def pedir_id(self):
        return input("Ingrese ID de la orden: ").strip()

    def pedir_datos(self, actual=None, omitir_id=False):
        actual = actual or {}
        datos = {}
        for col, etiqueta in self.CAMPOS:
            if omitir_id and col == "id_orden":
                datos[col] = ""
                continue
            prev = actual.get(col, "")
            extra = f" [{prev}]" if prev != "" else ""
            val = input(f"  {etiqueta}{extra}: ").strip()
            datos[col] = str(prev) if (val == "" and prev != "") else val
        return datos

    def mostrar_lista(self, filas):
        if not filas:
            print("\nNo hay órdenes registradas.")
            return
        print("\n=== LISTA DE ÓRDENES DE PRODUCCIÓN ===")
        for fila in filas:
            print(f"ID: {fila[0]} | N°: {fila[1]} | ClienteID: {fila[3]} | ProdID: {fila[4]} | Cant: {fila[5]} | Estado: {fila[9]}")

    def mostrar_detalle(self, fila):
        if not fila:
            print("\nOrden no encontrada.")
            return
        print("\n=== DETALLE DE LA ORDEN ===")
        for (_, etiqueta), val in zip(self.CAMPOS, fila):
            print(f"  {etiqueta}: {'' if val is None else val}")

    def confirmar(self, texto):
        return input(f"{texto} (s/n): ").strip().lower() in ("s", "si", "sí")

    def mensaje(self, texto):
        print(texto)