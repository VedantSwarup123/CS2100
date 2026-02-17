"""Class representing a spawner, which spawns entities of a specified type."""

from typing import TypeVar, Generic, Callable
from abc import ABC
import random
from src.entity import Entity
from src.damageable import Damageable

T = TypeVar("T", bound="Entity")


class Spawner(Entity, Damageable, ABC, Generic[T]):
    """A spawner of any type of Entity."""

    def __init__(
        self,
        spawn_type: str,
        spawn: Callable[[], T],
        spawn_probability: float,
        hardness: int
    ) -> None:
        super().__init__(
            type_name=f"{spawn_type} Spawner", image_file_name="SpawnerOnSand.png"
        )
        self._spawn_type: str = spawn_type
        self._spawn: Callable[[], T] = spawn
        self.spawn_probability: float = spawn_probability
        self._hardness: int = hardness

    def _spawn_if_space(self) -> None:
        from src.game import Game

        empty_cell = self.select_adjacent_empty_cell()
        if empty_cell is not None:
            new_entity = self._spawn()
            if Game.GAME:
                Game.GAME.place(new_entity, empty_cell.x, empty_cell.y)
                Game.GAME.add_text(
                    f"{self.type} spawned a {self._spawn_type} at ({empty_cell.x}, {empty_cell.y})."
                )
        else:
            if Game.GAME:
                Game.GAME.add_text(f"{self.type} found no adjacent empty cell.")

    def tick(self) -> None:
        from src.game import Game

        rand_num = random.random()
        if Game.GAME:
            Game.GAME.add_text(f"{self.type} rolled {rand_num:.2f} (threshold: {self.spawn_probability}).")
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


class ZombieSpawner(Spawner["Zombie"]):
    """A spawner that creates zombies in adjacent empty cells."""

    def __init__(self) -> None:
        from src.zombie import Zombie

        super().__init__(
            spawn_type="Zombie",
            spawn=lambda: Zombie(),
            spawn_probability=0.25,
            hardness=8
        )


class SheepSpawner(Spawner["Sheep"]):
    """A spawner that creates sheep in adjacent empty cells."""

    def __init__(self) -> None:
        from src.sheep import Sheep

        super().__init__(
            spawn_type="Sheep",
            spawn=lambda: Sheep(),
            spawn_probability=0.4,
            hardness=5
        )


class ZombieSpawnerSpawner(Spawner[ZombieSpawner]):
    """A spawner that creates zombie spawners in adjacent empty cells."""

    def __init__(self) -> None:
        super().__init__(
            spawn_type="Zombie Spawner",
            spawn=lambda: ZombieSpawner(),
            spawn_probability=0.15,
            hardness=10
        )
