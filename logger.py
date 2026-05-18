# logger.py

import os
from datetime import datetime

LOG_PATH = os.path.join("logs", "historico.txt")

def registrar(mensagem: str):
    os.makedirs("logs", exist_ok=True)
    agora = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    linha = f"[{agora}] {mensagem}\n"

    with open(LOG_PATH, "a", encoding="utf-8") as f:
        f.write(linha)

    print(linha.strip())
