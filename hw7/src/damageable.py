"""Interface for damageable entities."""

from abc import ABC, abstractmethod


class Damageable(ABC):
    """Something capable of taking damage."""

    @abstractmethod
    def take_damage(self, damage: int) -> None:
        """
        Takes up to damage units of damage,
        printing a message with the amount of damage taken and the
        resulting status.
        """
        pass
