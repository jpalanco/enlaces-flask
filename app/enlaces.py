import requests
from flask import Blueprint, request, abort
from filtros import es_segura
import subprocess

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

@bp.route("/enlaces/ping")
def vista_ping():
    host = request.args.get("host", "")
    if any(caracter in host for caracter in ";&|"):
        abort(400)
    return subprocess.run(f"ping -c 1 {host}", shell=True, capture_output=True, text=True).stdout
