class MaquinaView:
    CAMPOS = [
        ("id_maquina", "MáquinaID"),
        ("numero_serie", "Número de Serie"),
        ("tipo", "Tipo"),
        ("marca", "Marca"),
        ("modelo", "Modelo"),
        ("anio_fabricacion", "Año Fabricación (YYYY)"),
        ("capacidad_produccion_hora", "Capacidad / Hora"),
        ("consumo_electrico", "Consumo Eléctrico"),
        ("ubicacion_planta", "Ubicación Planta"),
        ("estado", "Estado"),
        ("fecha_ultimo_mantenimiento", "Último Mantenimiento (YYYY-MM-DD)"),
    ]

    def menu(self):
        print("\n--- GESTIÓN DE MÁQUINAS ---")
        print("1. Listar máquinas")
        print("2. Guardar máquina")
        print("3. Actualizar máquina")
        print("4. Eliminar máquina")
        print("5. Buscar máquina por ID")
        print("0. Volver")
        return input("Opción: ").strip()

    def pedir_id(self):
        return input("Ingrese ID de la máquina: ").strip()

    def pedir_datos(self, actual=None, omitir_id=False):
        actual = actual or {}
        datos = {}
        for col, etiqueta in self.CAMPOS:
            if omitir_id and col == "id_maquina":
                datos[col] = ""
                continue
            prev = actual.get(col, "")
            extra = f" [{prev}]" if prev != "" else ""
            val = input(f"  {etiqueta}{extra}: ").strip()
            datos[col] = str(prev) if (val == "" and prev != "") else val
        return datos

    def mostrar_lista(self, filas):
        if not filas:
            print("\nNo hay máquinas registradas.")
            return
        print("\n=== LISTA DE MÁQUINAS ===")
        for fila in filas:
            print(f"ID: {fila[0]} | Serie: {fila[1]} | Tipo: {fila[2]} | Marca: {fila[3]} | Estado: {fila[9]}")

    def mostrar_detalle(self, fila):
        if not fila:
            print("\nMáquina no encontrada.")
            return
        print("\n=== DETALLE DE MÁQUINA ===")
        for (_, etiqueta), val in zip(self.CAMPOS, fila):
            print(f"  {etiqueta}: {'' if val is None else val}")

    def confirmar(self, texto):
        return input(f"{texto} (s/n): ").strip().lower() in ("s", "si", "sí")

    def mensaje(self, texto):
        print(texto)