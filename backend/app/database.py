import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# Lê a URL do banco do ambiente Docker (para persistência de dados no Volume).
# Caso rode fora do Docker (ambiente de desenvolvimento local), cria o arquivo fesf_estoque.db
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./fesf_estoque.db")

# connect_args={"check_same_thread": False} é necessário apenas para o SQLite no FastAPI
engine = create_engine(
    SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False}
)

# SessionLocal será a fábrica de sessões reais do banco de dados
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base é a classe para criar os modelos ORM
Base = declarative_base()

def get_db():
    """
    Função geradora para prover a sessão do banco de dados nas rotas do FastAPI.
    Garante que a sessão seja fechada automaticamente após o fim da requisição.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()