MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def nombre_del_mes(fecha):
    """Nombre del mes de una fecha."""
    return MESES[fecha.month - 1]
