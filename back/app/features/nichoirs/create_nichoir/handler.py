from . import repository


def handle(name=None, location=None):
    """Règles : le nom est obligatoire, le lieu est facultatif."""
    name = (name or "").strip()
    location = (location or "").strip() or None

    if not name:
        raise ValueError("Le nom du nichoir est obligatoire.")

    row = repository.insert_nichoir(name, location)
    return dict(row)
