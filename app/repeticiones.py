def contar_repeticiones(valores):
    """Cuenta cuántas veces aparece cada valor."""
    cuentas = {}
    for v in valores:
        cuentas[v] = cuentas.get(v, 0) + 1
    return cuentas
