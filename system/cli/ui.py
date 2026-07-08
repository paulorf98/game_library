from rich.panel import Panel
from rich import print

def main_menu(msg_title: str = '---MENU PRINCIPAL---'):
    print(f'\n---{msg_title}')
    print(Panel('''
1. Cadastrar jogador
2. Listar jogadores
3. Remover jogador
4. Sair'''))

def show_error(text):
    print(Panel(f'\n[red]ERRO![/] {text}'))