# Read Me

This little tool helps run my interactive fiction games.

This is an application launcher that runs my interactive fiction games. I started out by creating tiny bash scripts to run them. But after I got up to 5 or 6 games, I realized that was a pain. So, why not launch the games from a single python tool.

![Interactive Fiction Launcher](./if-launcher.png)

The best information source about `if` games is the [IFDB](https://ifdb.org) interactive fiction database.

The classic Zork games have been released as open source recently. Compiled versions can be downloaded here:

- [Zork1](https://github.com/historicalsource/zork1/tree/master/COMPILED)
- [Zork2](https://github.com/historicalsource/zork2/tree/master/COMPILED)
- [Zork3](https://github.com/historicalsource/zork3/tree/master/COMPILED)

## Project Details

To launch the application.

```bash
uv run main.py
```

## Dependencies

Uses `simple-term-menu` which creates an easily navigable menu on the command line.

## Folder Structure

The launcher will change directory to a base directory **(BASE_DIR)** plus a game folder. In my case the BASE_DIR is `/home/keith/Applications/interactive-fiction` and each game is stored in a sub-folder inside of the interactive-fiction folder.

For example, here is my `if` game collection.

```text
  interactive-fiction
├──  anchor
├──  blue-lacuna
├──  counterfeit-monkey
├──  hitchhikers-guide
├──  junior-arithmancer
├──  lostpig
├──  never-gives-up-her-dead
├──  savoir-faire
├──  superluminal-vagrant-twin
├──  the-bat
├──  the-wizard-sniffer
├──  tobys-nose
├──  violet
├──  zork1
├──  zork2
└──  zork3
```

## Launcher File

There is a `games.json` file in the same folder as the `main.py` file. As an example, here is a snippet of that file:

```json
[
  {
    "name": "Anchorhead",
    "folder": "anchor",
q    "command": "fizmo-ncursesw",
    "application": "anchor.z8"
  },
  {
    "name": "Hitchhikers Guide to the Galaxy",
    "folder": "hitchhikers-guide",
    "command": "fizmo-ncursesw",
    "application": "hitchhiker-r60-s861002.z3"
  }
]
```

The **name** field is the name that will be displayed on the menu.
The **folder** is the sub-folder name for the game.
The **command** is the application that will run the game file.
The **application** is the name of the actual game data file.

Interactive fiction game files require different interpreter engines to run them. Fortunately, all of these interpreters all available on my Linux distribution's package manager. These include:

- fizmo-ncursesw
- glulxe
- frotz
