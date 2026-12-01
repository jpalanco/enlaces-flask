def interseccion(a, b):
    """Elementos que están en las dos listas, sin repetidos."""
    return sorted(set(a) & set(b))


def union(a, b):
    """Elementos que están en alguna de las dos listas, sin repetidos."""
    return sorted(set(a) | set(b))
