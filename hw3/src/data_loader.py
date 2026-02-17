"""
data_loader.py
Module responsible for loading and basic exploration of 311 cases dataset.
Follows single responsibility principle: handles data input and initial exploration.
Updated
"""

from typing import Any
import os
import pandas as pd
import numpy as np
from collections import Counter


class DataLoader:
    """
    Class for loading and managing 311 cases data.
    """

    def __init__(self, filepath: str):
        """
        Initialize DataLoader with filepath, and set processed flag/property to False.
        """
        self._filepath = filepath 
        self.processed = False
        

    def load_and_explore_data(self) -> pd.DataFrame:
        """
        Load the 311 cases dataset and return the loaded data as a pandas dataframe.

        Returns:
            pd.DataFrame: Loaded dataset as a pandas DataFrame
            
        Raises:
            FileNotFoundError: If file doesn't exist
            ValueError: If data cannot be loaded 
            KeyError: If required columns are missing
        """
        if not os.path.exists(self._filepath):
            raise FileNotFoundError(f" File not found at: {self._filepath}")
        try:
            df = pd.read_csv(self._filepath)
        except Exception as e:
            raise ValueError(f" Failed to load CSV: {e}")
        required_cols = ['CaseID', 'Status', 'Category', 'Street', 'Supervisor District', 'Neighborhood', 'Police District', 'Latitude', 'Longitude', 'Point','point_geom', 'OpenedDate', 'ClosedDate', 'days_open', 'selected']
        missing = [c for c in required_cols if c not in df.columns]
        if missing:
            raise KeyError(f"Missing required columns: {missing}")
        print(" Data successfully loaded.")
        print(f" Shape: {df.shape[0]} rows × {df.shape[1]} columns\n")
        print("Columns:", ", ".join(df.columns[:10]), "...\n")
        print("Sample:")
        print(df.head(), "\n")
        self.data = df
        self.processed = True #marks end of data loading 
        return df
    


    def get_basic_stats(self) -> dict[str, Any]:
        """
        Get basic statistics about the loaded dataset (shape and number of unique neighborhoods).
        
        Returns:
            Dict[str, Any]: Dictionary containing basic statistics (shape and number of unique neighborhoods)
            Example output:
                {
                    'shape': (1000, 15), # (Number of rows, Number of columns)
                    'unique_neighborhoods': 50 # Number of unique neighborhoods in the dataset
                }
            
        Raises:
            ValueError: If data hasn't been loaded yet
        """
        if self.data is None:
            raise ValueError("Data not loaded. Please call load_and_explore_data() first.")
        if "Neighborhood" not in self.data.columns:
            raise KeyError("Missing 'neighborhood' column in dataset.")

        stats = {
            "shape": self.data.shape,
            "unique_neighborhoods": self.data["Neighborhood"].nunique()
        }
        return stats




    def filter_by_neighborhood(self, neighborhoods: list[str]) -> pd.DataFrame:
        """
        Filter data by neighborhood names, only including cases from the specified neighborhoods.
        
        Args:
            neighborhoods (List[str]): List of neighborhood names to filter by. 
            The names are case-insensitive, and neighborhoods in the list and in the 
            dataframe are both converted to lowercase for comparison.

        Returns:
            pd.DataFrame: Filtered dataset only including cases from the specified neighborhoods

        Raises:
            ValueError: If data isn't loaded yet
            ValueError: If no data matches the filter
        """
       
        if self.data is None:
            raise ValueError("Data not loaded. Please call load_and_explore_data() first.")

        df = self.data.copy()
        df["Neighborhood"] = df["Neighborhood"].astype(str).str.lower()
        neighborhoods_lower = [n.lower() for n in neighborhoods]

        filtered = df[df["Neighborhood"].isin(neighborhoods_lower)]

        if filtered.empty:
            raise ValueError(f"No rows found for neighborhoods: {neighborhoods}")

        return filtered

    @property
    def is_processed(self) -> bool:
        """
        Check if data has been processed. ie. If it has been loaded with load_and_explore_data.
        """
        return self.processed


    @property
    def filepath(self) -> str:
        """
        Get the file path used to initialize the DataLoader.

        Returns:
            str: File path of the dataset
        """
        return self._filepath  
    
