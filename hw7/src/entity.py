"""Module defining the base Entity class for all objects in the game."""

from abc import ABC, abstractmethod
from typing import Any, Optional
import random
import pygame

from src.position import Position
from src.damageable import Damageable


class Entity(ABC):
    """
    An animate or inanimate object in the game.

    Args:
        type_name: The type/name of the entity
        image_file_name: The filename of the image to load
    """

    def __init__(self, type_name: str, image_file_name: str) -> None:
        self.type: str = type_name
        self.image: Any = self._load_image(f"data/images/{image_file_name}")

    def _load_image(self, path: str) -> Any:
        """
        Load an image from the given path.
        """
        try:
            return pygame.image.load(path)
        except Exception as e:
            raise FileNotFoundError(f"Could not load image: {path}") from e

    @abstractmethod
    def tick(self) -> None:
        """Takes an action during its turn."""
        pass

    def exit(self) -> None:
        """
        Removes this entity from the game. It will no longer appear
        on the screen, and its tick method will no longer be called.
        """
        from src.game import Game  # Import here to avoid circular imports

        if Game.GAME:
            Game.GAME.remove(self)

    def __str__(self) -> str:
        """String representation of the entity."""
        return self.type

    def select_adjacent_empty_cell(self) -> Optional[Position]:
        """
        Returns the position of an empty cell adjacent to this entity or
        None if no adjacent empty cell exists or if this entity is not on
        the board.
        """
        from src.game import Game

        if Game.GAME is None:
            return None

        position = Game.GAME.get_position(self)
        if position is None:
            return None

        adjacent_offsets = [
            (-1, -1), (0, -1), (1, -1),
            (-1, 0), (1, 0),
            (-1, 1), (0, 1), (1, 1)
        ]

        for dx, dy in adjacent_offsets:
            new_x = position.x + dx
            new_y = position.y + dy
            if Game.GAME.is_empty(new_x, new_y):
                return Position(new_x, new_y)

        return None


class SpiderSpawner(Entity, Damageable, ABC):
    """A spawner that creates spiders in adjacent empty cells."""

    def __init__(self) -> None:
        super().__init__(type_name="Spider Spawner", image_file_name="SpawnerOnSand.png")
        self.spawn_probability: float = 0.3
        self._hardness: int = 6

    def _spawn_if_space(self) -> None:
        from src.game import Game
        from src.spider import Spider

        empty_cell = self.select_adjacent_empty_cell()
        if empty_cell is not None:
            spider = Spider()
            if Game.GAME:
                Game.GAME.place(spider, empty_cell.x, empty_cell.y)
                Game.GAME.add_text(f"Spider Spawner spawned a Spider at ({empty_cell.x}, {empty_cell.y}).")
        else:
            if Game.GAME:
                Game.GAME.add_text("Spider Spawner found no adjacent empty cell.")

    def tick(self) -> None:
        from src.game import Game

        rand_num = random.random()
        if Game.GAME:
            Game.GAME.add_text(f"Spider Spawner rolled {rand_num:.2f} (threshold: {self.spawn_probability}).")
        if rand_num < self.spawn_probability:
            self._spawn_if_space()

    def take_damage(self, damage: int) -> None:
        from src.game import Game

        if Game.GAME is None:
            return

        if self._hardness <= 0:
            return

        actual_damage = min(damage, self._hardness)
        self._hardness -= actual_damage
        text = "unit" if actual_damage == 1 else "units"

        Game.GAME.add_text(
            f"{self.type} took {actual_damage} {text} of damage. Hardness: {self._hardness}."
        )
        if self._hardness == 0:
            self._destroy()

    def _destroy(self) -> None:
        from src.game import Game

        if Game.GAME:
            Game.GAME.add_text(f"{self.type} has been destroyed.")
            self.exit()
