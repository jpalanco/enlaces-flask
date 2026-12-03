import re

from datetime import date

FECHA = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def es_fecha_iso(texto):
    """Comprueba que un texto sea una fecha ISO válida."""
    if not FECHA.match(texto):
        return False
    try:
        date.fromisoformat(texto)
        return True
    except ValueError:
        return False
