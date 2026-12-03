from flask import Blueprint, jsonify, request

from . import handler

bp = Blueprint("update_nichoir", __name__)


@bp.put("/nichoirs/<int:nichoir_id>")   # déjà fait : la route PUT /nichoirs/2
def update_nichoir(nichoir_id):
    """
    MISSION 3 · ÉTAPE 1 — Le HTTP
    Le front envoie du JSON : {"name": "Nouveau nom", "location": "Nouveau lieu"}

    Modèle à regarder : app/features/nichoirs/create_nichoir/endpoint.py
    """
    body = request.get_json(silent=True) or {}   # déjà fait : le JSON envoyé par le front

    # TODO 1 : appeler le handler DANS un try / except, comme dans create_nichoir :
    #          try:
    #              nichoir = handler.handle(nichoir_id, name=body.get("name"), location=body.get("location"))
    #          except ValueError as error:
    #              return jsonify(error=str(error)), 400

    # TODO 2 : si nichoir vaut None (il n'existe pas) -> erreur 404 "Nichoir introuvable"

    # TODO 3 : sinon -> renvoyer le nichoir modifié avec le code 200 :
    #          return jsonify(nichoir), 200

    raise NotImplementedError("update_nichoir/endpoint.py")   # <- efface cette ligne quand c'est codé
