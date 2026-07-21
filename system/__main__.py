from system.services import add_gamer, list_gamers, remove_gamer
from system.cli import ui

def main():

    while True:
        ui.main_menu()

        choice = input('\nSua escolha: ')

        match choice:
            case "1":
                add_gamer()

            case "2":
                list_gamers()

            case "3":
                remove_gamer()

            case "0":
                break

            case _:
                ui.show_error('Digite uma opção adequada!')


if __name__ == '__main__':
    main()
