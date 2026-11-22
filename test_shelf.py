import unittest

from shelf import GameNotFoundError, GameStatus, Shelf


class TestGameShelf(unittest.TestCase):
    def setUp(self) -> None:
        self.gameshelf = Shelf()

    # Addition
    def test_add_game(self):
        self.gameshelf.add_game("Celeste")

        games = self.gameshelf.list_games()
        self.assertEqual(len(games), 1)

        game = games[0]
        game_id, title, status = game.id, game.title, game.status
        self.assertEqual(game_id, 1)
        self.assertEqual(title, "Celeste")
        self.assertEqual(status, GameStatus.PLAYING)

    def test_add_game_unique_ids(self):
        self.gameshelf.add_game("Celeste")
        self.gameshelf.add_game("Resident Evil 4")

        games = self.gameshelf.list_games()
        first = games[0]
        second = games[1]
        self.assertNotEqual(first.id, second.id)

    # Listing
    def test_list_games_many(self):
        new_game = self.gameshelf.add_game("Celeste")
        another_game = self.gameshelf.add_game("A Mortician's Tale")
        games = self.gameshelf.list_games()
        self.assertEqual(games, [new_game, another_game])

    def test_list_games_empty(self):
        games = self.gameshelf.list_games()
        self.assertEqual(games, [])

    # Renaming
    def test_rename_game(self):
        game_with_typo = self.gameshelf.add_game("Title with typo")
        game_after = self.gameshelf.rename_game(game_with_typo.id, "Celeste")
        self.assertEqual(game_after.title, "Celeste")

    def test_rename_game_not_found(self):
        self.assertRaises(GameNotFoundError, self.gameshelf.rename_game, 1, "Celeste")

    # Status Changing
    def test_status_changing(self):
        game = self.gameshelf.add_game("Celeste")

        game_after = self.gameshelf.beat_game(game.id)
        self.assertEqual(game_after.status, GameStatus.BEATEN)

        game_after = self.gameshelf.play_game(game.id)
        self.assertEqual(game_after.status, GameStatus.PLAYING)

        game_after = self.gameshelf.plat_game(game.id)
        self.assertEqual(game_after.status, GameStatus.PLATINUMED)

        game_after = self.gameshelf.drop_game(game.id)
        self.assertEqual(game_after.status, GameStatus.DROPPED)

    def test_status_changing_not_found(self):
        self.assertRaises(GameNotFoundError, self.gameshelf.beat_game, 1)

    # Deletion
    def test_delete_game(self):
        new_game = self.gameshelf.add_game("Celeste")
        another_game = self.gameshelf.add_game("A Mortician's Tale")
        deleted = self.gameshelf.delete_game(another_game.id)
        self.assertEqual(self.gameshelf.list_games(), [new_game])
        self.assertEqual(deleted, another_game)

    def test_delete_game_not_found(self):
        self.assertRaises(GameNotFoundError, self.gameshelf.delete_game, 1)

    # Retrieving
    def test_get_game(self):
        expected = self.gameshelf.add_game("The Legend of Zelda")
        got = self.gameshelf._get_game(expected.id)
        self.assertEqual(expected, got)

    def test_get_game_not_found(self):
        self.assertRaises(GameNotFoundError, self.gameshelf._get_game, 1)


if __name__ == "__main__":
    unittest.main()
