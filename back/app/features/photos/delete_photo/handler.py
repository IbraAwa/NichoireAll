from . import repository


def handle(photo_id):
    return repository.delete_photo(photo_id)
