

import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import MagicMock, patch

"""test_visualization.py
Unit tests for visualization module.
Tests geographic visualization functionality for 311 cases.
"""

import pandas as pd

os.environ.setdefault("MPLBACKEND", "Agg")
os.environ.setdefault("MPLCONFIGDIR", tempfile.mkdtemp())

try:
    from src.visualization import Visualization
except ModuleNotFoundError as exc: 
    Visualization = None  
    _VIS_IMPORT_ERROR = exc
else:
    _VIS_IMPORT_ERROR = None


@unittest.skipIf(Visualization is None, f"Optional dependency missing: {_VIS_IMPORT_ERROR}")
class TestVisualization(unittest.TestCase):
    """Test cases for visualization module functions."""

    def setUp(self) -> None:
        self.subplots_patcher = patch("src.visualization.plt.subplots")
        self.show_patcher = patch("src.visualization.plt.show")
        self.savefig_patcher = patch("src.visualization.plt.savefig")

        self.subplots_mock = self.subplots_patcher.start()
        self.show_mock = self.show_patcher.start()
        self.savefig_mock = self.savefig_patcher.start()

        self.fig_mock = MagicMock(name="figure")
        self.ax_mock = MagicMock(name="axes")
        self.subplots_mock.return_value = (self.fig_mock, self.ax_mock)

    def tearDown(self) -> None:
        self.subplots_patcher.stop()
        self.show_patcher.stop()
        self.savefig_patcher.stop()

    def test_plot_cases_on_map_valid_coordinates(self) -> None:
        """Test plot_cases_on_map with valid latitude and longitude data."""
        data = pd.DataFrame(
            {
                "Latitude": [37.77, 37.78],
                "Longitude": [-122.41, -122.42],
            }
        )
        viz = Visualization(data)

        fig, ax = viz.plot_cases_on_map()

        self.ax_mock.scatter.assert_called_once()
        args, kwargs = self.ax_mock.scatter.call_args
        self.assertEqual(list(args[0]), [-122.41, -122.42])
        self.assertEqual(list(args[1]), [37.77, 37.78])
        self.ax_mock.set_title.assert_called_with("311 Cases Geographic Distribution")
        self.assertIs(fig, self.fig_mock)
        self.assertIs(ax, self.ax_mock)

    def test_plot_cases_on_map_nan_coordinates(self) -> None:
        """Test plot_cases_on_map when all coordinates are NaN."""
        data = pd.DataFrame({"Latitude": [float("nan")], "Longitude": [float("nan")]})
        viz = Visualization(data)

        with self.assertRaises(ValueError):
            viz.plot_cases_on_map()

    def test_plot_cases_on_map_save_plot(self) -> None:
        """Test plot_cases_on_map saves plot when save_path is provided."""
        data = pd.DataFrame({"Latitude": [37.77], "Longitude": [-122.4]})
        viz = Visualization(data)
        save_path = Path(tempfile.gettempdir()) / "test_plot.png"

        viz.plot_cases_on_map(save_path=str(save_path))

        self.savefig_mock.assert_called_once()
        args, kwargs = self.savefig_mock.call_args
        self.assertEqual(Path(args[0]), save_path)
        self.assertEqual(kwargs["dpi"], 300)
        self.assertEqual(kwargs["bbox_inches"], "tight")
        self.show_mock.assert_called_once()

    def test_plot_cases_on_map_no_save_path(self) -> None:
        """Test plot_cases_on_map doesn't save when save_path is None."""
        data = pd.DataFrame({"Latitude": [37.77], "Longitude": [-122.4]})
        viz = Visualization(data)

        viz.plot_cases_on_map(save_path=None)

        self.savefig_mock.assert_not_called()
        self.show_mock.assert_called_once()


if __name__ == "__main__":
    os.environ.setdefault("MPLBACKEND", "Agg")
    # TODO: Consider setting matplotlib backend for headless testing
    # TODO: Add integration tests for visual output validation
    unittest.main()
