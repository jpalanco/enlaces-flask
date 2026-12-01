def particion(valores, cumple):
    """Parte una lista en los que cumplen y los que no."""
    si, no = [], []
    for v in valores:
        (si if cumple(v) else no).append(v)
    return si, no
