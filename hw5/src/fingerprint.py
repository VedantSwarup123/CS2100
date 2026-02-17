#!/usr/bin/env python3
"""
HW5: Fingerprint Processing - implement the `Fingerprint` class as described in README.md
"""
from typing import TypeVar

T = TypeVar(
    "T", bound="Fingerprint"
)  # Generic type that must be a subclass of Fingerprint


class Fingerprint:
    """Class to represent a fingerprint with associated metadata."""

    match_threshold = 0.9

    def __init__(
        self, data: list[list[str]], name: str, year: int, rows: int, cols: int
    ) -> None:
        """
        Initialize a Fingerprint object with the given data and metadata.

        Arguments:
            data (list[list[str]]): 2D list representing the fingerprint pixels
            name (str): Name associated with the fingerprint
            year (int): Year the fingerprint was recorded
            rows (int): Number of rows in the fingerprint data
            cols (int): Number of columns in the fingerprint data
        """
        self._image = "\n".join("".join(row) for row in data)
        self._name = name
        self._year = year
        self._rows = rows
        self._cols = cols

    @property
    def image(self) -> str:
        """Return the fingerprint image as a string."""
        return self._image

    @property
    def rows(self) -> int:
        """Return the number of rows in the fingerprint."""
        return self._rows

    @property
    def cols(self) -> int:
        """Return the number of columns in the fingerprint."""
        return self._cols

    @property
    def name(self) -> str:
        """Return the name associated with the fingerprint."""
        return self._name

    @property
    def year(self) -> int:
        """Return the year the fingerprint was recorded."""
        return self._year

    def __str__(self) -> str:
        return f"Fingerprint for: {self._name}. Year recorded: {self._year}"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Fingerprint):
            return False

        if self._rows != other._rows or self._cols != other._cols:
            return False

        matching_pixels = 0
        total_pixels = self._rows * self._cols

        # Convert string images to comparable format
        self_chars = self._image.replace('\n', '')
        other_chars = other._image.replace('\n', '')

        for i, char in enumerate(self_chars):
            if char == other_chars[i]:
                matching_pixels += 1

        match_percentage = matching_pixels / total_pixels
        return match_percentage >= Fingerprint.match_threshold

    @classmethod
    def from_file(cls: type[T], filename: str) -> T:
        """
        Create a Fingerprint object by reading fingerprint data from the file."""
        with open(filename, 'r', encoding='utf-8') as f:
            lines = f.readlines()

        name = lines[0].strip()
        year = int(lines[1].strip())
        rows = int(lines[2].strip())
        cols = int(lines[3].strip())

        data = []
        for i in range(4, 4 + rows):
            if i < len(lines):
                row_data = list(lines[i].rstrip('\n').ljust(cols))
                data.append(row_data)
            else:
                data.append([' '] * cols)

        return cls(data, name, year, rows, cols)
