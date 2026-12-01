def porcentaje(parte, total):
    """Devuelve la parte como porcentaje del total."""
    if total == 0:
        return 0.0
    return 100.0 * parte / total
