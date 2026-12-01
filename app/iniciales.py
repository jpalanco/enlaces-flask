def iniciales(nombre):
    """Devuelve las iniciales de un nombre completo: `José Ramón Palanco` → `J. R. P.`"""
    return " ".join(p[0].upper() + "." for p in nombre.split() if p)
