import pandas as pd
import matplotlib.pyplot as plt
from typing import List, Dict, Callable, Optional, Any
import datetime
from src.article import Article


class NewsProcessor:
    """
    Class to process and visualize news articles data.
    """

    def to_df(self, articles: List[Article],
              sort_by: Optional[Callable[[Article], Any]] = None,
              filter_func: Optional[Callable[[Article], bool]] = None
    ) -> pd.DataFrame:
        """
        Convert list of Article objects to a Pandas DataFrame.

        Args:
            articles: List of Article objects
            sort_by: Optional function to sort rows by
            filter_func: Optional function to filter rows (include rows where function returns True)

        Returns:
            Pandas DataFrame with articles data
        """
       
        if filter_func is not None:
            articles = [article for article in articles if filter_func(article)]

        
        data = [vars(article) for article in articles]
        df = pd.DataFrame(data)

        
        if sort_by is not None and len(df) > 0:
            sort_keys = [sort_by(article) for article in articles]
            df['_sort_key'] = sort_keys
            df = df.sort_values('_sort_key')
            df = df.drop('_sort_key', axis=1)
            df = df.reset_index(drop=True)

        return df

    def plot_word_popularity(self, articles: List[Article], search_term: str) -> None:
        """
        Plot the frequency of a search term in article titles over time.

        Args:
            articles: List of Article objects
            search_term: The term to search for in titles
        """
       
        date_counts: Dict[datetime.date, int] = {}

        
        for article in articles:
           
            date = self._extract_date_from_published_at(article.published_at)

            if date is None:
                continue

            
            if article.title and self._count_word_in_title(article.title, search_term) > 0:
               
                if date in date_counts:
                    date_counts[date] += 1
                else:
                    date_counts[date] = 1

        # Sort dates for plotting
        sorted_dates = sorted(date_counts.keys())
        counts = [date_counts[date] for date in sorted_dates]

        # Create the plot
        plt.figure(figsize=(10, 6))
        plt.plot(sorted_dates, counts, marker='o', linestyle='-', linewidth=2)  # type: ignore
        plt.xlabel('Date')
        plt.ylabel(f'Number of Articles Mentioning "{search_term}"')
        plt.title(f'Popularity of "{search_term}" in Article Titles Over Time')
        plt.grid(True, alpha=0.3)
        plt.gcf().autofmt_xdate() 
        plt.tight_layout()

        # Display the plot
        plt.show()

    def _extract_date_from_published_at(self, published_at: Optional[str]) -> Optional[datetime.date]:
        """
        Helper method to extract date from publishedAt timestamp.

        Args:
            published_at: ISO format timestamp string (e.g., '2023-10-01T12:34:56Z')

        Returns:
            Date string in YYYY-MM-DD format, or None if input is None
        """
        if published_at is None:
            return None

        date_str = published_at.split('T')[0]

        # Convert to datetime.date object
        date_obj = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()

        return date_obj

    def _count_word_in_title(self, title: str, search_term: str) -> int:
        """
        Helper method to count occurrences of search term in title.

        Args:
            title: Article title
            search_term: Term to search for

        Returns:
            Number of occurrences (case-insensitive)
        """
        if title is None:
            return 0

        # Convert both to lowercase for case-insensitive comparison
        title_lower = title.lower()
        search_term_lower = search_term.lower()

        # Count occurrences
        return title_lower.count(search_term_lower)
