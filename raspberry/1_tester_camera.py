# =====================================================
#  MISSION 1 : prendre UNE photo avec la caméra
#  Le guide pas à pas est dans : 1_tester_camera.md
#  Lancer : python3 1_tester_camera.py
#
#  Suis les TODO dans l'ordre. Après chaque TODO codé,
#  efface la ligne « raise NotImplementedError(...) » juste en dessous.
# =====================================================
import time

from picamera2 import Picamera2

from config import TAILLE_PHOTO

# ÉTAPE 1 — « Attraper » la caméra branchée sur la nappe
# TODO 1 : crée une variable camera qui contient Picamera2()

raise NotImplementedError("Mission 1, TODO 1 : créer la variable camera")   # <- efface cette ligne quand c'est codé

# ÉTAPE 2 — Choisir le mode « photo » et sa taille (déjà fait pour toi)
camera.configure(camera.create_still_configuration(main={"size": TAILLE_PHOTO}))

# ÉTAPE 3 — Allumer la caméra
# TODO 2 : allume la caméra (une méthode de camera qui veut dire « démarrer »)

raise NotImplementedError("Mission 1, TODO 2 : allumer la caméra")   # <- efface cette ligne quand c'est codé

print("La caméra s'allume…")
time.sleep(2)  # on laisse 2 secondes à la caméra pour régler la lumière (déjà fait)

# ÉTAPE 4 — Prendre la photo et l'enregistrer dans le fichier test.jpg
# TODO 3 : prends la photo avec la méthode capture_file, et le nom "test.jpg"

raise NotImplementedError("Mission 1, TODO 3 : prendre la photo")   # <- efface cette ligne quand c'est codé

# ÉTAPE 5 — Éteindre la caméra (sinon les autres scripts ne peuvent plus l'utiliser)
# TODO 4 : éteins la caméra

raise NotImplementedError("Mission 1, TODO 4 : éteindre la caméra")   # <- efface cette ligne quand c'est codé

print("Photo enregistrée : test.jpg")
print("Ouvrez-la dans le gestionnaire de fichiers pour la voir.")
