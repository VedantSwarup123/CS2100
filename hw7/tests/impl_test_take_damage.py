import unittest
import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from src.game import Game
from src.living_entity import Status
from src.player import Player
from src.zombie import Zombie
from src.spawner import ZombieSpawner
from src.sand import Sand


class TestLivingEntityTakeDamage(unittest.TestCase):

    def setUp(self):
        Game.GAME = None
        game = Game.__new__(Game)
        game._block_grid = [[Sand() for _ in range(10)] for _ in range(10)]
        game._entity_grid = [[None for _ in range(10)] for _ in range(10)]
        game._text = []
        game._positions = {}
        game.player = Player()
        Game.GAME = game

    def tearDown(self):
        Game.GAME = None

    def test_take_damage_reduces_hearts(self) -> None:
        zombie = Zombie()
        initial_hearts = zombie._num_hearts
        zombie.take_damage(2)
        self.assertEqual(zombie._num_hearts, initial_hearts - 2)

    def test_take_damage_cannot_exceed_current_hearts(self) -> None:
        zombie = Zombie()
        Game.GAME.place(zombie, 5, 5)
        zombie._num_hearts = 3
        zombie.take_damage(10)
        self.assertEqual(zombie._num_hearts, 0)

    def test_take_damage_updates_status_to_injured(self) -> None:
        zombie = Zombie()
        initial_hearts = zombie._num_hearts
        zombie.take_damage(initial_hearts - 1)
        self.assertEqual(zombie.status, Status.INJURED)

    def test_take_damage_updates_status_to_dead(self) -> None:
        zombie = Zombie()
        Game.GAME.place(zombie, 5, 5)
        zombie.take_damage(zombie._num_hearts)
        self.assertEqual(zombie.status, Status.DEAD)

    def test_take_damage_zero_damage(self) -> None:
        zombie = Zombie()
        initial_hearts = zombie._num_hearts
        zombie.take_damage(0)
        self.assertEqual(zombie._num_hearts, initial_hearts)

    def test_take_damage_adds_text_singular(self) -> None:
        zombie = Zombie()
        Game.GAME._text = []
        zombie.take_damage(1)
        self.assertTrue(any("1 heart" in text for text in Game.GAME._text))

    def test_take_damage_adds_text_plural(self) -> None:
        zombie = Zombie()
        Game.GAME._text = []
        zombie.take_damage(2)
        self.assertTrue(any("2 hearts" in text for text in Game.GAME._text))

    def test_take_damage_when_game_is_none(self) -> None:
        Game.GAME = None
        zombie = Zombie()
        initial_hearts = zombie._num_hearts
        zombie.take_damage(5)
        self.assertEqual(zombie._num_hearts, initial_hearts)


class TestSpawnerTakeDamage(unittest.TestCase):

    def setUp(self):
        Game.GAME = None
        game = Game.__new__(Game)
        game._block_grid = [[Sand() for _ in range(10)] for _ in range(10)]
        game._entity_grid = [[None for _ in range(10)] for _ in range(10)]
        game._text = []
        game._positions = {}
        game.player = Player()
        Game.GAME = game

    def tearDown(self):
        Game.GAME = None

    def test_take_damage_reduces_hardness(self) -> None:
        spawner = ZombieSpawner()
        initial_hardness = spawner._hardness
        spawner.take_damage(2)
        self.assertEqual(spawner._hardness, initial_hardness - 2)

    def test_take_damage_cannot_exceed_current_hardness(self) -> None:
        spawner = ZombieSpawner()
        Game.GAME.place(spawner, 5, 5)
        spawner._hardness = 3
        spawner.take_damage(10)
        self.assertEqual(spawner._hardness, 0)

    def test_take_damage_destroys_when_hardness_zero(self) -> None:
        spawner = ZombieSpawner()
        Game.GAME.place(spawner, 5, 5)
        spawner.take_damage(spawner._hardness)
        self.assertIsNone(Game.GAME.get_entity(5, 5))

    def test_take_damage_zero_damage(self) -> None:
        spawner = ZombieSpawner()
        initial_hardness = spawner._hardness
        spawner.take_damage(0)
        self.assertEqual(spawner._hardness, initial_hardness)

    def test_take_damage_adds_text_singular(self) -> None:
        spawner = ZombieSpawner()
        Game.GAME._text = []
        spawner.take_damage(1)
        self.assertTrue(any("1 unit" in text for text in Game.GAME._text))

    def test_take_damage_adds_text_plural(self) -> None:
        spawner = ZombieSpawner()
        Game.GAME._text = []
        spawner.take_damage(2)
        self.assertTrue(any("2 units" in text for text in Game.GAME._text))

    def test_take_damage_when_game_is_none(self) -> None:
        Game.GAME = None
        spawner = ZombieSpawner()
        initial_hardness = spawner._hardness
        spawner.take_damage(5)
        self.assertEqual(spawner._hardness, initial_hardness)

    def test_take_damage_when_already_destroyed(self) -> None:
        spawner = ZombieSpawner()
        spawner._hardness = 0
        spawner.take_damage(5)
        self.assertEqual(spawner._hardness, 0)


if __name__ == '__main__':
    unittest.main()
