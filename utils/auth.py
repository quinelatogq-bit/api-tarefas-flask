import jwt
import datetime
from functools import wraps
from flask import request, jsonify

SECRET_KEY = "sua_chave_secreta"


def gerar_token(usuario):
    payload = {
        "usuario": usuario,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
    }
    token = jwt.encode(payload, SECRET_KEY, algorithm="HS256")
    return token


def verificar_token(token):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=["HS256"])
        return payload["usuario"]
    except:
        return None


def login_required(func):
    @wraps(func)
    def decorated(*args, **kwargs):
        token = request.headers.get("Authorization")

        if not token:
            return jsonify({"erro": "Token não fornecido"}), 401

        usuario = verificar_token(token)

        if not usuario:
            return jsonify({"erro": "Token inválido ou expirado"}), 401

        return func(*args, **kwargs)

    return decorated
