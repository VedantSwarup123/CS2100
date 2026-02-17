"""
Example usage of the News API classes.

Before running this code:
1. Get your API key from https://newsapi.org/register
2. Make sure to not push it to Github!
"""

from datetime import datetime, timedelta
# To allow imports from src
from src.search_news import SearchNews
from src.news_processor import NewsProcessor
import sys
import os
base_dir = os.path.dirname(__file__)
file_path = os.path.join(base_dir, 'key.txt')


def main() -> None:
    # Initialize the news searcher
    # Make sure you have your API key in 'api_key.txt'
    searcher = SearchNews(file_path)

    # Initialize the processor
    processor = NewsProcessor()

    # Example 1: Get top headlines
    print("Getting top headlines...")
    headlines = searcher.get_top_headlines()
    print(f"Found {len(headlines)} headlines")

    # Example 2: Convert to DataFrame
    print("\nConverting to DataFrame...")
    df = processor.to_df(headlines)
    print(df.head())

    # Example 3: Filter articles (only articles with authors)
    print("\nFiltering articles with authors...")
    df_with_authors = processor.to_df(
        headlines,
        filter_func=lambda article: article.author is not None
    )
    print(f"Articles with authors: {len(df_with_authors)}")

    # Example 4: Sort by publication date
    print("\nSorting by publication date...")
    df_sorted = processor.to_df(
        headlines,
        sort_by=lambda article: article.published_at
    )
    print("Sorted DataFrame created")
    print(df_sorted.head())

    # Example 5: Search everything for AI articles over the past week
    print("\nSearching for 'AI' articles from the past week...")
    week_ago = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")
    ai_articles = searcher.get_everything(week_ago, None, 'en', "AI")
    print(f"Found {len(ai_articles)} articles about 'AI'")

    # Example 6: Plot word popularity
    print("\nPlotting word popularity for 'AI' over time...")
    if ai_articles:
        processor.plot_word_popularity(ai_articles, "AI")
    else:
        print("No articles found to plot")


if __name__ == "__main__":
    main()