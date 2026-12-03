from flask import Blueprint, jsonify, request

from app.securite import connexion_requise

from . import handler

bp = Blueprint("update_nichoir", __name__)


@bp.put("/nichoirs/<int:nichoir_id>")
@connexion_requise   # visiteur : 401. Professeur ou élève : OK
def update_nichoir(nichoir_id):
    """Modifie un nichoir. Corps JSON : {"name": "Nouveau nom", "location": "Nouveau lieu"}"""
    body = request.get_json(silent=True)
    if not isinstance(body, dict):   # [1, 2] ou "texte" au lieu d'un objet JSON
        body = {}

    try:
        nichoir = handler.handle(nichoir_id, name=body.get("name"), location=body.get("location"))
    except ValueError as error:
        return jsonify(error=str(error)), 400

    if nichoir is None:
        return jsonify(error="Nichoir introuvable"), 404

    return jsonify(nichoir), 200
