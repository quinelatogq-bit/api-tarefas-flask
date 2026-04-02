from flask import Blueprint, request, jsonify
from services.auth_service import autenticar
from utils.auth import gerar_token

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data:
        return jsonify({"erro": "Dados não enviados"}), 400

    username = data.get("username")
    password = data.get("password")

    if not username or not password:
        return jsonify({"erro": "Username e password são obrigatórios"}), 400

    user = autenticar(username, password)

    if not user:
        return jsonify({"erro": "Credenciais inválidas"}), 401

    token = gerar_token(user["id"])

    return jsonify({"token": token})
