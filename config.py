
# Configurações de conexão com o MySQL.

import os
from dotenv import load_dotenv

load_dotenv()

BANCO = {
    "host": os.getenv("DB_HOST", "localhost"),
    "user": os.getenv("DB_USER"),
    "port": int(os.getenv("DB_PORT", "3306")),
    "password": os.getenv("DB_PASSWORD"),
    "database": os.getenv("DB_NAME", "agro_conecta_sistema"),
}
