from app.securite import texte

from . import repository


def handle(nichoir_id, flux_url):
    # Vide ou null : on efface l'adresse (le direct est arrêté)
    flux_url = texte(flux_url, "flux_url", 300)

    # Seulement une adresse web : le site la met dans une balise <img>
    if flux_url is not None and not flux_url.startswith(("http://", "https://")):
        raise ValueError("Le champ « flux_url » doit commencer par http:// ou https://.")

    row = repository.set_flux(nichoir_id, flux_url)
    if row is None:
        return None
    return dict(row)
