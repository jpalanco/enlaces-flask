def formatear_bytes(n):
    """Escribe un tamaño en bytes con la unidad más corta."""
    unidad = "B"
    for siguiente in ("KB", "MB", "GB", "TB"):
        if n < 1024:
            break
        n /= 1024
        unidad = siguiente
    if unidad == "B":
        return f"{int(n)} {unidad}"
    return f"{n:.1f} {unidad}"
