from flask import Blueprint, jsonify, request

from app.securite import connexion_requise

from . import handler

bp = Blueprint("create_photo", __name__)


@bp.post("/photos")
@connexion_requise   # visiteur : 401. Professeur ou élève : OK
def create_photo():
    """
    Deux façons d'ajouter une photo :
    - JSON      : {"nichoir_id": 1, "species": "Mésange bleue", "image_url": "https://..."}
    - multipart : fichier "photo" + champ "nichoir_id" (+ "species" facultatif)
                  -> c'est ce que le Raspberry du nichoir enverra
    """
    try:
        if "photo" in request.files:
            photo = handler.handle(
                nichoir_id=request.form.get("nichoir_id"),
                species=request.form.get("species"),
                file=request.files["photo"],
                base_url=request.host_url,
            )
        else:
            body = request.get_json(silent=True)
            if not isinstance(body, dict):
                body = {}
            photo = handler.handle(
                nichoir_id=body.get("nichoir_id"),
                species=body.get("species"),
                image_url=body.get("image_url"),
                base_url=request.host_url,
            )
    except ValueError as error:
        return jsonify(error=str(error)), 400

    return jsonify(photo), 201
