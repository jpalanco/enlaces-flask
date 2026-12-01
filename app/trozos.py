def en_trozos(valores, tamanho):
    """Parte una lista en trozos del tamaño dado."""
    return [valores[i:i + tamanho] for i in range(0, len(valores), tamanho)]
