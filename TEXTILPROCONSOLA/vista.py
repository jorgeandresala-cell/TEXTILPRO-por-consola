class VistaConsola:
    @staticmethod
    def mostrar_menu_principal(modulos):
        print("\n" + "=" * 55)
        print("        TEXTILPRO CRUD (MVC - CONSOLA)")
        print("=" * 55)
        for i, mod in enumerate(modulos, start=1):
            print(f"  {i}. {mod['nombre']} ({mod['tabla']})")
        print("  0. Salir")
        print("=" * 55)
        return input("Seleccione una opción: ").strip()

    @staticmethod
    def mostrar_menu_tabla(nombre_modulo, pk):
        print("\n" + "-" * 55)
        print(f"  GESTIÓN DE {nombre_modulo.upper()}")
        print("-" * 55)
        print("  1. Listar todos")
        print("  2. Guardar nuevo registro")
        print(f"  3. Actualizar por {pk}")
        print(f"  4. Eliminar por {pk}")
        print(f"  5. Buscar por {pk}")
        print("  0. Volver al menú principal")
        print("-" * 55)
        return input("Elija una acción: ").strip()

    @staticmethod
    def imprimir_tabla(columnas, etiquetas, filas):
        if not filas:
            print("\n[!] No hay registros para mostrar.")
            return

        encabezados = [etq.rstrip(":") for etq in etiquetas]
        anchos = [len(h) for h in encabezados]

        filas_str = []
        for fila in filas:
            fila_limpia = ["" if v is None else str(v) for v in fila]
            filas_str.append(fila_limpia)
            for idx, val in enumerate(fila_limpia):
                if len(val) > anchos[idx]:
                    anchos[idx] = min(len(val), 35)

        anchos = [max(a, 4) for a in anchos]

        def recorte(texto, max_len):
            return texto if len(texto) <= max_len else texto[: max_len - 3] + "..."

        linea_sep = "+" + "+".join("-" * (a + 2) for a in anchos) + "+"
        cabecera_fmt = "| " + " | ".join(f"{h:<{a}}" for h, a in zip(encabezados, anchos)) + " |"

        print("\n" + linea_sep)
        print(cabecera_fmt)
        print(linea_sep)
        for fila in filas_str:
            celdas = [f"{recorte(val, a):<{a}}" for val, a in zip(fila, anchos)]
            print("| " + " | ".join(celdas) + " |")
        print(linea_sep)
        print(f"Total de registros: {len(filas)}")

    @staticmethod
    def imprimir_registro(columnas, etiquetas, fila):
        if not fila:
            print("\n[!] Registro no encontrado.")
            return
        print("\n--- Detalle del registro ---")
        for col, etq, val in zip(columnas, etiquetas, fila):
            print(f"  {etq.rstrip(':')} ({col}): {'' if val is None else val}")

    @staticmethod
    def pedir_pk(pk):
        return input(f"Ingrese el valor de '{pk}': ").strip()

    @staticmethod
    def pedir_datos_formulario(columnas, etiquetas, pk, omitir_pk=False, actual=None):
        actual = actual or {}
        datos = {}
        print("\nIngrese los datos (deje vacío para NULL o auto-incremental en ID):")
        for col, etq in zip(columnas, etiquetas):
            if omitir_pk and col == pk:
                datos[col] = ""
                continue
            valor_previo = actual.get(col, "")
            sufijo = f" [actual: {valor_previo}]" if valor_previo != "" else ""
            prompt = f"  {etq.rstrip(':')}{sufijo}: "
            entrada = input(prompt).strip()
            if entrada == "" and valor_previo != "":
                datos[col] = str(valor_previo)
            else:
                datos[col] = entrada
        return datos

    @staticmethod
    def confirmar(mensaje):
        resp = input(f"{mensaje} (s/n): ").strip().lower()
        return resp in ("s", "si", "sí", "y", "yes")

    @staticmethod
    def mensaje(texto):
        print(texto)