ROMANOS = [(1000, "M"), (900, "CM"), (500, "D"), (400, "CD"), (100, "C"), (90, "XC"), (50, "L"), (40, "XL"), (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I")]


def a_romano(n):
    """Convierte un número entero positivo en numeración romana."""
    resultado = ""
    for valor, letra in ROMANOS:
        while n >= valor:
            resultado += letra
            n -= valor
    return resultado
