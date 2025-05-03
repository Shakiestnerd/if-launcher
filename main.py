# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "simple-term-menu",
# ]
# ///
import os
import json
import subprocess
import string
from simple_term_menu import TerminalMenu

BASE_DIR = "/home/keith/Applications/interactive-fiction/"

GAMES = []

LETTERS = string.ascii_lowercase


def run_app(game):
    cur_dir = os.getcwd()
    game_dir = os.path.join(BASE_DIR, game["folder"])
    os.chdir(game_dir)

    # print(game["name"])
    # print(os.getcwd())

    subprocess.run([game["command"], game["application"]])

    os.chdir(cur_dir)
    return


def load_data():
    global GAMES
    f = open("games.json")
    GAMES = json.load(f)


def main():
    load_data()
    print("=" * 50)
    print("Hello from interactive-fiction!")
    print("=" * 50)
    # print("\n")
    menu()


def menu():
    launch_list = []
    exit_app = False

    for item, game in enumerate(GAMES):
        launch_list.append(f"[{LETTERS[item]}] {game['name']}")
        # print(game)

    menu = TerminalMenu(
        launch_list,
        title="Select game to run or 'q' to quit:",
    )
    while not exit_app:
        menu_entry_index = menu.show()
        if menu_entry_index == None:
            exit_app = True
        else:
            run_app(GAMES[menu_entry_index])

    print("Thank you for playing an interactive fiction game.")


if __name__ == "__main__":
    main()
