# =====================================================
#  Se connecter à l'API avant d'envoyer des photos
#  Utilisé par 3_envoyer_une_photo.py et 4_nichoir.py
#
#  On se connecte UNE fois et on garde le jeton. Quand la session expire,
#  l'API répond 401 : on se reconnecte (se_connecter(nouvelle=True)) et on réessaie.
# =====================================================
from pathlib import Path

import requests

from config import API_URL, UTILISATEUR

FICHIER_SECRET = Path(__file__).resolve().parent / ".env"
_entete = None   # l'en-tête « Authorization: Bearer … » de la session en cours


def lire_mot_de_passe():
    """Lit MOT_DE_PASSE=… dans raspberry/.env (le fichier secret, jamais sur GitHub)."""
    if not FICHIER_SECRET.exists():
        raise RuntimeError("Fichier secret absent : faites  cp .env.example .env  puis mettez le mot de passe dedans")
    for ligne in FICHIER_SECRET.read_text(encoding="utf-8").splitlines():
        cle, egal, valeur = ligne.partition("=")
        if cle.strip() == "MOT_DE_PASSE" and egal:
            valeur = valeur.strip().strip('"').strip("'")
            if valeur and valeur != "remplacez-moi":
                return valeur
    raise RuntimeError("Mettez le vrai mot de passe dans raspberry/.env (ligne MOT_DE_PASSE=…)")


def se_connecter(nouvelle=False):
    """Renvoie l'en-tête de connexion. Demande une nouvelle session si besoin (POST /auth/login)."""
    global _entete
    if _entete is not None and not nouvelle:
        return _entete

    reponse = requests.post(
        f"{API_URL}/auth/login",
        json={"username": UTILISATEUR, "password": lire_mot_de_passe()},
        timeout=90,   # Render peut mettre 1 minute à se réveiller
    )
    if reponse.status_code != 200:
        raise RuntimeError(
            f"Connexion refusée ({reponse.status_code}) : vérifiez UTILISATEUR dans config.py et MOT_DE_PASSE dans .env"
        )
    _entete = {"Authorization": f"Bearer {reponse.json()['token']}"}
    return _entete
