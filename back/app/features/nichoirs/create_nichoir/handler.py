from app.securite import texte

from . import repository


def handle(name=None, location=None):
    """Règles : le nom est obligatoire, le lieu est facultatif."""
    # texte() vérifie : du texte, pas vide (si obligatoire), pas trop long
    name = texte(name, "nom", 80, obligatoire=True)
    location = texte(location, "lieu", 120)

    row = repository.insert_nichoir(name, location)
    return dict(row)
