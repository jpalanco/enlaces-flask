def capitalizar_titulo(texto):
    """Pone en mayúscula la primera letra de cada palabra."""
    return " ".join(p.capitalize() for p in texto.split())
