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

CUPONES = {"BIENVENIDA": 1}


@bp.route("/enlaces/canjear")
def vista_canjear():
    codigo = request.args.get("codigo", "")
    if CUPONES.get(codigo, 0) < 1:
        abort(409)
    CUPONES[codigo] -= 1
    return "canjeado"
