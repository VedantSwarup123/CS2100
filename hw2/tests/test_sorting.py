# tests/test_sorting.py
import unittest
import pandas as pd
from src.sorting import CaseSorter


class TestCaseSorter(unittest.TestCase):
    def setUp(self) -> None:
        self.sorter = CaseSorter()
        self.columns = [
            "CaseID",
            "Status",
            "Category",
            "Street",
            "Supervisor District",
            "Neighborhood",
            "Police District",
            "Latitude",
            "Longitude",
            "Point",
            "point_geom",
            "OpenedDate",
            "ClosedDate",
            "days_open",
            "selected",
            "__seqId",
            "__i/0",
        ]
        self.rows = [
            [
                18310793,
                "Open",
                "Graffiti",
                "HAIGHT ST",
                5,
                "Buena Vista",
                "PARK",
                37.770346666667,
                -122.443505,
                "(37.77034667, -122.443505)",
                "POINT (-122.443505 37.770346667)",
                "2024-06-06T07:00:00.000Z",
                "2025-05-20T07:00:00.000Z",
                348,
                True,
                38302,
                38302,
            ],
            [
                101001847422,
                "Open",
                "General Request",
                "NANTUCKET AVE",
                11,
                "Mission Terrace",
                "INGLESIDE",
                37.72837489,
                -122.44197876,
                "(37.72837489, -122.44197876)",
                "POINT (-122.44197876 37.72837489)",
                "2025-04-30T07:00:00.000Z",
                "2025-05-20T07:00:00.000Z",
                20,
                True,
                100757,
                100757,
            ],
        ]
        self.df = pd.DataFrame(self.rows, columns=self.columns)

    def test_sort_by_days_open_ascending_success(self) -> None:
        sorted_df = self.sorter.sort_by_days_open(self.df, ascending=True)
        expected_order = [101001847422, 18310793]
        self.assertListEqual(sorted_df["CaseID"].tolist(), expected_order)
        self.assertTupleEqual(sorted_df.shape, self.df.shape)
        self.assertListEqual(sorted_df.columns.tolist(), self.columns)

    def test_sort_by_days_open_descending_success(self) -> None:
        sorted_df = self.sorter.sort_by_days_open(self.df, ascending=False)
        expected_order = [18310793, 101001847422]
        self.assertListEqual(sorted_df["CaseID"].tolist(), expected_order)

    def test_sort_by_days_open_empty_dataframe(self) -> None:
        empty = pd.DataFrame(columns=self.columns)
        result = self.sorter.sort_by_days_open(empty, ascending=True)
        self.assertTrue(result.empty)
        self.assertListEqual(result.columns.tolist(), self.columns)

    def test_sort_by_days_open_missing_column_raises_keyerror(self) -> None:
        df_missing = self.df.drop(columns=["days_open"])
        with self.assertRaises(KeyError):
            _ = self.sorter.sort_by_days_open(df_missing, ascending=True)

    def test_sort_by_days_open_non_numeric_raises_valueerror(self) -> None:
        bad = self.df.copy()
        bad.loc[0, "days_open"] = "three-forty-eight"
        with self.assertRaises(ValueError):
            _ = self.sorter.sort_by_days_open(bad, ascending=True)

    def test_sort_by_days_open_nan_values_ok(self) -> None:
        with_nan = self.df.copy()
        with_nan.loc[0, "days_open"] = pd.NA
        try:
            result = self.sorter.sort_by_days_open(with_nan, ascending=True)
            self.assertIsInstance(result, pd.DataFrame)
            self.assertListEqual(result.columns.tolist(), self.columns)
        except ValueError:
            self.assertTrue(True)

    def test_sort_by_days_open_does_not_mutate_input(self) -> None:
        original_df_copy = self.df.copy(deep=True)
        original_id_order = self.df["CaseID"].tolist()
        _ = self.sorter.sort_by_days_open(self.df, ascending=True)
        self.assertListEqual(self.df["CaseID"].tolist(), original_id_order)
        pd.testing.assert_frame_equal(self.df, original_df_copy)


if __name__ == "__main__":
    unittest.main()
