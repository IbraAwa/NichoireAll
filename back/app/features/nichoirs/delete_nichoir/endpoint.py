from flask import Blueprint, jsonify

from . import handler

bp = Blueprint("delete_nichoir", __name__)


@bp.delete("/nichoirs/<int:nichoir_id>")   # déjà fait : la route DELETE /nichoirs/3
def delete_nichoir(nichoir_id):
    """
    MISSION 2 · ÉTAPE 1 — Le HTTP
    Même principe que la mission 1 : regarde app/features/photos/delete_photo/endpoint.py
    """
    # TODO 1 : appeler le handler et garder le résultat (True / False)

    # TODO 2 : si le nichoir n'a pas été supprimé -> erreur 404 "Nichoir introuvable"

    # TODO 3 : sinon -> réponse vide avec le code 204

    raise NotImplementedError("delete_nichoir/endpoint.py")   # <- efface cette ligne quand c'est codé
