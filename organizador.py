# organizador.py

import os
import shutil
from config import CATEGORIAS
from logger import registrar

def classificar_arquivo(extensao: str) -> str:
    """Retorna a categoria de um arquivo pela extensão."""
    for categoria, extensoes in CATEGORIAS.items():
        if extensao.lower() in extensoes:
            return categoria
    return "Outros"

def organizar(pasta_alvo: str):
    """Organiza todos os arquivos da pasta informada."""

    if not os.path.exists(pasta_alvo):
        print(f"❌ Pasta não encontrada: {pasta_alvo}")
        return

    arquivos = [
        f for f in os.listdir(pasta_alvo)
        if os.path.isfile(os.path.join(pasta_alvo, f))
    ]

    if not arquivos:
        print("📂 Nenhum arquivo encontrado para organizar.")
        return

    movidos = 0

    for arquivo in arquivos:
        _, extensao = os.path.splitext(arquivo)
        categoria = classificar_arquivo(extensao)

        pasta_destino = os.path.join(pasta_alvo, categoria)
        os.makedirs(pasta_destino, exist_ok=True)

        origem = os.path.join(pasta_alvo, arquivo)
        destino = os.path.join(pasta_destino, arquivo)

        # Evita sobrescrever arquivos com o mesmo nome
        if os.path.exists(destino):
            nome, ext = os.path.splitext(arquivo)
            destino = os.path.join(pasta_destino, f"{nome}_duplicado{ext}")

        shutil.move(origem, destino)
        registrar(f"{arquivo} → {categoria}/")
        movidos += 1

    registrar(f"✅ Organização concluída. {movidos} arquivo(s) movido(s).\n")

if __name__ == "__main__":
    pasta = input("Digite o caminho da pasta a organizar: ").strip()
    organizar(pasta)
