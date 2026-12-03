from flask import Blueprint, jsonify

from . import handler

bp = Blueprint("delete_photo", __name__)


@bp.delete("/photos/<int:photo_id>")
def delete_photo(photo_id):
    """Supprime une photo."""
    supprimee = handler.handle(photo_id)

    if not supprimee:
        return jsonify(error="Photo introuvable"), 404

    return "", 204
