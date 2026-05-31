# Base image leve, segura e otimizada para produção
FROM python:3.11-slim

# Variáveis de ambiente para otimização do Python no Docker
# Não grava arquivos .pyc e força o log direto no console (unbuffered)
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Define o diretório de trabalho dentro do container
WORKDIR /app

# Instalação de dependências do sistema (necessárias para o SQLite e compilações)
RUN apt-get update && apt-get install -y --no-install-recommends gcc \
    && rm -rf /var/lib/apt/lists/*

# Copia os requisitos PRIMEIRO para aproveitar o cache de camadas (Layer Caching) do Docker
COPY requirements.txt .

# Instala as dependências do Python
RUN pip install --no-cache-dir -r requirements.txt

# Copia o restante do código-fonte para o container
COPY . .

# Cria um diretório específico para o banco de dados SQLite persistir
RUN mkdir -p /app/data

# Expõe a porta que o FastAPI utilizará internamente
EXPOSE 8000

# Comando para iniciar a aplicação (Presumindo que o main.py esteja em app/main.py)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]