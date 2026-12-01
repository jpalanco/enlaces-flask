def es_par(n):
    """Dice si un número es par."""
    return n % 2 == 0


def es_multiplo_de(n, divisor):
    """Dice si `n` es múltiplo de `divisor`."""
    return divisor != 0 and n % divisor == 0
