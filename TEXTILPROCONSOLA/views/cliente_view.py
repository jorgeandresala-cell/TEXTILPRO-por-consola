class ClienteView:
    CAMPOS = [
        ("id_cliente", "ClienteID"),
        ("codigo", "Código"),
        ("razon_social", "Razón Social"),
        ("RUC", "RUC / NIT"),
        ("direccion_fiscal", "Dirección"),
        ("telefono", "Teléfono"),
        ("correo_electronico", "Correo"),
        ("persona_contacto", "Contacto"),
        ("limite_credito", "Límite Crédito"),
        ("condiciones_pago", "Cond. Pago"),
        ("categoria_volumen_compras", "Categoría"),
    ]

    def menu(self):
        print("\n--- GESTIÓN DE CLIENTES ---")
        print("1. Listar clientes")
        print("2. Guardar cliente")
        print("3. Actualizar cliente")
        print("4. Eliminar cliente")
        print("5. Buscar cliente por ID")
        print("0. Volver")
        return input("Opción: ").strip()

    def pedir_id(self):
        return input("Ingrese ID del cliente: ").strip()

    def pedir_datos(self, actual=None, omitir_id=False):
        actual = actual or {}
        datos = {}
        for col, etiqueta in self.CAMPOS:
            if omitir_id and col == "id_cliente":
                datos[col] = ""
                continue
            prev = actual.get(col, "")
            extra = f" [{prev}]" if prev != "" else ""
            val = input(f"  {etiqueta}{extra}: ").strip()
            datos[col] = str(prev) if (val == "" and prev != "") else val
        return datos

    def mostrar_lista(self, filas):
        if not filas:
            print("\nNo hay clientes registrados.")
            return
        print("\n=== LISTA DE CLIENTES ===")
        for fila in filas:
            print(f"ID: {fila[0]} | Código: {fila[1]} | Razón Social: {fila[2]} | RUC: {fila[3]} | Tel: {fila[5]}")

    def mostrar_detalle(self, fila):
        if not fila:
            print("\nCliente no encontrado.")
            return
        print("\n=== DETALLE DEL CLIENTE ===")
        for (_, etiqueta), val in zip(self.CAMPOS, fila):
            print(f"  {etiqueta}: {'' if val is None else val}")

    def confirmar(self, texto):
        return input(f"{texto} (s/n): ").strip().lower() in ("s", "si", "sí")

    def mensaje(self, texto):
        print(texto)