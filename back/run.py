from app import create_app

app = create_app()

if __name__ == "__main__":
    # host 0.0.0.0 : le Raspberry peut joindre l'API depuis le réseau.
    # debug=False : le « débogueur » de Flask permet d'exécuter du code Python depuis le navigateur.
    # Ouvert sur le réseau de la classe, ce serait une porte d'entrée. use_reloader garde le
    # redémarrage automatique quand on modifie un fichier.
    app.run(host="0.0.0.0", port=8000, debug=False, use_reloader=True)
