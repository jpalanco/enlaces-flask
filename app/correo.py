import re

CORREO = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.-]+$")


def es_correo(texto):
    """Comprueba la forma de una dirección de correo."""
    return bool(CORREO.match(texto))
