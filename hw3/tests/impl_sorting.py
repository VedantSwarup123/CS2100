
import unittest
import pandas as pd
from src.sorting import CaseSorter

"""
test_sorting.py
Unit tests for sorting module.
Tests sorting functionality and urgency ranking system for 311 cases.
"""



class TestCaseSorter(unittest.TestCase):
    """Test cases for sorting module functions."""

    def setUp(self) -> None:
        self.sorter = CaseSorter()
        self.base_df = pd.DataFrame(
            {
                "category": ["Noise", "Tree Emergency", "Illegal Dumping", "Flooding"],
                "days_open": [5, 2, 15, 9],
            }
        )

    def test_sort_by_days_open_descending_default(self)->None:
        """sort_by_days_open should sort by days_open descending by default."""
        result = self.sorter.sort_by_days_open(self.base_df)
        self.assertListEqual(result["days_open"].tolist(), [15, 9, 5, 2])

    def test_sort_by_days_open_ascending(self)->None:
        """sort_by_days_open should support ascending order."""
        result = self.sorter.sort_by_days_open(self.base_df, ascending=True)
        self.assertListEqual(result["days_open"].tolist(), [2, 5, 9, 15])

    def test_sort_by_days_open_non_numeric_raises(self)->None:
        """Non-numeric days_open values should raise ValueError."""
        df = pd.DataFrame({"category": ["Noise", "Tree Emergency"], "days_open": ["bad", "3"]})
        with self.assertRaises(ValueError):
            self.sorter.sort_by_days_open(df)

    def test_create_urgency_ranking_prioritizes_safety_categories(self)->None:
        """create_urgency_ranking should place safety-related categories first."""
        df = pd.DataFrame(
            {
                "category": [
                    "Tree Emergency",
                    "Noise",
                    "Flood Hazard",
                    "Parking Violation",
                ],
                "days_open": [3, 10, 4, 7],
            }
        )
        ranking = self.sorter.create_urgency_ranking(df)

        self.assertLess(ranking["Tree Emergency"], ranking["Noise"])
        self.assertLess(ranking["Flood Hazard"], ranking["Parking Violation"])

    def test_create_urgency_ranking_missing_days_open(self)->None:
        """Missing days_open column should raise KeyError."""
        df = pd.DataFrame({"category": ["Noise", "Litter"]})
        with self.assertRaises(KeyError):
            self.sorter.create_urgency_ranking(df)

    def test_filter_data_returns_only_ranked_categories(self)->None:
        """filter_data should keep only categories present in ranking."""
        ranking = {"Noise": 2, "Flood": 3}
        df = pd.DataFrame({"category": ["Noise", "Parking", "Flood"], "days_open": [1, 2, 3]})

        filtered = self.sorter.filter_data(df, ranking)
        self.assertListEqual(filtered["category"].tolist(), ["Noise", "Flood"])

    def test_filter_data_raises_on_empty_ranking(self)->None:
        """Empty urgency ranking should trigger ValueError."""
        df = pd.DataFrame({"category": ["Noise"], "days_open": [2]})
        with self.assertRaises(ValueError):
            self.sorter.filter_data(df, {})

    def test_sort_by_urgency_orders_by_rank_then_days_open(self)->None:
        """sort_by_urgency should order by rank first, then days_open descending."""
        ranking = {"Tree Emergency": 1, "Noise": 2}
        df = pd.DataFrame(
            {
                "category": ["Noise", "Tree Emergency", "Noise"],
                "days_open": [4, 3, 12],
            }
        )

        result = self.sorter.sort_by_urgency(df, ranking)
        self.assertListEqual(
            list(zip(result["category"], result["days_open"])),
            [("Tree Emergency", 3), ("Noise", 12), ("Noise", 4)],
        )

    def test_sort_by_urgency_missing_category_column(self)->None:
        """Sort by urgency should require category column."""
        ranking = {"Noise": 1}
        df = pd.DataFrame({"days_open": [1, 2, 3]})
        with self.assertRaises(KeyError):
            self.sorter.sort_by_urgency(df, ranking)

    def test_sort_by_urgency_raises_for_unknown_category(self)->None:
        """Categories missing from ranking should raise ValueError."""
        ranking = {"Noise": 1}
        df = pd.DataFrame({"category": ["Noise", "Litter"], "days_open": [1, 5]})
        with self.assertRaises(ValueError):
            self.sorter.sort_by_urgency(df, ranking)


if __name__ == "__main__":
    unittest.main()
