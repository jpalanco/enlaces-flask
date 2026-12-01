"""Facturas · una factura es de un cliente, y cada usuario es de un cliente."""
from flask import Blueprint, jsonify

from cuentas import quien_pide

bp = Blueprint("facturas", __name__)

CLIENTES = {1: "Acme", 2: "Globex"}
USUARIOS = {"ana": 1, "luis": 1, "eva": 2}
FACTURAS = {
    101: {"cliente": 1, "concepto": "Licencias", "total": 1200},
    102: {"cliente": 1, "concepto": "Soporte", "total": 300},
    201: {"cliente": 2, "concepto": "Formación", "total": 50},
}


def cliente_de(usuario):
    return USUARIOS.get(usuario)


@bp.route("/facturas")
def mis_facturas():
    cliente = cliente_de(quien_pide())
    return jsonify([factura for factura in FACTURAS.values() if factura["cliente"] == cliente])


@bp.route("/facturas/<int:ident>")
def ver_factura(ident):
    return jsonify(FACTURAS[ident])
