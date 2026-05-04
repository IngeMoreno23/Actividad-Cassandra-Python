import os
from flask import Flask, request, jsonify
from flask_cors import CORS
from astrapy import DataAPIClient
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TOKEN")
API_ENDPOINT = os.getenv("API_ENDPOINT")

if not TOKEN or not API_ENDPOINT:
    raise ValueError("Faltan TOKEN o API_ENDPOINT en el .env")

client = DataAPIClient(TOKEN)
db = client.get_database_by_api_endpoint(API_ENDPOINT)
collection = db.get_collection("users")

app = Flask(__name__)
CORS(app)

@app.route("/")
def home():
    return jsonify({"status": "ok", "mensaje": "Servidor activo"})

@app.route("/users", methods=["GET"])
def get_users():
    usuarios = list(collection.find({}))
    for u in usuarios:
        u["_id"] = str(u["_id"])
    return jsonify(usuarios)

@app.route("/users/<user_id>", methods=["GET"])
def get_user(user_id):
    usuario = collection.find_one({"_id": user_id})
    if not usuario:
        return jsonify({"error": "Usuario no encontrado"}), 404
    usuario["_id"] = str(usuario["_id"])
    return jsonify(usuario)

@app.route("/users", methods=["POST"])
def create_user():
    data = request.json or {}
    nombre = data.get("name")
    email = data.get("email")

    if not nombre or not email:
        return jsonify({"error": "name y email son requeridos"}), 400

    doc = {"name": nombre, "email": email, "role": data.get("role", "user")}
    resultado = collection.insert_one(doc)
    return jsonify({"mensaje": "Usuario creado", "id": str(resultado.inserted_id)}), 201

@app.route("/users/<user_id>", methods=["PUT"])
def update_user(user_id):
    data = request.json or {}
    campos = {k: v for k, v in data.items() if k in ("name", "email", "role")}

    if not campos:
        return jsonify({"error": "Envía al menos un campo: name, email o role"}), 400

    resultado = collection.update_one({"_id": user_id}, {"$set": campos})
    if resultado.update_info.get("n", 0) == 0:
        return jsonify({"error": "Usuario no encontrado"}), 404
    return jsonify({"mensaje": "Usuario actualizado"})

@app.route("/users/<user_id>", methods=["DELETE"])
def delete_user(user_id):
    resultado = collection.delete_one({"_id": user_id})
    if resultado.deleted_count == 0:
        return jsonify({"error": "Usuario no encontrado"}), 404
    return jsonify({"mensaje": "Usuario eliminado"})

if __name__ == "__main__":
    app.run(debug=True)
