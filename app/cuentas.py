"""Cuentas · quién pide, enlaces guardados con dueño y plantillas públicas."""
from flask import Blueprint, abort, jsonify, request

bp = Blueprint("cuentas", __name__)

# Juguete: quien pide se identifica con una cabecera X-Usuario; no hay contraseñas.
GUARDADOS = {
    1: {"dueno": "ana", "titulo": "Informe de Ana", "url": "https://ejemplo.com/informes/ana"},
    2: {"dueno": "luis", "titulo": "Notas de Luis", "url": "https://ejemplo.com/notas/luis"},
}
PLANTILLAS = {
    1: {"titulo": "Alta de un servicio", "cuerpo": "Nombre, responsable y fecha de revisión."},
    2: {"titulo": "Entrega semanal", "cuerpo": "Hecho, en curso y bloqueos."},
}


def quien_pide():
    return request.headers.get("X-Usuario", "")


def es_de(ident, usuario):
    return GUARDADOS[ident]["dueno"] == usuario


@bp.route("/cuentas/mis-enlaces")
def mis_enlaces():
    usuario = quien_pide()
    return jsonify([enlace for enlace in GUARDADOS.values() if enlace["dueno"] == usuario])


@bp.route("/cuentas/enlaces/<int:ident>", methods=["PUT"])
def editar_enlace(ident):
    if not es_de(ident, quien_pide()):
        abort(403)
    cambios = request.get_json(silent=True) or {}
    if "titulo" in cambios:
        GUARDADOS[ident]["titulo"] = str(cambios["titulo"])
    return jsonify(GUARDADOS[ident])


@bp.route("/cuentas/enlaces/<int:ident>", methods=["DELETE"])
def borrar_enlace(ident):
    if not es_de(ident, quien_pide()):
        abort(403)
    GUARDADOS.pop(ident, None)
    return "", 204


@bp.route("/cuentas/plantillas")
def listar_plantillas():
    return jsonify(list(PLANTILLAS.values()))


@bp.route("/cuentas/plantillas/<int:ident>")
def ver_plantilla(ident):
    return jsonify(PLANTILLAS[ident])
