import os
from dotenv import load_dotenv
from astrapy import DataAPIClient

load_dotenv()

TOKEN = os.getenv("TOKEN")
API_ENDPOINT = os.getenv("API_ENDPOINT")

if not TOKEN or not API_ENDPOINT:
    raise ValueError("Faltan TOKEN o API_ENDPOINT en el .env")

client = DataAPIClient(TOKEN)
db = client.get_database_by_api_endpoint(API_ENDPOINT)

print(f"Conectado a: {API_ENDPOINT}")

collection = db.create_collection("users")
print("Colección 'users' creada")

users = [
    {"name": "Carlos", "email": "carlos@example.com", "role": "admin"},
    {"name": "Ana", "email": "ana@example.com", "role": "user"},
    {"name": "Luis", "email": "luis@example.com", "role": "user"},
]
collection.insert_many(users)
print(f"{len(users)} usuarios insertados")

resultado = collection.find_one({"name": "Carlos"})
print("Verificación:", resultado)
