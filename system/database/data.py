import json
import os

CAMINHO = 'storage/database.json'


def ensure_dependencies():
    os.makedirs('storage', exist_ok=True)
    if not os.path.exists(CAMINHO):
        save_data([])


def load_data():
    ensure_dependencies()
    try:
        with open(CAMINHO, 'r', encoding='utf-8') as arquivo:
            dados = json.load(arquivo)
    except (FileNotFoundError, json.JSONDecodeError):
        dados = []

    if not isinstance(dados, list):
        dados = []

    return dados


def save_data(dados):
    os.makedirs('storage', exist_ok=True)
    with open(CAMINHO, 'w', encoding='utf-8') as arquivo:
        json.dump(dados, arquivo, ensure_ascii=False, indent=4)
