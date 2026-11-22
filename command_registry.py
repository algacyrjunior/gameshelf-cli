from cmd_add import cmd_add
from cmd_beat import cmd_beat
from cmd_delete import cmd_delete
from cmd_drop import cmd_drop
from cmd_exit import cmd_exit
from cmd_list import cmd_list
from cmd_plat import cmd_plat
from cmd_play import cmd_play
from cmd_rename import cmd_rename
from shelf import Shelf


def cmd_help(shelf: Shelf, *args: str) -> None:
    print()
    print("GameShelf CLI")
    print()
    for name, cmd in COMMANDS.items():
        print(f"- {name}: {cmd['desc']}")
    print()


COMMANDS = {
    "help": {"desc": "Show command options", "callback": cmd_help},
    "exit": {"desc": "Exit gameshelf", "callback": cmd_exit},
    "list": {"desc": "List games", "callback": cmd_list},
    "add": {"desc": "Add a new game", "callback": cmd_add},
    "delete": {"desc": "Delete game", "callback": cmd_delete},
    "rename": {"desc": "Rename game title", "callback": cmd_rename},
    "beat": {"desc": "Set game status to 'beaten'", "callback": cmd_beat},
    "play": {"desc": "Set game status to 'playing'", "callback": cmd_play},
    "plat": {"desc": "Set game status to 'platinumed'", "callback": cmd_plat},
    "drop": {"desc": "Set game status to 'dropped'", "callback": cmd_drop},
}
