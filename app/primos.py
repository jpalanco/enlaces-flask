def es_primo(n):
    """Dice si un número es primo."""
    if n < 2:
        return False
    return all(n % d for d in range(2, int(n ** 0.5) + 1))
