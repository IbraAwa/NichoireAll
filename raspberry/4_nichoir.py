# =====================================================
#  Le nichoir connecté complet  (script FOURNI : rien à compléter)
#  Le détecteur voit un mouvement → la caméra prend une photo → la photo part à l'API
#  Il réunit vos missions 1 et 2 et le test du détecteur.
#  L'explication ligne par ligne est dans : 4_nichoir.md
#  Lancer : python3 4_nichoir.py   —   Arrêter : Ctrl + C
# =====================================================
import time
from datetime import datetime
from pathlib import Path

import requests
from gpiozero import MotionSensor
from picamera2 import Picamera2

from config import API_URL, NICHOIR_ID, PAUSE_APRES_PHOTO, PIR_GPIO, TAILLE_PHOTO
from connexion import se_connecter

DOSSIER_PHOTOS = Path("photos")   # une copie de chaque photo reste aussi sur le Raspberry
DOSSIER_PHOTOS.mkdir(exist_ok=True)


def prendre_photo(camera):
    """Prend une photo et renvoie le chemin du fichier."""
    nom = datetime.now().strftime("%Y-%m-%d_%H-%M-%S") + ".jpg"
    chemin = DOSSIER_PHOTOS / nom
    camera.capture_file(str(chemin))
    return chemin


def envoyer_photo(chemin):
    """Envoie la photo à l'API (c'est la mission 2). Renvoie True si elle est bien arrivée."""
    try:
        reponse = envoyer(chemin, se_connecter())
        if reponse.status_code == 401:   # session expirée : on se reconnecte et on réessaie une fois
            reponse = envoyer(chemin, se_connecter(nouvelle=True))
    except RuntimeError as erreur:
        print("   ✗", erreur)
        return False
    except requests.RequestException as erreur:
        print("   ✗ API injoignable :", erreur)
        return False

    if reponse.status_code == 201:
        print("   ✓ Photo enregistrée, n°", reponse.json()["id"])
        return True

    print("   ✗ L'API a refusé la photo :", reponse.status_code, reponse.text)
    return False


def envoyer(chemin, entete):
    """Le POST /photos lui-même, avec l'en-tête de connexion."""
    with open(chemin, "rb") as fichier:
        return requests.post(
            f"{API_URL}/photos",
            data={"nichoir_id": NICHOIR_ID},
            files={"photo": (chemin.name, fichier, "image/jpeg")},
            headers=entete,
            timeout=90,
        )


def main():
    camera = Picamera2()
    camera.configure(camera.create_still_configuration(main={"size": TAILLE_PHOTO}))
    camera.start()

    detecteur = MotionSensor(PIR_GPIO)

    print(f"Nichoir n°{NICHOIR_ID} prêt. Les photos partent vers {API_URL}")
    print("Le détecteur se réveille (1 minute)… puis on attend les oiseaux. Ctrl + C pour arrêter.")

    while True:
        detecteur.wait_for_motion()
        print(time.strftime("%H:%M:%S"), "Mouvement ! Photo…")

        chemin = prendre_photo(camera)
        envoyer_photo(chemin)

        time.sleep(PAUSE_APRES_PHOTO)   # pas 50 photos du même oiseau


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nNichoir arrêté.")
