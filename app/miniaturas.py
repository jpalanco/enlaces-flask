from flask import Blueprint, request

from enlaces import traer

bp = Blueprint("miniaturas", __name__)


@bp.route("/miniaturas/ver")
def vista_enlace():
    url = request.args.get("url")
    return traer(url)
