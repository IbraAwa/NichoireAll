from . import repository


def handle():
    return [dict(row) for row in repository.find_all()]
