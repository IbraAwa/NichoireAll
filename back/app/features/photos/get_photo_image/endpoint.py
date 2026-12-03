from flask import Blueprint, Response, jsonify, redirect

from . import handler

bp = Blueprint("get_photo_image", __name__)


@bp.get("/photos/<int:photo_id>/image")
def get_photo_image(photo_id):
    """Renvoie l'image elle-même (à ouvrir dans un navigateur ou une balise <img>)."""
    result = handler.handle(photo_id)

    if result is None:
        return jsonify(error="Photo introuvable"), 404
    if result["kind"] == "url":
        return redirect(result["url"])
    return Response(result["data"], mimetype=result["content_type"])
