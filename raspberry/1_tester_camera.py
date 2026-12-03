# =====================================================
#  MISSION 1 : prendre UNE photo avec la caméra  (CORRIGÉ)
#  Le guide pas à pas est dans : 1_tester_camera.md
#  Lancer : python3 1_tester_camera.py
# =====================================================
import time

from picamera2 import Picamera2

from config import TAILLE_PHOTO

# ÉTAPE 1 — « Attraper » la caméra branchée sur la nappe
camera = Picamera2()

# ÉTAPE 2 — Choisir le mode « photo » et sa taille
camera.configure(camera.create_still_configuration(main={"size": TAILLE_PHOTO}))

# ÉTAPE 3 — Allumer la caméra
camera.start()

print("La caméra s'allume…")
time.sleep(2)  # on laisse 2 secondes à la caméra pour régler la lumière

# ÉTAPE 4 — Prendre la photo et l'enregistrer dans le fichier test.jpg
camera.capture_file("test.jpg")

# ÉTAPE 5 — Éteindre la caméra (sinon les autres scripts ne peuvent plus l'utiliser)
camera.stop()

print("Photo enregistrée : test.jpg")
print("Ouvrez-la dans le gestionnaire de fichiers pour la voir.")
