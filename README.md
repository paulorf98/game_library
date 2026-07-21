# Game Library

CLI em Python para cadastrar jogadores e gerenciar uma biblioteca pessoal
de jogos favoritos com nick e horas jogadas por título.

Projeto de aprendizado: terminal interativo, persistência em JSON, 
classes, type hints e organização básica de pastas.

## Funcionalidades

- Cadastrar jogadores com um ou mais jogos favoritos
- Listar perfis formatados no terminal (via [Rich](https://github.com/Textualize/rich))
- Remover jogadores pelo ID
- Salvar e carregar dados automaticamente em `storage/database.json`

## Requisitos

- Python 3.10+
- [Rich](https://pypi.org/project/rich/)

## Instalação

```bash
git clone https://github.com/paulorf98/game_library.git
cd game_library

python -m venv .venv
source .venv/bin/activate        # Linux/macOS
# .venv\Scripts\activate         # Windows

pip install -r requirements.txt
```

## Como executar

Na raiz do projeto:

```bash
python -m system
```

### Menu

```
1. Cadastrar jogador
2. Listar jogadores
3. Remover jogador
4. Sair
```

Ao listar, copie o **ID completo** do jogador para usar na opção de remoção.

## Estrutura do projeto

```
game_library/
├── system/
|   ├── __init__.py
│   ├── __main__.py  # Loop do menu principal
|   ├── type_aliases  # TypedDicts e aliases de tipos
|   |
│   ├── cli/
|   |   ├── __init__.py
│   │   └── ui.py    # Componentes visuais do terminal (menu, erros)
|   |
│   ├── database/
|   |   ├── __init__.py
│   │   └── data.py  # Leitura, gravação e validação do JSON
|   |
│   ├── models/
|   |    ├── __init__.py
│   |    └── gamer.py # Classe Gamer e funções de cadastro/listagem/remoção
|   |
|   └── services/
|        ├── __init__.py
|        └── game_services.py # Funções de cadastro/listagem/remoção
|   
├── storage/
│   └── database.json          # Banco local (criado em runtime; não versionado)
├── requirements.txt
├── .gitignore
├── LICENSE
└── README.md
```

## Fluxo de dados

```
Cadastrar / Remover  →  load_data()  →  altera a lista  →  save_data()
Listar               →  load_data()  →  exibe no terminal
```

Objetos `Gamer` vivem na memória durante a execução. Para persistir, são convertidos em dict (`to_dict`) antes de ir pro JSON, e reconstruídos (`from_dict`) na listagem.

## Exemplo de registro no JSON

```json
[
    {
        "id": "a9c08897-5185-475b-bb5f-39175760fdbd",
        "nome": "paulo",
        "favoritos": [
            {
                "nome_do_jogo": "Elden Ring",
                "nick": "paulor",
                "horas": 45.5
            }
        ]
    }
]
```

## Licença

Este projeto está licenciado sob a licença MIT. Consulte o arquivo `LICENSE` para mais informações.
