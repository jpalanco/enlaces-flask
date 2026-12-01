import unicodedata


def sin_acentos(texto):
    """Quita los acentos de un texto."""
    return "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn")
