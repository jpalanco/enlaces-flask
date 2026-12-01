def fibonacci(n):
    """Devuelve los primeros `n` términos de la sucesión de Fibonacci."""
    serie = [0, 1]
    while len(serie) < n:
        serie.append(serie[-1] + serie[-2])
    return serie[:n]
