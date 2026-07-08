from system.database import data
from rich.table import Table
from rich.console import Console
from rich import print
from uuid import uuid4

console = Console()


class Gamer:
    def __init__(self, name):
        self.name: str = name
        self.id = str(uuid4())
        self.favorites = []

    def add_favorite(self, game_name, nick, hours):
        self.favorites.append({
            'nome do jogo': game_name,
            'nick': nick,
            'horas': hours,
        })

    def display_profile(self):
        console.print(f'[yellow]ID:[/yellow] {self.id}')

        table = Table(
            title=f'Jogos favoritos de {self.name}',
            title_style='cyan',
        )

        table.add_column('Jogo')
        table.add_column('Nick')
        table.add_column('Horas')

        for fav in self.favorites:
            table.add_row(
                fav['nome do jogo'],
                fav['nick'],
                f'{fav["horas"]:.1f} h',
            )

        console.print(table)

    def to_dict(self):
        return {
            'id': self.id,
            'nome': self.name,
            'favoritos': self.favorites,
        }

    @classmethod
    def from_dict(cls, dados):
        gamer = cls.__new__(cls)
        gamer.name = dados['nome']
        gamer.id = dados['id']
        gamer.favorites = dados.get('favoritos', [])
        return gamer


def add_gamer():
    dados = data.load_data()

    while True:
        name = input('Digite o nome do jogador: ').strip()
        if name:
            break
        print('O [blue]nome[/] não pode estar vazio.')
    gamer = Gamer(name)

    while True:
        choice = input('Deseja adicionar um jogo? (s/n): ').lower()

        if choice == 'n':
            if not gamer.favorites:
                print('Tenha ao menos [blue]1[/] jogo no cadastro.')
                continue
            break

        if choice != 's':
            print('Digite apenas "s" ou "n".')
            continue

        game = input('Nome do jogo: ').strip()
        if not game:
            print('O [blue]nome[/] do jogo não pode estar vazio.')
            continue

        nick = input('Seu nick nesse jogo: ').strip()
        if not nick:
            print('O [blue]nick[/] não pode estar vazio.')
            continue

        while True:
            try:
                hours = float(input(f'Horas jogadas em {game}: '))
                if hours <= 0:
                    print('Horas precisam ser maiores que [blue]0[/].')
                    continue
                break
            except ValueError:
                print('Digite apenas [blue]números[/].')

        gamer.add_favorite(game, nick, hours)

    dados.append(gamer.to_dict())
    data.save_data(dados)
    print('[green]Jogador cadastrado com sucesso![/]')


def list_gamers():
    dados = data.load_data()

    if not dados:
        print('[yellow]Nenhum jogador cadastrado.[/]')
        return

    for item in dados:
        gamer = Gamer.from_dict(item)
        gamer.display_profile()


def remove_gamer():
    dados = data.load_data()

    if not dados:
        print('[yellow]Nenhum jogador cadastrado para ser removido.[/]')
        return

    choice = input('Digite o id do jogador que deseja excluir: ').strip()

    updated_data = []
    found = False

    for gamer in dados:
        if gamer['id'] == choice:
            found = True
        else:
            updated_data.append(gamer)

    if not found:
        print('[yellow]ID não encontrado![/]')
        return

    data.save_data(updated_data)
    print('[green]Jogador removido com sucesso![/]')
