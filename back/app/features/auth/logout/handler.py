from app.securite import empreinte

from . import repository


def handle(jeton):
    """Règle : on supprime la session du jeton. Pas de jeton = rien à faire."""
    if jeton is None:
        return False
    return repository.delete_session(empreinte(jeton))
