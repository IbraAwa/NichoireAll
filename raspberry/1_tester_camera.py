# =====================================================
#  Étape 1 : prendre UNE photo pour vérifier que la caméra marche
#  Lancer : python3 1_tester_camera.py
# =====================================================
import time

from picamera2 import Picamera2

from config import TAILLE_PHOTO

camera = Picamera2()
camera.configure(camera.create_still_configuration(main={"size": TAILLE_PHOTO}))
camera.start()

print("La caméra s'allume…")
time.sleep(2)  # on laisse 2 secondes à la caméra pour régler la lumière

camera.capture_file("test.jpg")
camera.stop()

print("Photo enregistrée : test.jpg")
print("Ouvrez-la dans le gestionnaire de fichiers pour la voir.")
