from system.database import load_data, save_data
from rich import print
from system.models import Gamer

def add_gamer() -> None:
    dados = load_data()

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
    save_data(dados)
    print('[green]Jogador cadastrado com sucesso![/]')


def list_gamers() -> None:
    dados = load_data()

    if not dados:
        print('[yellow]Nenhum jogador cadastrado.[/]')
        return

    for item in dados:
        gamer = Gamer.from_dict(item)
        gamer.display_profile()


def remove_gamer() -> None:
    dados = load_data()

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

    save_data(updated_data)
    print('[green]Jogador removido com sucesso![/]')
