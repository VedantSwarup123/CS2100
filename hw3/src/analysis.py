from typing import Any
import pandas as pd


class NeighborhoodAnalyzer:
    """
    Class responsible for analyzing patterns in case duration and categories by neighborhood.
    This class helps students explore potential equity issues.
    """
    def __init__(self, data: pd.DataFrame|None = None) -> None:
        self.data = data

    def set_data(self, data: pd.DataFrame) -> None:
        """Set the dataset for analysis."""
        self.data = data

    def analyze_neighborhood_patterns(self) -> dict[str, Any]:
        if self.data is None:
            raise ValueError("No data set. Please call set_data() first.")
    
        if "days_open" not in self.data.columns:
            raise KeyError("Missing 'days_open' column.")
        if "neighborhood" not in self.data.columns:
            raise KeyError("Missing 'neighborhood' column.")

        vals = pd.to_numeric(self.data["days_open"], errors="coerce")
        if vals.isna().any():
            raise ValueError("'days_open' contains non-numeric values.")

        df = self.data.copy()
        df["days_open"] = vals
        avg_days = float(df["days_open"].mean())
        above = df[df["days_open"] > avg_days]
        counts = above.groupby("neighborhood").size()
        counts = counts[counts > 0].sort_values(ascending=False)

        return {
        "avg_days_open": avg_days,
        "above_avg_neighborhood_counts": counts.to_dict()
    }
    