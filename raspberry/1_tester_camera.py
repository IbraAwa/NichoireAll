# =====================================================
#  MISSION 1 : prendre UNE photo avec la caméra  (CORRIGÉ, branche nichoir-termine)
#  La mission est expliquée dans : 1_tester_camera.md
#  Lancer : python3 1_tester_camera.py
# =====================================================

# time sert à faire des pauses.
# Pourquoi ? La caméra a besoin de 2 secondes pour régler la lumière avant la photo.
import time

# Picamera2 : la bibliothèque officielle pour piloter la caméra du Raspberry en Python.
# Pourquoi elle ? Elle est déjà installée dans Raspberry Pi OS : rien à installer.
from picamera2 import Picamera2

# La taille des photos est réglée dans config.py.
# Pourquoi ? Les autres scripts (4_nichoir.py) prennent les photos à la même taille.
from config import TAILLE_PHOTO

# On « attrape » la caméra branchée sur la nappe et on la range dans la variable camera.
# Pourquoi une variable ? Toutes les lignes suivantes vont s'en servir.
camera = Picamera2()

# On choisit le mode « photo » (still) et sa taille.
# Pourquoi « still » ? Ce mode donne des photos plus nettes que le mode vidéo.
camera.configure(camera.create_still_configuration(main={"size": TAILLE_PHOTO}))

# On allume la caméra.
camera.start()

# On prévient l'utilisateur. Pourquoi ? Sinon il croit que le script est bloqué pendant la pause.
print("La caméra s'allume…")

# On attend 2 secondes.
# Pourquoi ? Juste après l'allumage, la photo serait trop sombre ou mal réglée.
time.sleep(2)

# On prend la photo et on l'enregistre dans le fichier test.jpg (dans le dossier où on est).
# Pourquoi test.jpg ? La mission 2 envoie justement ce fichier au site.
camera.capture_file("test.jpg")

# On éteint la caméra.
# Pourquoi ? Une caméra allumée est « occupée » : les autres scripts ne pourraient plus l'utiliser.
camera.stop()

# On dit que c'est fini, et où trouver la photo.
print("Photo enregistrée : test.jpg")
print("Ouvrez-la dans le gestionnaire de fichiers pour la voir.")
