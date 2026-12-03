from urllib.parse import urlparse

from app.securite import texte

from . import repository

ALLOWED_TYPES = {"image/jpeg", "image/png"}

# Les premiers octets d'un vrai fichier JPEG ou PNG (sa « signature »).
# On ne fait pas confiance au type annoncé par l'envoyeur : on regarde dans le fichier.
SIGNATURES = {
    "image/jpeg": b"\xff\xd8\xff",
    "image/png": b"\x89PNG\r\n\x1a\n",
}


def verifier_url(image_url):
    """Une adresse d'image doit commencer par http:// ou https:// (pas de javascript:, data:…)."""
    image_url = texte(image_url, "image_url", 500)
    if image_url is None:
        return None
    morceaux = urlparse(image_url)
    if morceaux.scheme not in ("http", "https") or not morceaux.netloc:
        raise ValueError("'image_url' doit être une adresse qui commence par http:// ou https://")
    if any(c in image_url for c in "\"'<> "):
        raise ValueError("'image_url' contient des caractères interdits.")
    return image_url


def handle(nichoir_id=None, species=None, image_url=None, file=None, base_url=""):
    """Règles métier : on vérifie les données, puis on demande au repository d'enregistrer."""
    species = texte(species, "espèce", 80)   # champ vide -> pas d'espèce
    image_url = verifier_url(image_url)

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
        if not image_data.startswith(SIGNATURES[content_type]):
            raise ValueError("Ce fichier n'est pas une vraie image JPEG ou PNG.")

    row = repository.insert_photo(nichoir_id, species, image_url, image_data, content_type)

    return {
        "id": row["id"],
        "nichoir_id": row["nichoir_id"],
        "species": row["species"],
        # Photo envoyée en fichier -> on la sert via GET /photos/<id>/image
        "image_url": row["image_url"] or f"{base_url}photos/{row['id']}/image",
        "taken_at": row["taken_at"],
    }
