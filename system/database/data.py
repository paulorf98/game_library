import json
import os
from system import GamerDict

CAMINHO = 'storage/database.json'


def load_data() -> list[GamerDict]:
    if not os.path.exists(CAMINHO):
        save_data([])

    try:
        with open(CAMINHO, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
    except json.JSONDecodeError:
        dados = []

    return dados if isinstance(dados, list) else []


def save_data(dados) -> None:
    os.makedirs('storage', exist_ok=True)
    with open(CAMINHO, 'w', encoding='utf-8') as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)
