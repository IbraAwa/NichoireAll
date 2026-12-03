from app.securite import texte

from . import repository


def handle(nichoir_id, name=None, location=None):
    # texte() vérifie : du texte, pas vide (si obligatoire), pas trop long
    name = texte(name, "nom", 80, obligatoire=True)
    location = texte(location, "lieu", 120)

    row = repository.update_nichoir(nichoir_id, name, location)
    if row is None:
        return None
    return dict(row)
