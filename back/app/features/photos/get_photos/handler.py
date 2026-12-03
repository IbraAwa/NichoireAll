from . import repository


def handle(nichoir_id=None, base_url=""):
    rows = repository.find_all(nichoir_id)
    return [
        {
            "id": row["id"],
            "nichoir_id": row["nichoir_id"],
            "nichoir_name": row["nichoir_name"],
            "species": row["species"],
            "image_url": row["image_url"] or f"{base_url}photos/{row['id']}/image",
            "taken_at": row["taken_at"],
        }
        for row in rows
    ]
