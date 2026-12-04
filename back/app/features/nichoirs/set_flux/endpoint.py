from flask import Blueprint, jsonify, request

from app.securite import connexion_requise

from . import handler

bp = Blueprint("set_flux", __name__)


@bp.put("/nichoirs/<int:nichoir_id>/flux")
@connexion_requise   # visiteur : 401. Le Raspberry se connecte avec le compte eleve
def set_flux(nichoir_id):
    """
    Le Raspberry annonce l'adresse de son direct vidéo (5_flux_video.py, toutes les minutes).
    Corps JSON : {"flux_url": "http://10.10.23.83:8080/stream.mjpg"}  ou  {"flux_url": null} pour l'effacer.
    """
    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        body = {}

    try:
        nichoir = handler.handle(nichoir_id, body.get("flux_url"))
    except ValueError as error:
        return jsonify(error=str(error)), 400

    if nichoir is None:
        return jsonify(error="Nichoir introuvable"), 404

    return jsonify(nichoir), 200
