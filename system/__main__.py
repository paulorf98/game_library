from system.models.gamer import add_gamer, list_gamers, remove_gamer
from system.database.data import ensure_dependencies
import system.cli.ui as ui

def main():
    ensure_dependencies()

    while True:
        ui.main_menu()

        choice = input('\nSua escolha: ')

        if choice == '1':
            add_gamer()

        elif choice == '2':
            list_gamers()

        elif choice == '3':
            remove_gamer()

        elif choice == '4':
            break

        else:
            ui.show_error('Digite uma opção adequada!')


if __name__ == '__main__':
    main()
