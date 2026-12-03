from flask import Blueprint, jsonify, request

from app.securite import connexion_requise

from . import handler

bp = Blueprint("create_nichoir", __name__)


@bp.post("/nichoirs")
@connexion_requise   # visiteur : 401. Professeur ou élève : OK
def create_nichoir():
    """Ajoute un nichoir. Corps JSON : {"name": "Nichoir 4", "location": "Potager"}"""
    body = request.get_json(silent=True)
    if not isinstance(body, dict):   # [1, 2] ou "texte" au lieu d'un objet JSON
        body = {}

    try:
        nichoir = handler.handle(name=body.get("name"), location=body.get("location"))
    except ValueError as error:
        return jsonify(error=str(error)), 400   # 400 = la demande est mal remplie

    return jsonify(nichoir), 201                # 201 = créé
