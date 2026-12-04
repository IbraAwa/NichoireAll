# =====================================================
#  Vérifier que le détecteur de mouvement (PIR) réagit  (script FOURNI)
#  Lancer : python3 2_tester_detecteur.py   —   Arrêter : Ctrl + C
# =====================================================

# time sert à lire l'heure.
# Pourquoi ? Pour afficher À QUELLE HEURE chaque mouvement a eu lieu.
import time

# MotionSensor = un détecteur de mouvement, déjà tout prêt dans la bibliothèque gpiozero.
# Pourquoi gpiozero ? Elle lit les broches GPIO pour nous : pas besoin de gérer l'électricité à la main.
from gpiozero import MotionSensor

# Le numéro de la broche où est branché le fil OUT (dans config.py).
# Pourquoi ? Si on change de broche, on ne modifie que config.py.
from config import PIR_GPIO

# On crée l'objet « detecteur », relié à la broche GPIO 17.
# À partir d'ici, Python surveille cette broche : 3,3 V = mouvement, 0 V = rien.
detecteur = MotionSensor(PIR_GPIO)

# Le PIR a besoin d'environ 1 minute pour « apprendre » la pièce au démarrage.
# Pourquoi le dire ? Sinon on croit qu'il est cassé parce qu'il réagit n'importe comment au début.
print("Le détecteur se réveille : attendez 1 minute sans bouger devant lui.")
print("Ensuite, passez la main devant. Ctrl + C pour arrêter.")

# try : on « essaie » le bloc ; si on appuie sur Ctrl + C, on saute au except en bas.
# Pourquoi ? Pour quitter proprement, avec un message, au lieu d'un long message d'erreur rouge.
try:
    # while True = une boucle sans fin. Pourquoi ? Le test doit tourner jusqu'à ce qu'on l'arrête.
    while True:
        # Le script se met en pause ICI jusqu'à ce que le détecteur voie un mouvement.
        # Pourquoi attendre plutôt que vérifier sans arrêt ? Le processeur ne travaille pas pour rien.
        detecteur.wait_for_motion()

        # Un mouvement ! On affiche l'heure (HH:MM:SS) et un message.
        print(time.strftime("%H:%M:%S"), "Mouvement détecté !")

        # On attend que le mouvement s'arrête (le fil OUT retombe à 0 V).
        # Pourquoi ? Sinon on afficherait « Mouvement détecté ! » des centaines de fois pour un seul geste.
        detecteur.wait_for_no_motion()

        # Le calme est revenu : on l'affiche aussi, puis la boucle recommence au début.
        print(time.strftime("%H:%M:%S"), "Plus rien.")

# KeyboardInterrupt = l'« erreur » que Python lance quand on appuie sur Ctrl + C.
except KeyboardInterrupt:
    # \n = un retour à la ligne, pour ne pas écrire juste derrière le ^C du terminal.
    print("\nTest du détecteur arrêté.")
