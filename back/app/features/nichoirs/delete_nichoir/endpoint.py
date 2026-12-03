from flask import Blueprint, jsonify

from . import handler

bp = Blueprint("delete_nichoir", __name__)


@bp.delete("/nichoirs/<int:nichoir_id>")
def delete_nichoir(nichoir_id):
    """Supprime un nichoir (et toutes ses photos)."""
    supprime = handler.handle(nichoir_id)

    if not supprime:
        return jsonify(error="Nichoir introuvable"), 404

    return "", 204
