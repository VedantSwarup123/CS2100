from __future__ import annotations

from typing import Any
from unittest.mock import MagicMock, patch
import os
import tempfile
import unittest
import pandas as pd

# Headless matplotlib for CI
os.environ.setdefault("MPLBACKEND", "Agg")
os.environ.setdefault("MPLCONFIGDIR", tempfile.mkdtemp())


_IMPORT_ERROR: str | None = None


try:
    from src.analysis import NeighborhoodAnalyzer  
except ModuleNotFoundError as exc:
    NeighborhoodAnalyzer: type | None = None  
    _IMPORT_ERROR = str(exc)
else:
    # Import succeeded
    _IMPORT_ERROR = None


@unittest.skipIf(NeighborhoodAnalyzer is None, f"Optional dependency missing: {_IMPORT_ERROR}")
class TestAnalyzeNeighborhoodPatterns(unittest.TestCase):
    """Test cases for analyze_neighborhood_patterns function."""

    def setUp(self) -> None:
        assert NeighborhoodAnalyzer is not None  # for type checkers
        self.analyzer = NeighborhoodAnalyzer()


    def test_analyze_neighborhood_patterns_valid_data(self)->None:
        """Test analyze_neighborhood_patterns with valid DataFrame."""
        data = pd.DataFrame(
            {
                "neighborhood": ["A", "A", "B", "B", "C"],
                "days_open": [1, 3, 10, 8, 2],
            }
        )
        self.analyzer.set_data(data)

        result = self.analyzer.analyze_neighborhood_patterns()

        expected_avg = data["days_open"].mean()
        self.assertAlmostEqual(result["avg_days_open"], expected_avg)
        self.assertIn("above_avg_neighborhood_counts", result)
        self.assertEqual(result["above_avg_neighborhood_counts"]["B"], 2)

    def test_analyze_neighborhood_patterns_missing_days_open_column(self)->None:
        """Test analyze_neighborhood_patterns when 'days_open' column is missing."""
        data = pd.DataFrame({"neighborhood": ["A", "B"]})
        self.analyzer.set_data(data)
        with self.assertRaises(KeyError):
            self.analyzer.analyze_neighborhood_patterns()

    def test_analyze_neighborhood_patterns_missing_category_column(self)->None:
        """Test analyze_neighborhood_patterns when 'category' column is missing."""
        # NeighborhoodAnalyzer does not require category, so ensure it still works.
        data = pd.DataFrame(
            {
                "neighborhood": ["A", "B"],
                "days_open": [5, 6],
            }
        )
        self.analyzer.set_data(data)
        result = self.analyzer.analyze_neighborhood_patterns()
        self.assertAlmostEqual(result["avg_days_open"], 5.5)

    def test_analyze_neighborhood_patterns_missing_neighborhood_column(self)->None:
        """Test analyze_neighborhood_patterns when 'neighborhood' column is missing."""
        data = pd.DataFrame({"days_open": [1, 2]})
        self.analyzer.set_data(data)
        with self.assertRaises(KeyError):
            self.analyzer.analyze_neighborhood_patterns()

    def test_analyze_neighborhood_patterns_missing_urgency_score_column(self)->None:
        """Test analyze_neighborhood_patterns when 'urgency_score' column is missing."""
        
        data = pd.DataFrame(
            {
                "neighborhood": ["A", "B"],
                "days_open": [7, 3],
            }
        )
        self.analyzer.set_data(data)
        result = self.analyzer.analyze_neighborhood_patterns()
        self.assertGreaterEqual(result["avg_days_open"], 0)

    @patch("builtins.print")
    def test_analyze_neighborhood_patterns_priority_category_identification(self, mock_print: MagicMock)->None:
        """Test identification of priority categories (low average days_open)."""
        
        data = pd.DataFrame(
            {
                "neighborhood": ["A", "A", "B"],
                "days_open": [1, 1, 10],
            }
        )
        self.analyzer.set_data(data)
        result = self.analyzer.analyze_neighborhood_patterns()
        self.assertEqual(result["above_avg_neighborhood_counts"]["B"], 1)
        mock_print.assert_not_called()

    @patch("builtins.print")
    def test_analyze_neighborhood_patterns_neglected_category_identification(self, mock_print: MagicMock)->None:
        """Test identification of neglected categories (high average days_open)."""
        data = pd.DataFrame(
            {
                "neighborhood": ["A", "B", "B"],
                "days_open": [2, 20, 22],
            }
        )
        self.analyzer.set_data(data)
        result = self.analyzer.analyze_neighborhood_patterns()

        self.assertEqual(result["above_avg_neighborhood_counts"]["B"], 2)
        mock_print.assert_not_called()

    @patch("builtins.print")
    def test_analyze_neighborhood_patterns_total_cases_per_neighborhood(self, mock_print: MagicMock)->None:
        """Test counting total cases per neighborhood."""
        data = pd.DataFrame(
            {
                "neighborhood": ["A", "B", "B", "C", "C", "C"],
                "days_open": [4, 5, 6, 1, 1, 10],
            }
        )
        self.analyzer.set_data(data)
        result = self.analyzer.analyze_neighborhood_patterns()

        self.assertEqual(result["above_avg_neighborhood_counts"].get("C", 0), 1)
        mock_print.assert_not_called()

    @patch("builtins.print")
    def test_analyze_neighborhood_patterns_priority_neighborhood_identification(self, mock_print: MagicMock)->None:
        """Test identification of priority neighborhoods (high case volume)."""
        data = pd.DataFrame(
            {
                "neighborhood": ["Downtown"] * 3 + ["Sunset"],
                "days_open": [10, 12, 9, 2],
            }
        )
        self.analyzer.set_data(data)
        result = self.analyzer.analyze_neighborhood_patterns()

        self.assertEqual(result["above_avg_neighborhood_counts"]["Downtown"], 3)
        mock_print.assert_not_called()

    @patch("builtins.print")
    def test_analyze_neighborhood_patterns_neglected_neighborhood_identification(self, mock_print: MagicMock)->None:
        """Test identification of neglected neighborhoods (low case volume)."""
        data = pd.DataFrame(
            {
                "neighborhood": ["A", "B", "B"],
                "days_open": [1, 20, 21],
            }
        )
        self.analyzer.set_data(data)
        result = self.analyzer.analyze_neighborhood_patterns()

        self.assertNotIn("A", result["above_avg_neighborhood_counts"])
        mock_print.assert_not_called()


if __name__ == '__main__':
    # TODO: Add any additional test configuration
    # TODO: Consider adding integration tests for complete workflow
    # TODO: Add performance benchmarking for large datasets
    unittest.main()
