import requests
from flask import Blueprint, request, abort
from filtros import es_segura

bp = Blueprint("enlaces", __name__)


@bp.route("/enlaces/descargar")
def vista_descargar():
    url = request.args.get("url")
    return traer(url)


def traer(url):
    if not es_segura(url):
        abort(403)
    return bajar(url)


def bajar(url):
    return requests.get(url, timeout=3).text

GUARDADOS = {
    1: {"dueno": "ana", "url": "https://ejemplo.com/informes/ana"},
    2: {"dueno": "luis", "url": "https://ejemplo.com/informes/luis"},
}


@bp.route("/enlaces/guardados/<int:id>")
def vista_guardado(id):
    return traer(GUARDADOS[id]["url"])
