from persistence import DATA_FILE, save
from shelf import GameNotFoundError, Shelf


def cmd_drop(shelf: Shelf, *args: str) -> None:
    if len(args) < 1:
        print("Usage: drop game_id")
        return

    # Convert id from string to int
    try:
        game_id = int(args[0])
    except ValueError:
        print("Error: invalid id value")
        return

    try:
        game = shelf.drop_game(game_id)
        print(f"Game '{game.title}' status set to '{game.status.value}'")
    except GameNotFoundError as e:
        print(f"Error: {e}")
        return

    save(shelf, DATA_FILE)
