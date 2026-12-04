# =====================================================
#  MISSION 2 : envoyer la photo test.jpg au site (l'API)  (CORRIGÉ, branche nichoir-termine)
#  Le guide de A à Z est dans : 3_envoyer_une_photo.md
#  Lancer : python3 3_envoyer_une_photo.py
# =====================================================

# ---------- ÉTAPE 1 — Les outils (imports) ----------

# Path sert à manipuler un fichier. Pourquoi ? Pour savoir si test.jpg existe.
from pathlib import Path

# requests envoie des demandes à un site web. Pourquoi ? Pour faire le POST /photos vers l'API.
import requests

# L'adresse de l'API et le numéro du nichoir viennent de config.py.
# Pourquoi ? Pour ne les écrire qu'à un seul endroit, pour tous les scripts.
from config import API_URL, NICHOIR_ID

# La fonction qui se connecte au site et renvoie la « carte d'accès » (voir connexion.py).
from connexion import se_connecter


# ---------- ÉTAPE 2 — Vérifier que la photo existe ----------

# Le fichier à envoyer. En MAJUSCULES : c'est une constante, elle ne change pas.
PHOTO = Path("test.jpg")

# Si la photo n'existe pas…
if not PHOTO.exists():
    # … on explique quoi faire…
    print("Pas de photo test.jpg : lancez d'abord la mission 1.")
    # … et on arrête le script. Pourquoi ? Sans photo, il n'y a rien à envoyer.
    raise SystemExit(1)


# ---------- ÉTAPE 3 — L'adresse où envoyer la photo ----------

# Une f-string : {API_URL} est remplacé par sa valeur, par ex. "http://10.12.3.45:8000" + "/photos".
adresse = f"{API_URL}/photos"

# On affiche l'adresse. Pourquoi ? Pour voir tout de suite si elle est fausse.
print(f"Envoi de test.jpg vers {adresse} …")


# try : on essaie la connexion et l'envoi. Si le réseau ou le mot de passe pose problème,
# on saute dans un except plus bas. Pourquoi ? Pour afficher un message clair au lieu d'un long message rouge.
try:
    # ---------- ÉTAPE 4 — Se connecter au site ----------

    # On se connecte avec le compte de config.py et le mot de passe de .env.
    # Pourquoi ? L'API refuse les photos des visiteurs : sans cette carte d'accès, elle répond 401.
    entete = se_connecter()
    print("Connecté au site !")

    # ---------- ÉTAPE 5 — Ouvrir la photo et préparer l'envoi ----------

    # On ouvre la photo en mode "rb" (lire des octets : une image n'est pas du texte).
    # Pourquoi with ? Le fichier se referme tout seul à la fin du bloc.
    with open(PHOTO, "rb") as fichier:
        # Les infos en texte. La clé "nichoir_id" est le nom exact qu'attend l'API.
        donnees = {"nichoir_id": NICHOIR_ID}
        # Le fichier : (nom du fichier, fichier ouvert, type d'image). "photo" = le nom qu'attend l'API.
        fichiers = {"photo": ("test.jpg", fichier, "image/jpeg")}

        # ---------- ÉTAPE 6 — Envoyer ! ----------

        # Le POST vers l'API, avec les données, le fichier et la carte d'accès.
        # Pourquoi DANS le with ? Le fichier doit être encore ouvert pendant l'envoi.
        # Pourquoi timeout=90 ? Render peut mettre une minute à se réveiller.
        reponse = requests.post(adresse, data=donnees, files=fichiers, headers=entete, timeout=90)

# RuntimeError : les messages de connexion.py (fichier .env absent, mot de passe refusé…).
except RuntimeError as erreur:
    print(erreur)
    raise SystemExit(1)

# RequestException : les soucis réseau (API éteinte, mauvais Wi-Fi, mauvaise adresse…).
except requests.RequestException as erreur:
    print("API injoignable : vérifiez API_URL dans config.py, et que le PC du prof est allumé.")
    print("Détail :", erreur)
    raise SystemExit(1)


# ---------- ÉTAPE 7 — Afficher la réponse de l'API ----------

# Le code de la réponse : 201 = « créé », la photo est dans la base.
print("Code reçu :", reponse.status_code)

# Le texte JSON de la réponse (le numéro de la photo, son nichoir…), ou l'explication du refus.
print("Réponse de l'API :", reponse.json())
