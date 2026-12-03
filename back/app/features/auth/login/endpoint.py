from flask import Blueprint, jsonify, request

from app.securite import noter_essai_rate, oublier_essais, trop_d_essais

from . import handler

bp = Blueprint("login", __name__)


@bp.post("/auth/login")
def login():
    """Se connecter. Corps JSON : {"username": "eleve", "password": "…"}"""
    ip = request.remote_addr or "?"
    if trop_d_essais(ip):
        return jsonify(error="Trop d'essais ratés. Réessaie dans 5 minutes."), 429   # 429 = trop de demandes

    body = request.get_json(silent=True)
    if not isinstance(body, dict):
        body = {}

    try:
        session = handler.handle(username=body.get("username"), password=body.get("password"))
    except handler.ConnexionRefusee as error:
        noter_essai_rate(ip)
        return jsonify(error=str(error)), 401   # 401 = pas autorisé

    oublier_essais(ip)
    return jsonify(session), 200
