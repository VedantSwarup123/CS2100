"""Login module for fingerprint authentication."""
import sys

from src.fingerprint import Fingerprint

sys.path.append(".")


class MaxTriesExceededError(Exception):
    """Custom exception raised when maximum authentication attempts are exceeded."""


class Login:  # pylint: disable=too-few-public-methods
    """Class to handle login attempts with fingerprint authentication."""

    def __init__(self, original: Fingerprint, max_tries: int = 3) -> None:
        """
        Initialize a Login object with the original fingerprint and max tries.

        Arguments:
            original (Fingerprint): The original user's fingerprint
            max_tries (int): Maximum number of failed attempts before lockout
        """
        self._original = original
        self._max_tries = max_tries
        self.__failed_attempts = 0

    def authenticate(self, fp: Fingerprint, match_threshold: float = 0.9) -> bool:
        """
        Authenticate a fingerprint against the original.

        Arguments:
            fp (Fingerprint): The fingerprint to authenticate
            match_threshold (float): The threshold for considering a match

        Returns:
            bool: True if authentication successful, False if failed

        Raises:
            MaxTriesExceededError: If max tries exceeded
        """
        if self.__failed_attempts >= self._max_tries:
            raise MaxTriesExceededError()

        Fingerprint.match_threshold = match_threshold

        if fp == self._original:
            self.__failed_attempts = 0
            return True

        self.__failed_attempts += 1
        print("Authentication failed")
        if self.__failed_attempts >= self._max_tries:
            raise MaxTriesExceededError()
        return False
