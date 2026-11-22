from dataclasses import dataclass
from enum import Enum


class GameNotFoundError(Exception): ...


class GameStatus(Enum):
    PLAYING = "playing"
    BEATEN = "beaten"
    PLATINUMED = "platinumed"
    DROPPED = "dropped"


@dataclass
class Game:
    id: int
    title: str
    status: GameStatus = GameStatus.PLAYING


class Shelf:
    def __init__(self, games: list[Game] | None = None, next_id: int = 1) -> None:
        if games is None:
            self.games = []
        else:
            self.games = list(games)
        self.next_id = next_id

    def add_game(self, title: str) -> Game:
        new_game = Game(self.next_id, title)
        self.games.append(new_game)
        self.next_id += 1
        return new_game

    def list_games(self) -> list[Game]:
        return [game for game in self.games]

    def rename_game(self, game_id: int, new_title: str) -> Game:
        game = self._get_game(game_id)
        game.title = new_title
        return game

    def delete_game(self, game_id: int) -> Game:
        game = self._get_game(game_id)
        self.games.remove(game)
        return game

    def beat_game(self, game_id: int) -> Game:
        return self._set_status(game_id, GameStatus.BEATEN)

    def play_game(self, game_id: int) -> Game:
        return self._set_status(game_id, GameStatus.PLAYING)

    def plat_game(self, game_id: int) -> Game:
        return self._set_status(game_id, GameStatus.PLATINUMED)

    def drop_game(self, game_id: int) -> Game:
        return self._set_status(game_id, GameStatus.DROPPED)

    def _set_status(self, game_id: int, status: GameStatus) -> Game:
        game = self._get_game(game_id)
        game.status = status
        return game

    def _get_game(self, game_id: int) -> Game:
        for game in self.games:
            if game.id == game_id:
                return game
        raise GameNotFoundError(f"Game with id {game_id} not found")

    def __eq__(self, value: object) -> bool:
        return self.games == value.games and self.next_id == value.next_id
