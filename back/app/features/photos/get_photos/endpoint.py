from flask import Blueprint, jsonify, request

from . import handler

bp = Blueprint("get_photos", __name__)


@bp.get("/photos")
def get_photos():
    """
    Toutes les photos, de la plus récente à la plus ancienne.
    Filtre facultatif : /photos?nichoir_id=2
    """
    nichoir_id = request.args.get("nichoir_id")
    if nichoir_id is not None:
        if not nichoir_id.isdigit():
            return jsonify(error="'nichoir_id' doit être un nombre entier."), 400
        nichoir_id = int(nichoir_id)
    photos = handler.handle(nichoir_id=nichoir_id, base_url=request.host_url)
    return jsonify(photos), 200
