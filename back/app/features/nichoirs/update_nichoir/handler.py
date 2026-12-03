from . import repository


def handle(nichoir_id, name=None, location=None):
    """
    MISSION 3 · ÉTAPE 2 — Les règles
    Mêmes règles que pour créer un nichoir : le nom est obligatoire, le lieu est facultatif.

    Modèle à regarder : app/features/nichoirs/create_nichoir/handler.py
    """
    # TODO 1 : nettoyer les données (enlever les espaces autour) :
    #          name = (name or "").strip()
    #          location = (location or "").strip() or None

    # TODO 2 : si name est vide -> raise ValueError("Le nom du nichoir est obligatoire.")

    # TODO 3 : appeler repository.update_nichoir(nichoir_id, name, location)
    #          et garder le résultat dans une variable row

    # TODO 4 : si row vaut None -> return None      (le nichoir n'existe pas)
    #          sinon            -> return dict(row)  (on transforme la ligne en dictionnaire)

    raise NotImplementedError("update_nichoir/handler.py")   # <- efface cette ligne quand c'est codé
