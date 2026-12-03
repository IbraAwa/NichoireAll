# =====================================================
#  BONUS : le direct vidéo  (script FOURNI : rien à compléter)
#  Le Raspberry devient un petit serveur web qui envoie la vidéo de la caméra.
#  L'explication de A à Z est dans : 5_flux_video.md
#
#  Lancer : python3 5_flux_video.py   —   Arrêter : Ctrl + C
#  Puis, depuis un PC du même Wi-Fi : http://IP-DU-RASPBERRY:8080
#
#  ⚠️ La caméra ne sert qu'à un script à la fois :
#     arrêtez 4_nichoir.py avant (Ctrl + C, ou : pkill -f 4_nichoir.py).
# =====================================================
import io
import socket
from http import server
from socketserver import ThreadingMixIn
from threading import Condition

from picamera2 import Picamera2
from picamera2.encoders import MJPEGEncoder
from picamera2.outputs import FileOutput

PORT = 8080                  # le « numéro de porte » du direct (l'API, elle, est sur 8000)
TAILLE_VIDEO = (640, 480)    # petite taille : fluide sur un Raspberry Pi 3

# La page d'accueil du Raspberry : http://IP-DU-RASPBERRY:8080
PAGE = """<!DOCTYPE html>
<html lang="fr"><head><meta charset="UTF-8"><title>Nichoir en direct</title></head>
<body style="background:#F4EEDF;font-family:sans-serif;text-align:center">
<h1>Nichoir en direct</h1>
<img src="/stream.mjpg" width="640" height="480" alt="Le direct du nichoir">
</body></html>
""".encode("utf-8")


class DerniereImage(io.BufferedIOBase):
    """Garde la dernière image JPEG donnée par la caméra, et prévient quand une nouvelle arrive."""

    def __init__(self):
        self.image = None
        self.nouvelle = Condition()

    def write(self, image):
        with self.nouvelle:
            self.image = image
            self.nouvelle.notify_all()   # « nouvelle image ! » à tous les navigateurs qui regardent


class Guichet(server.BaseHTTPRequestHandler):
    """Répond aux navigateurs : la page d'accueil, ou le flux vidéo."""

    def do_GET(self):
        if self.path == "/":
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(PAGE)))
            self.end_headers()
            self.wfile.write(PAGE)

        elif self.path == "/stream.mjpg":
            # MJPEG = une suite d'images JPEG envoyées les unes après les autres, sans fin
            self.send_response(200)
            self.send_header("Cache-Control", "no-cache, private")
            self.send_header("Content-Type", "multipart/x-mixed-replace; boundary=IMAGE")
            self.end_headers()
            try:
                while True:
                    with sortie.nouvelle:
                        sortie.nouvelle.wait()        # on attend la prochaine image
                        image = sortie.image
                    self.wfile.write(b"--IMAGE\r\n")
                    self.send_header("Content-Type", "image/jpeg")
                    self.send_header("Content-Length", str(len(image)))
                    self.end_headers()
                    self.wfile.write(image)
                    self.wfile.write(b"\r\n")
            except (BrokenPipeError, ConnectionResetError):
                pass   # le navigateur a fermé la page : normal

        else:
            self.send_error(404)

    def log_message(self, *args):
        pass   # pas de ligne dans le terminal à chaque image


class Serveur(ThreadingMixIn, server.HTTPServer):
    allow_reuse_address = True   # on peut relancer tout de suite après Ctrl + C
    daemon_threads = True        # un « fil » par navigateur qui regarde


def mon_adresse_ip():
    """L'adresse du Raspberry sur le Wi-Fi (la même que « hostname -I »)."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))   # rien n'est envoyé : ça sert juste à trouver la bonne carte réseau
        return s.getsockname()[0]
    except OSError:
        return "IP-DU-RASPBERRY"
    finally:
        s.close()


camera = Picamera2()
camera.configure(camera.create_video_configuration(main={"size": TAILLE_VIDEO}))
sortie = DerniereImage()
camera.start_recording(MJPEGEncoder(), FileOutput(sortie))   # la caméra filme et remplit « sortie »

ip = mon_adresse_ip()
print("Direct lancé !")
print(f"  Page de test     : http://{ip}:{PORT}")
print(f"  Adresse du flux  : http://{ip}:{PORT}/stream.mjpg   <- à mettre dans front/commun.js")
print("Ctrl + C pour arrêter.")

try:
    Serveur(("", PORT), Guichet).serve_forever()
except KeyboardInterrupt:
    print("\nDirect arrêté.")
finally:
    camera.stop_recording()
