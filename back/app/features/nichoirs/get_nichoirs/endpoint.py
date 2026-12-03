from flask import Blueprint, jsonify

from . import handler

bp = Blueprint("get_nichoirs", __name__)


@bp.get("/nichoirs")
def get_nichoirs():
    """Liste des nichoirs avec leur nombre de photos."""
    return jsonify(handler.handle()), 200
