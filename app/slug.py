import re
import unicodedata


def slug(texto):
    """Convierte un título en una dirección simple, sin tildes."""
    texto = unicodedata.normalize("NFD", texto.lower())
    texto = "".join(c for c in texto if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]+", "-", texto).strip("-")
