from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required, get_jwt_identity
from app import db
from app.models import Task

tasks_bp = Blueprint("tasks", __name__)


# Listar todas as tarefas do usuário logado
@tasks_bp.route("/", methods=["GET"])
@jwt_required()  # Bloqueia a rota se não tiver token válido
def get_tasks():
    user_id = get_jwt_identity()  # Pega o ID do usuário que está no token
    tasks = Task.query.filter_by(user_id=user_id).all()

    result = []
    for task in tasks:
        result.append({
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "done": task.done,
            "created_at": task.created_at.isoformat()
        })

    return jsonify(result), 200


# Criar nova tarefa
@tasks_bp.route("/", methods=["POST"])
@jwt_required()
def create_task():
    user_id = get_jwt_identity()
    data = request.get_json()

    task = Task(
        title=data.get("title"),
        description=data.get("description", ""),
        user_id=user_id
    )
    db.session.add(task)
    db.session.commit()

    return jsonify({"mensagem": "Tarefa criada!", "id": task.id}), 201


# Atualizar tarefa
@tasks_bp.route("/<int:task_id>", methods=["PUT"])
@jwt_required()
def update_task(task_id):
    user_id = get_jwt_identity()

    # Busca a tarefa e garante que pertence ao usuário logado
    task = Task.query.filter_by(id=task_id, user_id=user_id).first()

    if not task:
        return jsonify({"erro": "Tarefa não encontrada"}), 404

    data = request.get_json()
    task.title = data.get("title", task.title)
    task.description = data.get("description", task.description)
    task.done = data.get("done", task.done)
    db.session.commit()

    return jsonify({"mensagem": "Tarefa atualizada!"}), 200


# Deletar tarefa
@tasks_bp.route("/<int:task_id>", methods=["DELETE"])
@jwt_required()
def delete_task(task_id):
    user_id = get_jwt_identity()

    task = Task.query.filter_by(id=task_id, user_id=user_id).first()

    if not task:
        return jsonify({"erro": "Tarefa não encontrada"}), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({"mensagem": "Tarefa deletada!"}), 200