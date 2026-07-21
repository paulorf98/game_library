from typing import TypedDict

class FavoriteGame(TypedDict):
    nome_do_jogo: str
    nick: str
    horas: float

class GamerDict(TypedDict):
    id: str
    nome: str
    favoritos: list[FavoriteGame]