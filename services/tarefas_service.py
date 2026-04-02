import json
import os

ARQUIVO = "data/tarefas.json"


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


def listar_tarefas():
    return carregar_tarefas()


def criar_tarefa(dados):
    tarefas = carregar_tarefas()

    nova_tarefa = {
        "id": len(tarefas) + 1,
        "titulo": dados["titulo"],
        "descricao": dados.get("descricao", ""),
        "prioridade": dados.get("prioridade", "baixa"),
        "status": "pendente"
    }

    tarefas.append(nova_tarefa)
    salvar_tarefas(tarefas)
    return nova_tarefa


def editar_tarefa(id, dados):
    tarefas = carregar_tarefas()

    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefa["titulo"] = dados.get("titulo", tarefa["titulo"])
            tarefa["descricao"] = dados.get("descricao", tarefa["descricao"])
            tarefa["prioridade"] = dados.get("prioridade", tarefa["prioridade"])

            salvar_tarefas(tarefas)
            return tarefa

    return None


def excluir_tarefa(id):
    tarefas = carregar_tarefas()

    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefas.remove(tarefa)
            salvar_tarefas(tarefas)
            return True

    return False


def concluir_tarefa(id):
    tarefas = carregar_tarefas()

    for tarefa in tarefas:
        if tarefa["id"] == id:
            tarefa["status"] = "concluída"
            salvar_tarefas(tarefas)
            return tarefa

    return None
