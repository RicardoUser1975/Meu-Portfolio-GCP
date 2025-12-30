# 1. Use uma imagem leve do Python
FROM python:3.9-slim

# 2. Define a pasta de trabalho dentro do servidor
WORKDIR /app

# 3. Copia os arquivos da sua maquina para o servidor
COPY . .

# 4. Instala as dependencias (Flask)
RUN pip install -r requirements.txt

# 5. Comando para iniciar a API
CMD ["python", "main.py"]
