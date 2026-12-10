def imprimir_encabezado(titulo, ancho=50, simbolo="="):
    print("\n" + simbolo * ancho)
    print(f"  {titulo}")
    print(simbolo * ancho)


def confirmar_accion(mensaje):
    resp = input(f"{mensaje} (s/n): ").strip().lower()
    return resp in ("s", "si", "sí", "y", "yes")


def imprimir_tabla_consola(columnas, etiquetas, filas, max_ancho=30):
    if not filas:
        print("\n[!] No hay registros para mostrar.")
        return

    encabezados = [etq.rstrip(":") for etq in etiquetas]
    anchos = [min(len(h), max_ancho) for h in encabezados]

    filas_str = []
    for fila in filas:
        fila_limpia = ["" if v is None else str(v) for v in fila]
        filas_str.append(fila_limpia)
        for idx, val in enumerate(fila_limpia):
            if idx < len(anchos):
                anchos[idx] = max(anchos[idx], min(len(val), max_ancho))

    anchos = [max(a, 4) for a in anchos]

    def recortar(texto, limite):
        return texto if len(texto) <= limite else texto[: limite - 3] + "..."

    borde = "+" + "+".join("-" * (a + 2) for a in anchos) + "+"
    cabecera = "| " + " | ".join(f"{recortar(h, a):<{a}}" for h, a in zip(encabezados, anchos)) + " |"

    print("\n" + borde)
    print(cabecera)
    print(borde)
    for fila in filas_str:
        celdas = [f"{recortar(val, a):<{a}}" for val, a in zip(fila, anchos)]
        print("| " + " | ".join(celdas) + " |")
    print(borde)
    print(f"Total de registros: {len(filas)}")