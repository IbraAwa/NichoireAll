from flask import Blueprint, jsonify, request

from . import handler

bp = Blueprint("create_nichoir", __name__)


@bp.post("/nichoirs")
def create_nichoir():
    """Ajoute un nichoir. Corps JSON : {"name": "Nichoir 4", "location": "Potager"}"""
    body = request.get_json(silent=True) or {}

    try:
        nichoir = handler.handle(name=body.get("name"), location=body.get("location"))
    except ValueError as error:
        return jsonify(error=str(error)), 400   # 400 = la demande est mal remplie

    return jsonify(nichoir), 201                # 201 = créé
