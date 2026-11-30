import requests
from flask import Blueprint, request, abort
from filtros import es_segura
from remoto import obtener_remoto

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

@bp.route("/enlaces/preview")
def vista_preview():
    url = request.args.get("url")
    return obtener_remoto(url)
