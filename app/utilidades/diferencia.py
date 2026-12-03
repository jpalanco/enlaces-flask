def diferencia(a, b):
    """Los que están en `a` y no en `b`."""
    return sorted(set(a) - set(b))


def diferencia_simetrica(a, b):
    """Los que están en una lista pero no en la otra."""
    return sorted(set(a) ^ set(b))
