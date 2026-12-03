# =====================================================
#  Se connecter à l'API avant d'envoyer des photos
#  Utilisé par 3_envoyer_une_photo.py et 4_nichoir.py
# =====================================================
import requests

from config import API_URL, MOT_DE_PASSE, UTILISATEUR


def se_connecter():
    """Demande un jeton à l'API (POST /auth/login) et renvoie l'en-tête à joindre aux envois."""
    reponse = requests.post(
        f"{API_URL}/auth/login",
        json={"username": UTILISATEUR, "password": MOT_DE_PASSE},
        timeout=90,   # Render peut mettre 1 minute à se réveiller
    )
    if reponse.status_code != 200:
        raise RuntimeError(f"Connexion refusée : vérifiez UTILISATEUR et MOT_DE_PASSE dans config.py ({reponse.status_code})")
    jeton = reponse.json()["token"]
    return {"Authorization": f"Bearer {jeton}"}
