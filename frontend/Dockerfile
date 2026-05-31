# ==========================================
# ESTÁGIO 1: Build (Compilação do React/Vite)
# ==========================================
FROM node:20-alpine AS builder

WORKDIR /app

# Copia os arquivos de lock e dependências primeiro (Layer Caching)
COPY package.json package-lock.json ./

# Instala as dependências usando 'ci' para maior precisão e velocidade em esteiras de build
RUN npm ci

# Copia o código-fonte do Frontend
COPY . .

# Executa o build de produção (gera a pasta /dist com HTML/CSS/JS minificados)
RUN npm run build

# ==========================================
# ESTÁGIO 2: Produção (Servidor Web Nginx)
# ==========================================
FROM nginx:alpine

# Remove a página estática padrão do Nginx
RUN rm -rf /usr/share/nginx/html/*

# Copia os artefatos gerados no Estágio 1 para o servidor Nginx
COPY --from=builder /app/dist /usr/share/nginx/html

# Injeta configuração otimizada do Nginx para suportar React Router (SPA)
# Se uma rota não for arquivo ou diretório, redireciona para o index.html
RUN echo "server { \
    listen 80; \
    location / { \
        root /usr/share/nginx/html; \
        index index.html index.htm; \
        try_files \$uri \$uri/ /index.html; \
    } \
}" > /etc/nginx/conf.d/default.conf

# Expõe a porta interna do container (O Nginx roda na 80 por padrão)
EXPOSE 80

# Inicia o servidor Nginx no modo Foreground
CMD ["nginx", "-g", "daemon off;"]