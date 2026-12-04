# =====================================================
#  Les réglages du nichoir  (branche nichoir-termine : déjà rempli, rien à modifier)
#  Les autres scripts lisent ces valeurs avec : from config import ...
#  Pourquoi un fichier à part ? Pour changer un réglage à UN seul endroit,
#  sans toucher au code des autres scripts.
# =====================================================

# L'adresse de l'API qui reçoit les photos : le PC du prof, sur le Wi-Fi EDU.
#  - API sur le PC du prof, dans la classe : "http://IP-DU-PC:8000"  (ipconfig sur le PC du prof)
#  - API en ligne sur Render             : "https://nichoir-api.onrender.com"
# Pourquoi entre guillemets ? C'est du texte (une chaîne de caractères), pas un nombre.
# Pourquoi pas de / à la fin ? Les scripts ajoutent eux-mêmes "/photos" ou "/auth/login" derrière.
API_URL = "http://IP-DU-PC-DU-PROF:8000"

# Le compte du SITE utilisé par le Raspberry pour envoyer les photos.
# Pourquoi ? L'API refuse les photos des visiteurs : il faut être connecté.
# Le mot de passe n'est PAS ici : il est dans le fichier secret raspberry/.env.
# Pourquoi ? Ce fichier-ci est sur GitHub, que tout le monde peut lire ; .env, lui, n'y va jamais.
UTILISATEUR = "eleve"

# Le numéro de VOTRE nichoir, trouvé TOUT SEUL grâce au compte du Raspberry.
# Pourquoi ? Sur cette branche, tout le monde clone le même code : rien à modifier.
# Le compte nichoire-3 (ou nichoir-3) donne le nichoir 3, le compte nichoire-5 le nichoir 5…

# getpass sait quel compte est connecté ; re cherche un « motif » dans un texte.
import getpass
import re

# Le nom du compte connecté, par ex. "nichoire-3".
_COMPTE = getpass.getuser()

# On cherche le motif « nichoir, un e (facultatif), un tiret (facultatif), puis des chiffres ».
# e? = « un e ou pas », -? = « un tiret ou pas », (\d+) = « un ou plusieurs chiffres », qu'on garde.
# re.IGNORECASE : Nichoire-3 marche aussi. Pourquoi tant de souplesse ? Les comptes n'ont pas tous été écrits pareil.
_MOTIF = re.fullmatch(r"nichoire?-?(\d+)", _COMPTE, re.IGNORECASE)

# Si le motif est trouvé, on prend le nombre ; sinon (un autre compte), on prend le nichoir 1.
# Pourquoi int(...) ? Les chiffres trouvés sont du texte : "3" devient le nombre 3.
NICHOIR_ID = int(_MOTIF.group(1)) if _MOTIF else 1

# La broche GPIO où est branché le fil OUT (jaune) du détecteur de mouvement.
# GPIO 17 = la broche physique n° 11.
# Pourquoi deux numéros ? gpiozero compte en numéros « GPIO » (la puce),
# pas en numéros de position sur le connecteur (1 à 40).
PIR_GPIO = 17

# Combien de secondes attendre après une photo avant d'en reprendre une.
# Pourquoi ? Un oiseau qui bouge déclencherait sinon des dizaines de photos d'affilée.
PAUSE_APRES_PHOTO = 10

# Taille des photos en pixels (largeur, hauteur).
# Pourquoi 1296 x 972 ? Assez net pour reconnaître l'oiseau, assez léger pour l'envoi
# (l'API refuse les photos de plus de 5 Mo).
# Les parenthèses forment un « tuple » : deux valeurs rangées ensemble.
TAILLE_PHOTO = (1296, 972)
