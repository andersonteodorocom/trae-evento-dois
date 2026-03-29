# Dockerfile para Node.js (Ajuste para Next.js, Express, Vite, etc)
FROM node:20-alpine

# Define o diretorio de trabalho dentro do container
WORKDIR /app

# Copia os arquivos de dependencias (se existirem)
COPY package*.json ./

# Instala as dependencias do projeto
RUN npm install || echo "Nenhum package.json encontrado, pulando instalacao"

# Copia todo o resto do codigo fonte
COPY . .

# Expoe a porta padrao (Coolify usa isso para mapeamento)
EXPOSE 3000

# Variaveis de ambiente padrao
ENV PORT=3000
ENV NODE_ENV=production

# Comando para iniciar o servidor
CMD ["npm", "start"]
