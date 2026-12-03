from flask import Blueprint, jsonify

from . import handler

bp = Blueprint("delete_photo", __name__)


@bp.delete("/photos/<int:photo_id>")   # déjà fait : la route DELETE /photos/3
def delete_photo(photo_id):
    """
    MISSION 1 · ÉTAPE 1 — Le HTTP (la porte d'entrée)
    Reçoit la demande du front, appelle le handler, répond avec le bon code.
    """
    # TODO 1 : appeler handler.handle(photo_id) et garder le résultat dans une variable
    #          (le handler renverra True si la photo est supprimée, False sinon)

    # TODO 2 : si la photo n'a pas été supprimée (résultat False) :
    #          return jsonify(error="Photo introuvable"), 404

    # TODO 3 : sinon :
    #          return "", 204        (204 = « c'est fait, je n'ai rien à te renvoyer »)

    raise NotImplementedError("delete_photo/endpoint.py")   # <- efface cette ligne quand c'est codé
