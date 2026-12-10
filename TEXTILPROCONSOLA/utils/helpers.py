def limpiar_texto(valor):
    if valor is None:
        return None
    texto = str(valor).strip()
    return None if texto == "" else texto


def es_entero_positivo(valor):
    if valor is None:
        return False
    texto = str(valor).strip()
    return texto.isdigit() and int(texto) > 0


def construir_dict_actual(campos, fila):
    if not fila:
        return {}
    return {
        col: ("" if val is None else str(val))
        for (col, _), val in zip(campos, fila)
    }