def duracion_legible(segundos):
    """Escribe una duración: 3723 → `1 h 2 min 3 s`."""
    minutos, segundos = divmod(int(segundos), 60)
    horas, minutos = divmod(minutos, 60)
    return f"{horas} h {minutos} min {segundos} s"
