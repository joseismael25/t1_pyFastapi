"""Configuración de MongoDB mediante variables de entorno."""
import os
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient

# Cargar el .env ubicado en la raíz del proyecto.
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env")

# Se acepta MONGO_URL para mantener compatibilidad con la configuración anterior.
MONGO_URI = os.getenv("MONGO_URI") or os.getenv("MONGO_URL")

# Si no hay URI configurada, se intenta la conexión local de MongoDB.
# La API puede iniciar; las operaciones fallarán si MongoDB no está disponible.
client = MongoClient(
    MONGO_URI or "mongodb://localhost:27017",
    serverSelectionTimeoutMS=3000,
)
db = client.dataapren
collection = db.trainee
