def recortar(texto, largo, sufijo="…"):
    """Recorta un texto a una longitud y añade un sufijo."""
    if len(texto) <= largo:
        return texto
    return texto[:largo] + sufijo


def quitar_espacios_dobles(texto):
    """Deja un solo espacio entre palabras."""
    return " ".join(texto.split())
