# =====================================================
#  MISSION 3 : le nichoir connecté complet
#  Le détecteur voit un mouvement → la caméra prend une photo → la photo part à l'API
#  Le guide pas à pas est dans : 4_nichoir.md
#  Lancer : python3 4_nichoir.py   —   Arrêter : Ctrl + C
#
#  Suis les TODO dans l'ordre des numéros (le 4 est plus haut, dans prendre_photo). Après chaque TODO codé,
#  efface la ligne « raise NotImplementedError(...) » juste en dessous.
# =====================================================
import time
from datetime import datetime
from pathlib import Path

import requests
from gpiozero import MotionSensor
from picamera2 import Picamera2

from config import API_URL, NICHOIR_ID, PAUSE_APRES_PHOTO, PIR_GPIO, TAILLE_PHOTO

DOSSIER_PHOTOS = Path("photos")   # une copie de chaque photo reste aussi sur le Raspberry
DOSSIER_PHOTOS.mkdir(exist_ok=True)


def prendre_photo(camera):
    """Prend une photo et renvoie le chemin du fichier."""
    # TODO 4 : crée une variable nom : la date et l'heure de maintenant, puis ".jpg"
    #          Exemple attendu : "2026-12-04_14-03-12.jpg"
    #          Indice : datetime.now().strftime("%Y-%m-%d_%H-%M-%S")

    raise NotImplementedError("Mission 3, TODO 4 : le nom de la photo")   # <- efface cette ligne quand c'est codé

    chemin = DOSSIER_PHOTOS / nom        # photos/2026-12-04_14-03-12.jpg
    camera.capture_file(str(chemin))     # comme dans la mission 1
    return chemin


def envoyer_photo(chemin):
    """Envoie la photo à l'API (c'est la mission 2). Renvoie True si elle est bien arrivée."""
    try:
        with open(chemin, "rb") as fichier:
            reponse = requests.post(
                f"{API_URL}/photos",
                data={"nichoir_id": NICHOIR_ID},
                files={"photo": (chemin.name, fichier, "image/jpeg")},
                timeout=90,
            )
    except requests.RequestException as erreur:
        print("   ✗ API injoignable :", erreur)
        return False

    if reponse.status_code == 201:
        print("   ✓ Photo enregistrée, n°", reponse.json()["id"])
        return True

    print("   ✗ L'API a refusé la photo :", reponse.status_code, reponse.text)
    return False


def main():
    # La caméra : allumée une seule fois, au début (déjà fait pour toi)
    camera = Picamera2()
    camera.configure(camera.create_still_configuration(main={"size": TAILLE_PHOTO}))
    camera.start()

    # TODO 1 : crée une variable detecteur avec MotionSensor, sur la broche PIR_GPIO
    #          (regarde 2_tester_detecteur.py : c'est la même ligne)

    raise NotImplementedError("Mission 3, TODO 1 : créer le détecteur")   # <- efface cette ligne quand c'est codé

    print(f"Nichoir n°{NICHOIR_ID} prêt. Les photos partent vers {API_URL}")
    print("Le détecteur se réveille (1 minute)… puis on attend les oiseaux. Ctrl + C pour arrêter.")

    while True:   # pour toujours, jusqu'à Ctrl + C
        # TODO 2 : attends un mouvement du détecteur

        raise NotImplementedError("Mission 3, TODO 2 : attendre un mouvement")   # <- efface cette ligne quand c'est codé

        print(time.strftime("%H:%M:%S"), "Mouvement ! Photo…")

        # TODO 3 : prends la photo avec prendre_photo(camera) et range le résultat dans chemin,
        #          puis envoie-la avec envoyer_photo(chemin)

        raise NotImplementedError("Mission 3, TODO 3 : photo puis envoi")   # <- efface cette ligne quand c'est codé

        # TODO 5 : fais une pause de PAUSE_APRES_PHOTO secondes (pas 50 photos du même oiseau)

        raise NotImplementedError("Mission 3, TODO 5 : la pause")   # <- efface cette ligne quand c'est codé


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nNichoir arrêté.")
