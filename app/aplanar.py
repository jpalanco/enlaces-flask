def aplanar(listas):
    """Convierte una lista de listas en una sola lista."""
    return [elemento for lista in listas for elemento in lista]
