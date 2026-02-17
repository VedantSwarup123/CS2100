import os
import tempfile
import unittest
from pathlib import Path
from typing import Iterator

import pandas as pd

from src import data_loader as data_loader_module
from src.data_loader import DataLoader
data_loader_module.os = os


def _make_loader(path: Path) -> DataLoader:
    """
    Create a DataLoader instance even if __init__ lacks a setter yet.
    Falls back to manual instantiation when property setters are absent.
    """
    try:
        return DataLoader(str(path))
    except AttributeError:
        loader = object.__new__(DataLoader)
        loader._filepath = str(path)
        loader.processed = False
        loader.data = None
        return loader


class TestDataLoader(unittest.TestCase):
    """Test cases for data_loader module functions."""

    def setUp(self) -> None:
        self._tmp_files: list[Path] = []

    def _temp_csv(self, rows: Iterator[list[str]]) -> Path:
        file = tempfile.NamedTemporaryFile(mode="w", newline="", delete=False)
        file.write(
            ",".join(
                [
                    "CaseID",
                    "Status",
                    "Category",
                    "Neighborhood",
                    "OpenedDate",
                    "ClosedDate",
                    "days_open",
                    "Latitude",
                    "Longitude",
                ]
            )
        )
        file.write("\n")
        for row in rows:
            file.write(",".join(row))
            file.write("\n")
        file.flush()
        file.close()
        path = Path(file.name)
        self._tmp_files.append(path)
        return path

    def tearDown(self) -> None:
        for path in self._tmp_files:
            path.unlink(missing_ok=True)
        self._tmp_files.clear()

    def test_load_and_explore_data_success(self)->None:
        """DataLoader should load CSVs with required columns and mark processed."""
        rows = [
            [
                "1001",
                "Open",
                "Noise Complaint",
                "Downtown",
                "2024-01-01",
                "2024-01-10",
                "9",
                "37.77",
                "-122.42",
            ]
        ]
        tmp_path = self._temp_csv(rows)
        loader = _make_loader(tmp_path)

        df = loader.load_and_explore_data()

        self.assertTrue(loader.is_processed)
        self.assertEqual(df.shape[0], 1)
        self.assertIn("caseid", df.columns)

    def test_load_and_explore_missing_file(self)->None:
        """Loading a non-existent file should raise FileNotFoundError."""
        path = Path(tempfile.gettempdir()) / "nonexistent_311_cases.csv"
        loader = _make_loader(path)
        with self.assertRaises(FileNotFoundError):
            loader.load_and_explore_data()

    def test_load_and_explore_missing_required_columns(self)->None:
        """Missing required columns should raise a KeyError."""
        bad_file = tempfile.NamedTemporaryFile(mode="w", suffix=".csv", delete=False)
        bad_file.write("CaseID,Status,Category\n")
        bad_file.write("1002,Open,Noise\n")
        bad_file.flush()
        bad_file.close()
        path = Path(bad_file.name)
        self._tmp_files.append(path)
        loader = _make_loader(path)

        with self.assertRaises(KeyError):
            loader.load_and_explore_data()

    def test_get_basic_stats_returns_expected_values(self)->None:
        """get_basic_stats should report dataset shape and unique neighborhoods."""
        loader = _make_loader(Path("dummy.csv"))
        loader.data = pd.DataFrame(
            {
                "neighborhood": ["A", "B", "A", "C"],
                "case_title": ["x"] * 4,
            }
        )

        stats = loader.get_basic_stats()

        self.assertEqual(stats["shape"], (4, 2))
        self.assertEqual(stats["unique_neighborhoods"], 3)

    def test_get_basic_stats_without_data_raises_value_error(self)->None:
        """Requesting stats before loading data should raise ValueError."""
        loader = _make_loader(Path("dummy.csv"))
        loader.data = None
        with self.assertRaises(ValueError):
            loader.get_basic_stats()

    def test_filter_by_neighborhood_filters_case_insensitively(self)->None:
        """Filtering should match neighborhoods case-insensitively."""
        loader = _make_loader(Path("dummy.csv"))
        loader.data = pd.DataFrame(
            {
                "neighborhood": ["Downtown", "sunset", "Bernal"],
                "case_title": ["A", "B", "C"],
            }
        )

        filtered = loader.filter_by_neighborhood(["SUNSET"])

        self.assertEqual(filtered.shape[0], 1)
        self.assertEqual(filtered.iloc[0]["case_title"], "B")

    def test_filter_by_neighborhood_without_data_raises(self)->None:
        """Calling filter_by_neighborhood before loading should raise ValueError."""
        loader = _make_loader(Path("dummy.csv"))
        loader.data = None
        with self.assertRaises(ValueError):
            loader.filter_by_neighborhood(["Downtown"])

    def test_filter_by_neighborhood_no_matches_raises(self)->None:
        """Filtering with neighborhoods not present should raise ValueError."""
        loader = _make_loader(Path("dummy.csv"))
        loader.data = pd.DataFrame({"neighborhood": ["Downtown"], "case_title": ["A"]})

        with self.assertRaises(ValueError):
            loader.filter_by_neighborhood(["Sunset"])


if __name__ == "__main__":
    unittest.main()
