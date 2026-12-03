from flask import Blueprint, jsonify

from app.securite import utilisateur_connecte

bp = Blueprint("moi", __name__)


@bp.get("/auth/moi")
def moi():
    """Qui suis-je ? Le front s'en sert pour vérifier que son jeton est encore valable."""
    utilisateur = utilisateur_connecte()
    if utilisateur is None:
        return jsonify(role="visiteur"), 200
    return jsonify(utilisateur), 200
