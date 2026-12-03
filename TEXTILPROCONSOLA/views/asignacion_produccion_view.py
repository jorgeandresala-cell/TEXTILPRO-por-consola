class AsignacionProduccionView:
    CAMPOS = [
        ("id_asignacion", "AsignaciónID"),
        ("id_orden", "OrdenID"),
        ("id_maquina", "MáquinaID"),
        ("codigo_lote", "Código Lote"),
        ("cantidad_asignada", "Cantidad Asignada"),
        ("cantidad_producida", "Cantidad Producida"),
        ("metros_consumidos", "Metros Consumidos"),
        ("tiempo_real_horas", "Tiempo Real (h)"),
        ("fecha_inicio", "Fecha Inicio (YYYY-MM-DD HH:MM:SS)"),
        ("fecha_fin", "Fecha Fin (YYYY-MM-DD HH:MM:SS)"),
        ("estado_asignacion", "Estado Asignación"),
        ("observaciones", "Observaciones"),
    ]

    def menu(self):
        print("\n--- GESTIÓN DE ASIGNACIONES DE PRODUCCIÓN ---")
        print("1. Listar asignaciones")
        print("2. Guardar asignación")
        print("3. Actualizar asignación")
        print("4. Eliminar asignación")
        print("5. Buscar asignación por ID")
        print("0. Volver")
        return input("Opción: ").strip()

    def pedir_id(self):
        return input("Ingrese ID de la asignación: ").strip()

    def pedir_datos(self, actual=None, omitir_id=False):
        actual = actual or {}
        datos = {}
        for col, etiqueta in self.CAMPOS:
            if omitir_id and col == "id_asignacion":
                datos[col] = ""
                continue
            prev = actual.get(col, "")
            extra = f" [{prev}]" if prev != "" else ""
            val = input(f"  {etiqueta}{extra}: ").strip()
            datos[col] = str(prev) if (val == "" and prev != "") else val
        return datos

    def mostrar_lista(self, filas):
        if not filas:
            print("\nNo hay asignaciones registradas.")
            return
        print("\n=== LISTA DE ASIGNACIONES DE PRODUCCIÓN ===")
        for fila in filas:
            print(
                f"ID: {fila[0]} | OrdenID: {fila[1]} | MaqID: {fila[2]} | "
                f"Lote: {fila[3]} | Prod: {fila[5]}/{fila[4]} | Estado: {fila[10]}"
            )

    def mostrar_detalle(self, fila):
        if not fila:
            print("\nAsignación no encontrada.")
            return
        print("\n=== DETALLE DE ASIGNACIÓN ===")
        for (_, etiqueta), val in zip(self.CAMPOS, fila):
            print(f"  {etiqueta}: {'' if val is None else val}")

    def confirmar(self, texto):
        return input(f"{texto} (s/n): ").strip().lower() in ("s", "si", "sí")

    def mensaje(self, texto):
        print(texto)
