import re


def snake_a_camel(nombre):
    """Convierte `mi_variable` en `miVariable`."""
    partes = nombre.split("_")
    return partes[0] + "".join(p.capitalize() for p in partes[1:])


def camel_a_snake(nombre):
    """Convierte `miVariable` en `mi_variable`."""
    return re.sub(r"(?<!^)(?=[A-Z])", "_", nombre).lower()
