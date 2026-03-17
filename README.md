# Task API

API RESTful para gerenciamento de tarefas com autenticação JWT.

## Tecnologias
- Python + Flask
- SQLAlchemy + SQLite
- JWT (Flask-JWT-Extended)
- Docker

## Como rodar localmente

### Pré-requisitos
- Python 3.12+
- pip

### Instalação
```bash
# Clone o repositório
git clone https://github.com/seu-usuario/task-api.git
cd task-api

# Crie e ative o ambiente virtual
python -m venv venv
venv\Scripts\activate  # Windows

# Instale as dependências
pip install -r requirements.txt

# Rode a aplicação
python run.py
```

A API estará disponível em `http://127.0.0.1:5000`

## Endpoints

### Autenticação
| Método | Rota | Descrição |
|--------|------|-----------|
| POST | /auth/register | Cadastrar usuário |
| POST | /auth/login | Login e geração do token JWT |
| PUT | /auth/auth | Atualizar senha |

### Tarefas (requer token JWT)
| Método | Rota | Descrição |
|--------|------|-----------|
| GET | /tasks/ | Listar tarefas |
| POST | /tasks/ | Criar tarefa |
| PUT | /tasks/:id | Atualizar tarefa |
| DELETE | /tasks/:id | Deletar tarefa |