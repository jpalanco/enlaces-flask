def unicos(valores):
    """Quita los repetidos conservando el orden."""
    vistos = set()
    return [v for v in valores if not (v in vistos or vistos.add(v))]
