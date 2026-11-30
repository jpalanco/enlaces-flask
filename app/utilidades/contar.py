def contar_palabras(texto):
    """Cuenta las palabras de un texto."""
    return len(texto.split())


def contar_vocales(texto):
    """Cuenta las vocales, con tilde incluidas."""
    return sum(1 for c in texto.lower() if c in "aeiouáéíóúü")
