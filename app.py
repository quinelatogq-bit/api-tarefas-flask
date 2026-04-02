from flask import Flask, jsonify, request
import json
import os

app = Flask(__name__)

ARQUIVO = "tarefas.json"


def carregar_tarefas():
    if not os.path.exists(ARQUIVO):
        return []

    with open(ARQUIVO, "r", encoding="utf-8") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def salvar_tarefas(tarefas):
    with open(ARQUIVO, "w", encoding="utf-8") as f:
        json.dump(tarefas, f, indent=4, ensure_ascii=False)


@app.route("/")
def inicio():
    return jsonify({"mensagem": "API de tarefas funcionando"})


@app.route("/tarefas", methods=["GET"])
def listar_tarefas():
    tarefas = carregar_tarefas()
    return jsonify(tarefas)


@app.route("/tarefas", methods=["POST"])
def criar_tarefa():
    tarefas = carregar_tarefas()
    dados = request.get_json()

    if not dados or "titulo" not in dados:
        return jsonify({"erro": "O campo 'titulo' é obrigatório"}), 400

    nova_tarefa = {
        "id": len(tarefas) + 1,
        "titulo": dados["titulo"],
        "descricao": dados.get("descricao", ""),
        "prioridade": dados.get("prioridade", "baixa"),
        "status": "pendente"
    }

    tarefas.append(nova_tarefa)
    salvar_tarefas(tarefas)

    return jsonify(nova_tarefa), 201


@app.route("/tarefas/<int:id>", methods=["PUT"])
def editar_tarefa(id):
    tarefas = carregar_tarefas()
    dados = request.get_json()

    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefa["titulo"] = dados.get("titulo", tarefa["titulo"])
            tarefa["descricao"] = dados.get("descricao", tarefa["descricao"])
            tarefa["prioridade"] = dados.get("prioridade", tarefa["prioridade"])

            salvar_tarefas(tarefas)
            return jsonify(tarefa)

    return jsonify({"erro": "Tarefa não encontrada"}), 404


@app.route("/tarefas/<int:id>", methods=["DELETE"])
def excluir_tarefa(id):
    tarefas = carregar_tarefas()

    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefas.remove(tarefa)
            salvar_tarefas(tarefas)
            return jsonify({"mensagem": "Tarefa excluída com sucesso"})

    return jsonify({"erro": "Tarefa não encontrada"}), 404


@app.route("/tarefas/<int:id>/concluir", methods=["PATCH"])
def concluir_tarefa(id):
    tarefas = carregar_tarefas()

    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefa["status"] = "concluída"
            salvar_tarefas(tarefas)
            return jsonify(tarefa)

    return jsonify({"erro": "Tarefa não encontrada"}), 404


if __name__ == "__main__":
    app.run(debug=True)
