# =====================================================
#  Étape 3 : envoyer la photo test.jpg à l'API
#  (prenez d'abord une photo avec 1_tester_camera.py)
#  Lancer : python3 3_envoyer_une_photo.py
# =====================================================
import requests

from config import API_URL, NICHOIR_ID

print(f"Envoi de test.jpg vers {API_URL}/photos …")

with open("test.jpg", "rb") as fichier:
    reponse = requests.post(
        f"{API_URL}/photos",
        data={"nichoir_id": NICHOIR_ID},                     # le numéro du nichoir
        files={"photo": ("test.jpg", fichier, "image/jpeg")},  # la photo elle-même
        timeout=90,  # Render peut mettre 1 minute à se réveiller
    )

print("Code reçu :", reponse.status_code)   # 201 = la photo est enregistrée
print("Réponse de l'API :", reponse.json())
