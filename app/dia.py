from datetime import date, datetime


def a_medianoche(fecha):
    """Deja una fecha sin hora."""
    if isinstance(fecha, datetime):
        return fecha.date()
    return fecha


def entre(fecha, inicio, fin):
    """Dice si una fecha está entre dos fechas, ambos incluidos."""
    return inicio <= a_medianoche(fecha) <= fin
