from dataclasses import dataclass
from datetime import datetime

import psycopg
from psycopg.rows import class_row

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

    # Inserta la nota en la base de datos
    def save(self):
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("INSERT INTO notas(codigo,titulo,texto) VALUES (%s, %s, %s)",
                            (self.codigo, self.titulo, self.texto))

    # Hace un select filtrando por codigo de nota
    @staticmethod
    def get(codigo):
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM notas WHERE codigo = %s",
                            (codigo,))
                resultado = cur.fetchone()
                if resultado:
                    return Nota(resultado[0], resultado[1], resultado[2], resultado[3])
                else:
                    return None
                

    # Borra la nota de la base de datos
    def delete(self):
        with get_db_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM notas WHERE codigo = %s",
                            (self.codigo, ))
                