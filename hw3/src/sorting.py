"""
sorting.py
Module responsible for sorting 311 cases and managing urgency rankings.
Combines sorting and urgency functions as they work together conceptually.
"""

import pandas as pd

class CaseSorter:
    def __init__(self) -> None:
        pass

    def sort_by_days_open(self, df: pd.DataFrame, ascending: bool = False) -> pd.DataFrame:
        if "days_open" not in df.columns:
            raise KeyError("Missing 'days_open' column.")
        vals = pd.to_numeric(df["days_open"], errors="coerce")
        if vals.isna().any():
            raise ValueError("'days_open' contains non-numeric values.")
        out = df.copy()
        out["days_open"] = vals
        return out.sort_values("days_open", ascending=ascending, kind="mergesort").reset_index(drop=True)

    def create_urgency_ranking(self, df: pd.DataFrame) -> dict[str, int]:
        
        cat_col = "category" if "category" in df.columns else ("Category" if "Category" in df.columns else None)
        if cat_col is None:
            raise KeyError("Missing 'category' column (accepts 'category' or 'Category').")
        if "days_open" not in df.columns:
            raise KeyError("Missing 'days_open' column.")

    
        vals = pd.to_numeric(df["days_open"], errors="coerce")
        tmp = df.copy()
        tmp["days_open"] = vals
        tmp = tmp.dropna(subset=["days_open"])

        if tmp.empty:
            raise ValueError("No valid numeric values found in 'days_open'.")

        
        safety_words = [
            "emergency","hazard","gas","fire","sewer","electrical","downed",
            "tree emergency","traffic signal","streetlight out","medical",
            "carbon monoxide","flood","water main","sinkhole"
        ]
        def is_safety(c: str) -> bool:
            s = str(c).lower()
            return any(w in s for w in safety_words)

    
        cats = tmp[cat_col].astype(str).fillna("Unknown").unique().tolist()
        safety = sorted([c for c in cats if is_safety(c)])
        non_safety = [c for c in cats if c not in safety]

        # Among non-safety, higher median days_open => higher urgency (lower rank number)
        med = tmp.groupby(cat_col, dropna=False)["days_open"].median().reindex(non_safety).sort_values(ascending=False)

        # Build ranking: 1..N (smaller = more urgent)
        rank: dict[str, int] = {}
        r = 1
        for c in safety:
            rank[c] = r; r += 1
        for c in med.index.tolist():
            rank[c] = r; r += 1
        return rank


    def filter_data(self, df: pd.DataFrame, urgency_ranking: dict[str, int]) -> pd.DataFrame:
        if not urgency_ranking:
            raise ValueError("urgency_ranking is empty.")
        cat_col = "category" if "category" in df.columns else ("Category" if "Category" in df.columns else None)
        if cat_col is None:
            raise KeyError("Missing 'category' column (accepts 'category' or 'Category').")
        out = df[df[cat_col].astype(str).isin(urgency_ranking)].copy()
        if out.empty:
            raise ValueError("No data matches the provided categories.")
        return out.reset_index(drop=True)

    def sort_by_urgency(self, df: pd.DataFrame, urgency_ranking: dict[str, int]) -> pd.DataFrame:
        if not urgency_ranking:
            raise ValueError("urgency_ranking is empty.")
        cat_col = "category" if "category" in df.columns else ("Category" if "Category" in df.columns else None)
        if cat_col is None:
            raise KeyError("Missing 'category' column (accepts 'category' or 'Category').")
        if "days_open" not in df.columns:
            raise KeyError("Missing 'days_open' column.")
        vals = pd.to_numeric(df["days_open"], errors="coerce")
        if vals.isna().any():
            raise ValueError("'days_open' contains non-numeric values.")
        out = df.copy()
        out["days_open"] = vals
        missing = set(out[cat_col].astype(str).unique()) - set(urgency_ranking)
        if missing:
            raise ValueError(f"Categories missing from urgency_ranking: {list(missing)[:5]}")
        out["_rank"] = out[cat_col].astype(str).map(urgency_ranking)
        out = out.sort_values(["_rank", "days_open"], ascending=[True, False], kind="mergesort").reset_index(drop=True)
        return out.drop(columns=["_rank"])
