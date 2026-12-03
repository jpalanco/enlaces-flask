def es_palindromo(texto):
    """Dice si un texto se lee igual al revés, sin importar espacios ni mayúsculas."""
    limpio = "".join(c for c in texto.lower() if c.isalnum())
    return limpio == limpio[::-1]
