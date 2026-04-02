import json

ARQUIVO = "data/users.json"

def carregar_usuarios():
    with open(ARQUIVO, "r", encoding="utf-8") as f:
        return json.load(f)

def autenticar(username, password):
    usuarios = carregar_usuarios()

    for user in usuarios:
        if user["username"] == username and user["password"] == password:
            return user

    return None
