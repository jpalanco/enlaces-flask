def a_tanto_por_ciento(proporcion, decimales=1):
    """Escribe una proporción como porcentaje: 0.256 → `25,6 %`."""
    return f"{100 * proporcion:.{decimales}f}".replace(".", ",") + " %"
