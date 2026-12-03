from flask import Blueprint, jsonify, request

from . import handler

bp = Blueprint("get_photos", __name__)


@bp.get("/photos")
def get_photos():
    """
    Toutes les photos, de la plus récente à la plus ancienne.
    Filtre facultatif : /photos?nichoir_id=2
    """
    nichoir_id = request.args.get("nichoir_id", type=int)
    photos = handler.handle(nichoir_id=nichoir_id, base_url=request.host_url)
    return jsonify(photos), 200
