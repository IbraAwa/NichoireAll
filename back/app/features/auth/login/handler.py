from werkzeug.security import check_password_hash, generate_password_hash

from app.securite import DUREE_SESSION, date_texte, empreinte, maintenant, nouveau_jeton

from . import repository

# Une empreinte « bidon » : si le compte n'existe pas, on vérifie quand même un mot de passe.
# Ainsi la réponse prend le même temps, et on ne peut pas deviner quels comptes existent.
_EMPREINTE_BIDON = generate_password_hash("mot-de-passe-qui-n-existe-pas")


class ConnexionRefusee(Exception):
    """Mauvais nom ou mauvais mot de passe."""


def handle(username=None, password=None):
    """Règles : le compte doit exister ET le mot de passe doit correspondre."""
    if not isinstance(username, str) or not isinstance(password, str) or len(password) > 200:
        raise ConnexionRefusee("Nom d'utilisateur ou mot de passe incorrect.")

    username = username.strip().lower()[:50]
    utilisateur = repository.find_utilisateur(username)

    empreinte_a_verifier = utilisateur["password_hash"] if utilisateur else _EMPREINTE_BIDON
    mot_de_passe_ok = check_password_hash(empreinte_a_verifier, password)

    # Même message dans les deux cas : on ne dit pas si c'est le nom ou le mot de passe qui est faux.
    if utilisateur is None or not mot_de_passe_ok:
        raise ConnexionRefusee("Nom d'utilisateur ou mot de passe incorrect.")

    # La session : un jeton tiré au hasard, valable DUREE_SESSION
    jeton = nouveau_jeton()
    expire = maintenant() + DUREE_SESSION
    repository.create_session(empreinte(jeton), utilisateur["id"], date_texte(expire), date_texte(maintenant()))

    return {
        "token": jeton,                  # le seul moment où le jeton sort de l'API
        "username": utilisateur["username"],
        "role": utilisateur["role"],
        "expires_at": date_texte(expire),
    }
