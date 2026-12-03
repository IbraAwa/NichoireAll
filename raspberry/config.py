# =====================================================
#  Les réglages de VOTRE nichoir : c'est le seul fichier à modifier
# =====================================================

# L'adresse de l'API qui reçoit les photos.
#  - API sur le PC du prof, dans la classe : "http://192.168.1.50:8000"  (remplacez par l'IP du PC)
#  - API en ligne sur Render             : "https://nichoir-api.onrender.com"
API_URL = "http://192.168.1.50:8000"

# Le compte du SITE utilisé par le Raspberry pour envoyer les photos
# (l'API refuse les photos des visiteurs : il faut être connecté).
# Le mot de passe n'est PAS ici : il est dans le fichier secret raspberry/.env (jamais sur GitHub).
UTILISATEUR = "eleve"

# Le numéro de VOTRE nichoir (regardez la liste sur le site, ou GET /nichoirs)
NICHOIR_ID = 1

# La broche GPIO où est branché le fil OUT du détecteur de mouvement.
# GPIO 17 = la broche physique n° 11.
PIR_GPIO = 17

# Combien de secondes attendre après une photo avant d'en reprendre une
PAUSE_APRES_PHOTO = 10

# Taille des photos (1296 x 972 : nette et assez légère pour l'envoi)
TAILLE_PHOTO = (1296, 972)
