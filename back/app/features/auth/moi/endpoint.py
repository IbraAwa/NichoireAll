from flask import Blueprint, jsonify

from . import handler

bp = Blueprint("moi", __name__)


@bp.get("/auth/moi")
def moi():
    """Qui suis-je ? Le front s'en sert au chargement de chaque page pour vérifier sa session."""
    return jsonify(handler.handle()), 200
