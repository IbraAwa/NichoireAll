from . import repository


def handle(nichoir_id, name=None, location=None):
    name = (name or "").strip()
    location = (location or "").strip() or None

    if not name:
        raise ValueError("Le nom du nichoir est obligatoire.")

    row = repository.update_nichoir(nichoir_id, name, location)
    if row is None:
        return None
    return dict(row)
