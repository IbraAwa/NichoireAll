# =====================================================
#  MISSION 2 : envoyer la photo test.jpg à l'API
#  Le guide pas à pas est dans : 3_envoyer_une_photo.md
#  (prenez d'abord une photo avec 1_tester_camera.py)
#  Lancer : python3 3_envoyer_une_photo.py
#
#  Suis les TODO dans l'ordre. Après chaque TODO codé,
#  efface la ligne « raise NotImplementedError(...) » juste en dessous.
# =====================================================
from pathlib import Path

import requests

from config import API_URL, NICHOIR_ID

PHOTO = Path("test.jpg")

# Déjà fait pour toi : on vérifie que la photo existe
if not PHOTO.exists():
    print("Pas de photo test.jpg dans ce dossier : lancez d'abord python3 1_tester_camera.py")
    raise SystemExit(1)

# ÉTAPE 1 — L'adresse complète : l'adresse de l'API, suivie de /photos
# TODO 1 : crée une variable adresse. Exemple attendu : "http://192.168.1.50:8000/photos"
#          Indice : une f-string, avec API_URL entre accolades.

raise NotImplementedError("Mission 2, TODO 1 : construire l'adresse")   # <- efface cette ligne quand c'est codé

print(f"Envoi de test.jpg vers {adresse} …")

try:
    with open(PHOTO, "rb") as fichier:   # "rb" = lire les octets de l'image (read binary)

        # ÉTAPE 2 — Le numéro du nichoir, dans un dictionnaire
        # TODO 2 : crée une variable donnees : un dictionnaire avec la clé "nichoir_id" et la valeur NICHOIR_ID

        raise NotImplementedError("Mission 2, TODO 2 : le dictionnaire donnees")   # <- efface cette ligne quand c'est codé

        # ÉTAPE 3 — La photo, dans un dictionnaire (déjà fait pour toi)
        #           clé "photo" : (nom du fichier, le fichier ouvert, son type)
        fichiers = {"photo": ("test.jpg", fichier, "image/jpeg")}

        # ÉTAPE 4 — L'envoi : un POST, comme le formulaire du site jeudi
        # TODO 3 : crée une variable reponse avec requests.post(...)
        #          en lui donnant : adresse, data=donnees, files=fichiers, timeout=90

        raise NotImplementedError("Mission 2, TODO 3 : envoyer avec requests.post")   # <- efface cette ligne quand c'est codé

except requests.RequestException as erreur:
    print("API injoignable : vérifiez API_URL dans config.py et que l'API tourne.")
    print("Détail :", erreur)
    raise SystemExit(1)

# ÉTAPE 5 — Afficher la réponse de l'API (déjà fait pour toi)
print("Code reçu :", reponse.status_code)   # 201 = la photo est enregistrée
print("Réponse de l'API :", reponse.json())
