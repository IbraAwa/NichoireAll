# =====================================================
#  Étape 2 : vérifier que le détecteur de mouvement (PIR) réagit
#  Lancer : python3 2_tester_detecteur.py   —   Arrêter : Ctrl + C
# =====================================================
import time

from gpiozero import MotionSensor

from config import PIR_GPIO

detecteur = MotionSensor(PIR_GPIO)

print("Le détecteur se réveille : attendez 1 minute sans bouger devant lui.")
print("Ensuite, passez la main devant. Ctrl + C pour arrêter.")

try:
    while True:
        detecteur.wait_for_motion()
        print(time.strftime("%H:%M:%S"), "Mouvement détecté !")

        detecteur.wait_for_no_motion()
        print(time.strftime("%H:%M:%S"), "Plus rien.")
except KeyboardInterrupt:
    print("\nTest du détecteur arrêté.")
