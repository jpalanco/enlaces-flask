def agrupar_por(valores, clave):
    """Agrupa los valores por el resultado de `clave`."""
    grupos = {}
    for v in valores:
        grupos.setdefault(clave(v), []).append(v)
    return grupos
