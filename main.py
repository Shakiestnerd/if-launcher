# /// script
# requires-python = ">=3.13"
# dependencies = [
#     "simple-term-menu",
# ]
# ///
import json
import os
import string
import subprocess
from pathlib import Path

from simple_term_menu import TerminalMenu

BASE_DIR = "/home/keith/Applications/interactive-fiction/"

# We remove the letter 'q' just in case the list of games grows to be that large.
LETTERS = string.ascii_lowercase.replace("q", "")


def run_app(game: list) -> None:
    cur_dir = Path.cwd()
    # game_dir = os.path.join(BASE_DIR, game["folder"])
    game_dir = Path(BASE_DIR, game["folder"])
    os.chdir(game_dir)

    try:
        subprocess.run([game["command"], game["application"]], shell=False, check=True)
    except subprocess.CalledProcessError as e:
        print(f"Command failed with return code {e.returncode}")
        print(f"Error output: {e.stderr}")

    os.chdir(cur_dir)


def load_data() -> list:
    # global GAMES
    f = Path.open("games.json")
    games = json.load(f)
    return games


def main() -> None:
    games = load_data()
    print("=" * 50)
    print("Hello from interactive-fiction!")
    print("=" * 50)
    # print("\n")
    menu(games)


def menu(games: list) -> None:
    launch_list = []
    exit_app = False

    for item, game in enumerate(games):
        launch_list.append(f"[{LETTERS[item]}] {game['name']}")

    menu = TerminalMenu(
        launch_list, title="Select game to run or 'q' to quit:\n", clear_screen=True
    )
    while not exit_app:
        menu_entry_index = menu.show()
        if menu_entry_index is None:
            exit_app = True
        else:
            run_app(games[menu_entry_index])

    print("Thank you for playing an interactive fiction game.")


if __name__ == "__main__":
    main()
