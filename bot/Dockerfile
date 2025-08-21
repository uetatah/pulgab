# Usa imagem oficial do Python
FROM python:3.10-slim

# Define diretório de trabalho
WORKDIR /app

# Copia arquivos
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Variável de ambiente do bot
ENV BOT_TOKEN=

# Comando para rodar o bot
CMD ["python", "teste_bot.py"]
