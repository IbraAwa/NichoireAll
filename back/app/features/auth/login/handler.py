from werkzeug.security import check_password_hash

from app.securite import creer_jeton

from . import repository


class ConnexionRefusee(Exception):
    """Mauvais nom ou mauvais mot de passe."""


def handle(username=None, password=None):
    """Règles : le compte doit exister ET le mot de passe doit correspondre."""
    username = (username or "").strip().lower()
    utilisateur = repository.find_utilisateur(username)

    # Même message dans les deux cas : on ne dit pas si c'est le nom ou le mot de passe qui est faux.
    if utilisateur is None or not check_password_hash(utilisateur["password_hash"], password or ""):
        raise ConnexionRefusee("Nom d'utilisateur ou mot de passe incorrect.")

    return {
        "token": creer_jeton(utilisateur),
        "username": utilisateur["username"],
        "role": utilisateur["role"],
    }
