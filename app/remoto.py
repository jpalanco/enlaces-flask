import requests


def obtener_remoto(url, timeout=3):
    """Devuelve el cuerpo de una URL remota."""
    return requests.get(url, timeout=timeout).text
