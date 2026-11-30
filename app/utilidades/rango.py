from datetime import date, timedelta


def rango_fechas(inicio, fin):
    """Lista de fechas desde `inicio` hasta `fin`, ambos incluidos."""
    return [inicio + timedelta(days=i) for i in range((fin - inicio).days + 1)]
