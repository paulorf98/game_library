from rich.table import Table
from rich import print
from uuid import uuid4
from system import FavoriteGame, GamerDict


class Gamer:
    def __init__(self, name: str):
        self.name: str = name
        self.id = str(uuid4())
        self.favorites: list[FavoriteGame] = []

    def add_favorite(self, game_name: str, nick: str, hours: float) -> None:
        self.favorites.append({
            'nome_do_jogo': game_name,
            'nick': nick,
            'horas': hours,
        })

    def display_profile(self) -> None:
        print(f'[yellow]ID:[/yellow] {self.id}')

        table = Table(
            title=f'Jogos favoritos de {self.name}',
            title_style='cyan',
        )

        table.add_column('Jogo')
        table.add_column('Nick')
        table.add_column('Horas')

        for fav in self.favorites:
            table.add_row(
                fav['nome_do_jogo'],
                fav['nick'],
                f'{fav["horas"]:.1f} h',
            )

        print(table)

    def to_dict(self) -> GamerDict:
        return {
            'id': self.id,
            'nome': self.name,
            'favoritos': self.favorites,
        }

    @classmethod
    def from_dict(cls, dados: GamerDict) -> "Gamer":
        gamer = cls.__new__(cls)
        gamer.name = dados['nome']
        gamer.id = dados['id']
        gamer.favorites = dados.get('favoritos', [])
        return gamer