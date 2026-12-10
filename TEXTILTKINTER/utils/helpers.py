def limpiar_valor(valor):
    if valor is None:
        return None
    texto = str(valor).strip()
    return None if texto == "" else texto


def fila_a_dict(campos, fila):
    if not fila:
        return {}
    return {
        col: ("" if val is None else str(val))
        for (col, _), val in zip(campos, fila)
    }