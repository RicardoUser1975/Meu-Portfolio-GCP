import os
from flask import Flask, jsonify, request
import firebase_admin
from firebase_admin import credentials, firestore

# --- MUDANCA AQUI: Forcamos o ID do projeto ---
project_id = "aprendizagem-gcp-01-481204"

if not firebase_admin._apps:
    # Usamos a credencial padrao, mas avisamos QUAL e o projeto
    cred = credentials.ApplicationDefault()
    firebase_admin.initialize_app(cred, {
        'projectId': project_id,
    })

db = firestore.client()
app = Flask(__name__)

@app.route("/")
def home():
    return "<h1>API Conectada e Autorizada! 🛡️</h1>"

@app.route("/api/livros", methods=["GET"])
def get_livros():
    try:
        livros_ref = db.collection("livros")
        docs = livros_ref.stream()
        
        lista_livros = []
        for doc in docs:
            dado = doc.to_dict()
            dado["id"] = doc.id
            lista_livros.append(dado)
            
        return jsonify(lista_livros)
    except Exception as e:
        # Se der erro, mostra na tela para facilitar
        return jsonify({"erro": str(e)}), 500

@app.route("/api/livros", methods=["POST"])
def add_livro():
    dados = request.get_json()
    db.collection("livros").add(dados)
    return jsonify({"status": "Sucesso"}), 201

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    app.run(host="0.0.0.0", port=port)
