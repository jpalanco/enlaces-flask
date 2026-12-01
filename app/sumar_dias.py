from datetime import date, timedelta


def sumar_dias(fecha, dias):
    """Suma días a una fecha."""
    return fecha + timedelta(days=dias)
