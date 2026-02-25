import mysql.connector
import os
from dotenv import load_dotenv

# Carrega as variáveis do .env
load_dotenv()

def create_connect():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        port=int(os.getenv("DB_PORT")),
        database=os.getenv("DB_NAME")
    )