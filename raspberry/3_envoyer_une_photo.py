# =====================================================
#  MISSION 2 : envoyer la photo test.jpg à l'API  (CORRIGÉ)
#  Le guide pas à pas est dans : 3_envoyer_une_photo.md
#  (prenez d'abord une photo avec 1_tester_camera.py)
#  Lancer : python3 3_envoyer_une_photo.py
# =====================================================
from pathlib import Path

import requests

from config import API_URL, NICHOIR_ID
from connexion import se_connecter

PHOTO = Path("test.jpg")

# On vérifie que la photo existe
if not PHOTO.exists():
    print("Pas de photo test.jpg dans ce dossier : lancez d'abord python3 1_tester_camera.py")
    raise SystemExit(1)

# ÉTAPE 1 — L'adresse complète : l'adresse de l'API, suivie de /photos
adresse = f"{API_URL}/photos"

print(f"Envoi de test.jpg vers {adresse} …")

try:
    entete = se_connecter()              # ÉTAPE 0 — se connecter : l'API refuse les visiteurs
    with open(PHOTO, "rb") as fichier:   # "rb" = lire les octets de l'image (read binary)

        # ÉTAPE 2 — Le numéro du nichoir, dans un dictionnaire
        donnees = {"nichoir_id": NICHOIR_ID}

        # ÉTAPE 3 — La photo, dans un dictionnaire : (nom du fichier, le fichier ouvert, son type)
        fichiers = {"photo": ("test.jpg", fichier, "image/jpeg")}

        # ÉTAPE 4 — L'envoi : un POST, comme le formulaire du site jeudi
        reponse = requests.post(adresse, data=donnees, files=fichiers, headers=entete, timeout=90)

except RuntimeError as erreur:
    print(erreur)
    raise SystemExit(1)
except requests.RequestException as erreur:
    print("API injoignable : vérifiez API_URL dans config.py et que l'API tourne.")
    print("Détail :", erreur)
    raise SystemExit(1)

# ÉTAPE 5 — Afficher la réponse de l'API
print("Code reçu :", reponse.status_code)   # 201 = la photo est enregistrée
print("Réponse de l'API :", reponse.json())
