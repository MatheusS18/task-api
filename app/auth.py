from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from app import db
from app.models import User
import hashlib

# Blueprint é um agrupador de rotas — todas as rotas daqui ficam sob /auth
auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json()  # Pega o JSON que veio na requisição
    username = data.get("username")
    password = data.get("password")

    # Verifica se o usuário já existe
    if User.query.filter_by(username=username).first():
        return jsonify({"erro": "Usuário já existe"}), 400

    # Nunca salva senha pura — gera um hash
    hashed = hashlib.sha256(password.encode()).hexdigest()

    user = User(username=username, password=hashed)
    db.session.add(user)
    db.session.commit()

    return jsonify({"mensagem": "Usuário criado com sucesso!"}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    # Busca o usuário no banco
    user = User.query.filter_by(username=username).first()

    # Verifica senha com hash
    hashed = hashlib.sha256(password.encode()).hexdigest()

    if not user or user.password != hashed:
        return jsonify({"erro": "Usuário ou senha inválidos"}), 401

    # Gera o token JWT com o ID do usuário dentro
    token = create_access_token(identity=str(user.id))
    return jsonify({"token": token}), 200


@auth_bp.route("/auth", methods=["PUT"])
@jwt_required()
def new_password():
    data = request.get_json()
    user_id = get_jwt_identity()
    user = User.query.filter_by(id=user_id).first()


    current_password = data.get("current_password")
    hashed = hashlib.sha256(current_password.encode()).hexdigest()

    if not user or user.password != hashed:
        return jsonify({"erro": "Senha atual incorreta"}), 401
    
    new_password = data.get("new_password")
    user.password = hashlib.sha256(new_password.encode()).hexdigest()
    db.session.commit()

    return jsonify({"mensagem": "Senha atualizada"}), 200