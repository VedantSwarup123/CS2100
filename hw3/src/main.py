from __future__ import annotations

import sys
from pathlib import Path
from typing import Iterable, Tuple

import pandas as pd

from data_loader import DataLoader
from sorting import CaseSorter
from analysis import NeighborhoodAnalyzer
from visualization import Visualization


DEFAULT_DATASET = Path(__file__).resolve().parent.parent / "data" / "311_Cases_SF.csv"


def _resolve_data_path(args: Iterable[str]) -> Path:
    """Return the dataset path using CLI args or the default location."""
    path = None
    for arg in args:
        if arg.strip():
            path = Path(arg).expanduser()
            break
    return path if path else DEFAULT_DATASET


def _load_dataset(path: Path) -> Tuple[pd.DataFrame, DataLoader | None]:
    """
    Load the dataset using DataLoader when available, otherwise fall back to pandas.
    Returns the dataframe and the loader instance (if successfully created).
    """
    loader: DataLoader | None = None
    try:
        loader = DataLoader(str(path))
        data = loader.load_and_explore_data()
    except Exception as exc:
        print(f"  Falling back to direct CSV load: {exc}")
        data = pd.read_csv(path)
        if loader is not None:
            loader.data = data
            loader.processed = True
    return data, loader


def _standardize_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Return a copy of the dataframe with lower-case, stripped column names."""
    out = df.copy()
    out.columns = out.columns.str.lower().str.strip()
    return out


def _ensure_numeric_days(df: pd.DataFrame, column: str = "days_open") -> pd.DataFrame:
    """
    Ensure the days_open column is numeric and drop rows where conversion fails.
    Makes a defensive copy to avoid mutating caller.
    """
    out = df.copy()
    if column not in out.columns:
        raise KeyError(f"Missing '{column}' column required for analysis.")
    out[column] = pd.to_numeric(out[column], errors="coerce")
    out = out.dropna(subset=[column])
    return out


def _column_name(df: pd.DataFrame, candidates: Iterable[str]) -> str:
    """Return the first column name present in the dataframe from the candidates."""
    for name in candidates:
        if name in df.columns:
            return name
    raise KeyError(f"None of the candidate columns {list(candidates)} exist in the dataframe.")


def _print_series(title: str, series: pd.Series, max_items: int = 5, precision: int = 1) -> None:
    """Pretty-print the head of a Series for quick inspection."""
    if series.empty:
        print(f"{title}: (no data)")
        return
    displayed = series.head(max_items)
    formatted = displayed.round(precision) if pd.api.types.is_numeric_dtype(displayed) else displayed
    print(f"{title}:")
    for idx, value in formatted.items():
        print(f"  - {idx}: {value}")


def _prompt_yes_no(message: str, default: bool = False) -> bool:
    """
    Prompt the user for a yes/no response.
    Defaults to provided value when stdin is not interactive or input fails.
    """
    if not sys.stdin.isatty():
        return default
    try:
        response = input(f"{message} [{'Y/n' if default else 'y/N'}]: ").strip().lower()
    except EOFError:
        return default
    if not response:
        return default
    return response in ("y", "yes")


def main(argv: list[str] | None = None) -> None:
    """Run the 311 cases analysis workflow end-to-end."""
    args = argv if argv is not None else sys.argv[1:]

    print("=" * 60)
    print("311 CASES ANALYSIS SYSTEM")
    print("=" * 60)

    data_path = _resolve_data_path(args)
    if not data_path.exists():
        raise FileNotFoundError(f"Unable to locate dataset at {data_path}")

    print("\n1. Loading and exploring data...")
    data, loader = _load_dataset(data_path)
    standardized = _standardize_columns(data)

    neighborhood_col = _column_name(standardized, ("neighborhood",))
    try:
        stats = loader.get_basic_stats() if loader else {
            "shape": standardized.shape,
            "unique_neighborhoods": standardized[neighborhood_col].nunique()
        }
    except Exception:
        stats = {
            "shape": standardized.shape,
            "unique_neighborhoods": standardized[neighborhood_col].nunique()
        }
    print(f" Dataset shape: {stats['shape'][0]} rows × {stats['shape'][1]} columns")
    print(f" Unique neighborhoods: {stats['unique_neighborhoods']}")

    cleaned = _ensure_numeric_days(standardized, "days_open")
    cleaned[neighborhood_col] = cleaned[neighborhood_col].astype(str).str.strip()

    print("\n2. Creating urgency rankings and sorting data...")
    sorter = CaseSorter()
    urgency_ranking = sorter.create_urgency_ranking(cleaned)
    filtered = sorter.filter_data(cleaned, urgency_ranking)
    sorted_by_urgency = sorter.sort_by_urgency(filtered, urgency_ranking)

    print("Top ranked categories:")
    for category, rank in sorted(urgency_ranking.items(), key=lambda kv: kv[1])[:10]:
        print(f"  - Rank {rank}: {category}")

    print("\n3. Analyzing neighborhood patterns...")
    analyzer = NeighborhoodAnalyzer()
    analyzer.set_data(sorted_by_urgency)
    neighborhood_patterns = analyzer.analyze_neighborhood_patterns()
    category_col = _column_name(sorted_by_urgency, ("category",))

    category_stats = (
        sorted_by_urgency.groupby(category_col)["days_open"]
        .agg(["mean", "median", "count"])
        .sort_values(by="mean", ascending=False)
    )
    neighborhood_counts = sorted_by_urgency.groupby(neighborhood_col)["days_open"].agg(["count", "mean"]).sort_values(by="mean", ascending=False)

    _print_series(
        "➡️  Neighborhoods with above-average open cases",
        pd.Series(neighborhood_patterns.get("above_avg_neighborhood_counts", {})),
        precision=0
    )
    _print_series("Longest average resolution categories (days)", category_stats["mean"], precision=1)
    _print_series("Neighborhoods by average days open", neighborhood_counts["mean"], precision=1)

    print("\n4. Creating visualizations...")
    visualization = Visualization(sorted_by_urgency)
    save_plot = _prompt_yes_no("Would you like to save the geographic plot?", default=False)
    save_path = None
    if save_plot:
        default_plot = Path.cwd() / "311_cases_map.png"
        if sys.stdin.isatty():
            try:
                entry = input(f"Enter output path [{default_plot}]: ").strip()
            except EOFError:
                entry = ""
        else:
            entry = ""
        save_path = Path(entry).expanduser() if entry else default_plot
    try:
        visualization.plot_cases_on_map(save_path=str(save_path) if save_path else None)
    except Exception as exc:
        print(f"Visualization step skipped: {exc}")

    print("\n5. Analysis Summary")
    print("-" * 40)
    avg_days = neighborhood_patterns.get("avg_days_open")
    if avg_days is not None:
        print(f"Average days open across filtered dataset: {avg_days:.1f}")
    if not category_stats.empty:
        fastest = category_stats.sort_values(by="mean").head(3)["mean"]
        slowest = category_stats["mean"].head(3)
        _print_series("Fastest-resolved categories (days)", fastest, precision=1)
        _print_series("Slowest-resolved categories (days)", slowest, precision=1)
    busiest = sorted_by_urgency[neighborhood_col].value_counts()
    _print_series("Neighborhoods with the most 311 cases", busiest, precision=0)

    print("\n" + "=" * 60)
    print("ANALYSIS COMPLETE!")
    print("=" * 60)


if __name__ == "__main__":
    main()
