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
        # On ne redirige que vers une adresse web (http/https), jamais vers javascript: ou data:
        if not result["url"].startswith(("http://", "https://")):
            return jsonify(error="Adresse d'image invalide"), 404
        return redirect(result["url"])

    reponse = Response(result["data"], mimetype=result["content_type"])
    reponse.headers["Content-Disposition"] = "inline"   # s'affiche, ne s'exécute jamais
    return reponse
