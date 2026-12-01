def formatear_miles(n, separador="."):
    """Escribe un número con separador de miles."""
    return f"{n:,}".replace(",", separador)
