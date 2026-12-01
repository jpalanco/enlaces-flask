def primer_o_nada(valores, por_defecto=None):
    """El primer elemento de una lista, o `por_defecto` si está vacía."""
    return valores[0] if valores else por_defecto


def ultimo_o_nada(valores, por_defecto=None):
    """El último elemento de una lista, o `por_defecto` si está vacía."""
    return valores[-1] if valores else por_defecto
