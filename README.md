# 🚀 API de Tarefas com Autenticação JWT

API REST desenvolvida em Python utilizando Flask, com autenticação via JWT, organização em camadas (routes, services, utils) e persistência em JSON.

---

## 📌 Funcionalidades

- Cadastro de tarefas
- Listagem de tarefas
- Edição de tarefas
- Exclusão de tarefas
- Marcar tarefa como concluída
- Sistema de autenticação com JWT
- Proteção de rotas

---

## 🔐 Autenticação

A API utiliza JSON Web Token (JWT) para proteger rotas.

Fluxo:
1. Login com usuário e senha
2. Recebe token
3. Usa token no header para acessar rotas protegidas

---

## 🛠️ Tecnologias utilizadas

- Python 3
- Flask
- PyJWT
- JSON (armazenamento de dados)

---

## 📁 Estrutura do Projeto

projeto-api-tarefas/
│
├── app.py
├── routes/
│   ├── auth.py
│   └── tarefas.py
├── services/
│   ├── auth_service.py
│   └── tarefas_service.py
├── utils/
│   └── auth.py
├── data/
│   ├── users.json
│   └── tarefas.json
└── README.md

---

## ▶️ Como executar o projeto

```bash
# clonar repositório
git clone https://github.com/seu-usuario/api-tarefas.git

# entrar na pasta
cd projeto-api-tarefas

# criar ambiente virtual
python3 -m venv venv

# ativar ambiente
source venv/bin/activate

# instalar dependências
pip install flask pyjwt

# rodar aplicação
python3 app.py
