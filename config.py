import os

class Config:
    # Chave secreta para assinar os tokens JWT
    SECRET_KEY = os.environ.get("SECRET_KEY") or "chave-secreta-dev"
    JWT_SECRET_KEY = os.environ.get("JWT_SECRET_KEY") or "jwt-chave-secreta-dev"
    
    # Banco de dados SQLite (cria um arquivo local)
    SQLALCHEMY_DATABASE_URI = "sqlite:///tasks.db"
    SQLALCHEMY_TRACK_MODIFICATIONS = False