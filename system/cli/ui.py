from rich.panel import Panel
from rich import print

def main_menu(msg_title: str = '---MENU PRINCIPAL---') -> None:
    print(f'\n---{msg_title}')
    print(Panel('''
1. Cadastrar jogador
2. Listar jogadores
3. Remover jogador
0. Sair'''))

def show_error(text: str) -> None:
    print(Panel(f'\n[red]ERRO![/] {text}'))