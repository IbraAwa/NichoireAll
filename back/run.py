from app import create_app

app = create_app()

if __name__ == "__main__":
    # host 0.0.0.0 : le Raspberry peut joindre l'API depuis le réseau
    app.run(host="0.0.0.0", port=8000, debug=True)
