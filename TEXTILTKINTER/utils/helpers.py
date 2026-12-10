def limpiar_valor(valor):
    if valor is None:
        return None
    if isinstance(valor, str):
        texto = valor.strip()
        return texto if texto != "" else None
    return valor


def fila_a_dict(campos, fila):
    if not fila:
        return {}
    return {
        col: ("" if val is None else str(val))
        for (col, _), val in zip(campos, fila)
    }