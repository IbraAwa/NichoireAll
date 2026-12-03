from . import repository

ALLOWED_TYPES = {"image/jpeg", "image/png"}


def handle(nichoir_id=None, species=None, image_url=None, file=None, base_url=""):
    """Règles métier : on vérifie les données, puis on demande au repository d'enregistrer."""
    species = (species or "").strip() or None   # champ vide -> pas d'espèce

    try:
        nichoir_id = int(nichoir_id)
    except (TypeError, ValueError):
        raise ValueError("'nichoir_id' est obligatoire (nombre entier).")

    if not repository.nichoir_exists(nichoir_id):
        raise ValueError(f"Le nichoir n°{nichoir_id} n'existe pas.")

    if not image_url and file is None:
        raise ValueError("Il faut une 'image_url' (JSON) ou un fichier 'photo' (multipart).")

    image_data = None
    content_type = None
    if file is not None:
        if file.mimetype not in ALLOWED_TYPES:
            raise ValueError("Seuls les fichiers JPEG et PNG sont acceptés.")
        image_data = file.read()
        content_type = file.mimetype

    row = repository.insert_photo(nichoir_id, species, image_url, image_data, content_type)

    return {
        "id": row["id"],
        "nichoir_id": row["nichoir_id"],
        "species": row["species"],
        # Photo envoyée en fichier -> on la sert via GET /photos/<id>/image
        "image_url": row["image_url"] or f"{base_url}photos/{row['id']}/image",
        "taken_at": row["taken_at"],
    }
