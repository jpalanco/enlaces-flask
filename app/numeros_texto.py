def es_entero(texto):
    """Dice si un texto representa un entero."""
    try:
        int(texto)
        return True
    except ValueError:
        return False


def es_decimal(texto):
    """Dice si un texto representa un número con decimales."""
    try:
        float(texto)
        return True
    except ValueError:
        return False
