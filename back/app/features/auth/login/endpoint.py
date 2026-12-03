from flask import Blueprint, jsonify, request

from . import handler

bp = Blueprint("login", __name__)


@bp.post("/auth/login")
def login():
    """Se connecter. Corps JSON : {"username": "eleve", "password": "…"}"""
    body = request.get_json(silent=True) or {}

    try:
        session = handler.handle(username=body.get("username"), password=body.get("password"))
    except handler.ConnexionRefusee as error:
        return jsonify(error=str(error)), 401   # 401 = pas autorisé

    return jsonify(session), 200
