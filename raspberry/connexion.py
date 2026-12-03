# =====================================================
#  Se connecter à l'API avant d'envoyer des photos
#  Utilisé par 3_envoyer_une_photo.py et 4_nichoir.py
#
#  On se connecte UNE fois et on garde le jeton. Quand la session expire,
#  l'API répond 401 : on se reconnecte (se_connecter(nouvelle=True)) et on réessaie.
# =====================================================
import requests

from config import API_URL, MOT_DE_PASSE, UTILISATEUR

_entete = None   # l'en-tête « Authorization: Bearer … » de la session en cours


def se_connecter(nouvelle=False):
    """Renvoie l'en-tête de connexion. Demande une nouvelle session si besoin (POST /auth/login)."""
    global _entete
    if _entete is not None and not nouvelle:
        return _entete

    reponse = requests.post(
        f"{API_URL}/auth/login",
        json={"username": UTILISATEUR, "password": MOT_DE_PASSE},
        timeout=90,   # Render peut mettre 1 minute à se réveiller
    )
    if reponse.status_code != 200:
        raise RuntimeError(
            f"Connexion refusée ({reponse.status_code}) : vérifiez UTILISATEUR et MOT_DE_PASSE dans config.py"
        )
    _entete = {"Authorization": f"Bearer {reponse.json()['token']}"}
    return _entete
