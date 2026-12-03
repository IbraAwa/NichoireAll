from . import repository


def handle(photo_id):
    row = repository.find_image(photo_id)
    if row is None:
        return None

    # Photo stockée en base (envoyée par le nichoir)
    if row["image_data"] is not None:
        return {"kind": "file", "data": bytes(row["image_data"]), "content_type": row["content_type"]}

    # Photo de démo hébergée ailleurs -> on redirige vers son URL
    return {"kind": "url", "url": row["image_url"]}
