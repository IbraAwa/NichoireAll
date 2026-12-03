from . import repository


def handle(nichoir_id):
    return repository.delete_nichoir(nichoir_id)
