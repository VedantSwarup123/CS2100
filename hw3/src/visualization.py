from pathlib import Path
from typing import Iterable, Tuple

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
from matplotlib.figure import Figure
from matplotlib.axes import Axes


class Visualization:
    """
    Create geographic visualizations of 311 cases.

    Parameters
    ----------
    data:
        The DataFrame backing the plots. Use `set_data` to change later.
    """

    def __init__(self, data: pd.DataFrame | None = None) -> None:
        self.data = data
        self.setup_plotting_style()

    def setup_plotting_style(self) -> None:
        """Set a consistent plotting style for readability."""
        sns.set_theme(context="talk", style="whitegrid", palette="deep")
        plt.rcParams.setdefault("figure.figsize", (10, 6))
        plt.rcParams.setdefault("axes.titlesize", 16)
        plt.rcParams.setdefault("axes.labelsize", 12)

    def set_data(self, data: pd.DataFrame) -> None:
        """Set the dataset used for plotting."""
        self.data = data

    @staticmethod
    def _resolve_column(df: pd.DataFrame, candidates: Iterable[str]) -> str:
        """Return the first matching column name from the provided candidates."""
        for name in candidates:
            if name in df.columns:
                return name
        raise KeyError(f"None of the columns {list(candidates)} were found in the dataset.")

    @staticmethod
    def _prepare_coordinates(df: pd.DataFrame, lat_col: str, lon_col: str) -> pd.DataFrame:
        """
        Clean latitude and longitude columns, returning rows with valid numeric values.

        Raises
        ------
        ValueError
            If no valid coordinate pairs remain after cleaning.
        """
        coords = df[[lat_col, lon_col]].copy()
        coords[lat_col] = pd.to_numeric(coords[lat_col], errors="coerce")
        coords[lon_col] = pd.to_numeric(coords[lon_col], errors="coerce")
        coords = coords.dropna(subset=[lat_col, lon_col])
        if coords.empty:
            raise ValueError("No valid latitude/longitude coordinates available for plotting.")
        return coords

    def plot_cases_on_map(
        self,
        title: str = "311 Cases Geographic Distribution",
        save_path: str | None = None,) -> Tuple[Figure, Axes]:

        """
        Scatter plot of 311 cases using latitude and longitude coordinates.

        Parameters
        ----------
        title:
            Title applied to the figure (default: "311 Cases Geographic Distribution").
        save_path:
            Optional destination for a PNG copy of the plot.

        Returns
        -------
        tuple
            Matplotlib (figure, axes) objects for further customization.

        Raises
        ------
        ValueError
            If `set_data` has not been called or no valid coordinates exist.
        KeyError
            If latitude/longitude columns are missing.
        """
        if self.data is None:
            raise ValueError("No dataset available. Use set_data() before plotting.")

        df = self.data.copy()
        lat_col = self._resolve_column(df, ("latitude", "Latitude", "lat"))
        lon_col = self._resolve_column(df, ("longitude", "Longitude", "lon", "lng"))

        coords = self._prepare_coordinates(df, lat_col, lon_col)

        fig, ax = plt.subplots()
        ax.scatter(
            coords[lon_col],
            coords[lat_col],
            s=25,
            alpha=0.6,
            edgecolor="black",
            linewidth=0.2,
        )
        ax.set_title(title)
        ax.set_xlabel("Longitude")
        ax.set_ylabel("Latitude")
        ax.set_aspect("equal", adjustable="box")
        ax.grid(True, linestyle="--", linewidth=0.5, alpha=0.4)

        if save_path:
            save_target = Path(save_path).expanduser()
            save_target.parent.mkdir(parents=True, exist_ok=True)
            fig.savefig(save_target, dpi=300, bbox_inches="tight")
            print(f"Plot saved to: {save_target}")

        plt.show()
        return fig, ax
