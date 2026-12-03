from app.securite import utilisateur_connecte


def handle():
    """Qui fait la demande ? Un visiteur, ou un utilisateur connecté (et jusqu'à quand)."""
    utilisateur = utilisateur_connecte()
    if utilisateur is None:
        return {"role": "visiteur"}
    return {
        "username": utilisateur["username"],
        "role": utilisateur["role"],
        "expires_at": utilisateur["expires_at"],
    }
