from datetime import datetime

import psycopg
from dataclasses import dataclass

from config import DB_HOST, DB_NAME, DB_PASSWORD, DB_PORT, DB_USER

def get_db_connection():
    return psycopg.connect(
        f"host={DB_HOST} port={DB_PORT} dbname={DB_NAME} user={DB_USER} password={DB_PASSWORD}"
    )

@dataclass
class Nota:
    codigo: str
    titulo: str
    texto: str
    created_at: datetime