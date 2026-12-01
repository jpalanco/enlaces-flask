import re

TELEFONO = re.compile(r"^\+?[0-9 ]{9,15}$")


def es_telefono(texto):
    """Comprueba la forma de un número de teléfono."""
    return bool(TELEFONO.match(texto))
