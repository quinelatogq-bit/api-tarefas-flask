from flask import Flask, jsonify, request
from routes.auth import auth_bp
from utils.auth import login_required
from services.tarefas_service import (
    listar_tarefas as listar_tarefas_service,
    criar_tarefa as criar_tarefa_service,
    editar_tarefa as editar_tarefa_service,
    excluir_tarefa as excluir_tarefa_service,
    concluir_tarefa as concluir_tarefa_service
)

app = Flask(__name__)
app.register_blueprint(auth_bp)


@app.route("/")
def inicio():
    return jsonify({"mensagem": "API de tarefas funcionando"})


@app.route("/tarefas", methods=["GET"])
@login_required
def listar_tarefas():
    return jsonify(listar_tarefas_service())


@app.route("/tarefas", methods=["POST"])
@login_required
def criar_tarefa():
    dados = request.get_json()

    if not dados or "titulo" not in dados:
        return jsonify({"erro": "O campo 'titulo' é obrigatório"}), 400

    nova_tarefa = criar_tarefa_service(dados)
    return jsonify(nova_tarefa), 201


@app.route("/tarefas/<int:id>", methods=["PUT"])
@login_required
def editar_tarefa(id):
    dados = request.get_json()
    tarefa = editar_tarefa_service(id, dados)

    if not tarefa:
        return jsonify({"erro": "Tarefa não encontrada"}), 404

    return jsonify(tarefa)


@app.route("/tarefas/<int:id>", methods=["DELETE"])
@login_required
def excluir_tarefa(id):
    sucesso = excluir_tarefa_service(id)

    if not sucesso:
        return jsonify({"erro": "Tarefa não encontrada"}), 404

    return jsonify({"mensagem": "Tarefa excluída com sucesso"})


@app.route("/tarefas/<int:id>/concluir", methods=["PATCH"])
@login_required
def concluir_tarefa(id):
    tarefa = concluir_tarefa_service(id)

    if not tarefa:
        return jsonify({"erro": "Tarefa não encontrada"}), 404

    return jsonify(tarefa)


if __name__ == "__main__":
    app.run(debug=True)
