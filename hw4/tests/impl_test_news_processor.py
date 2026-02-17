import unittest
from typing import List

from src.article import Article
from src.news_processor import NewsProcessor


class TestNewsProcessor(unittest.TestCase):
    def setUp(self) -> None:
        self.processor = NewsProcessor()

    def _build_articles(self) -> List[Article]:
        return [
            Article(
                url="https://example.com/1",
                source="SourceA",
                author="AuthorA",
                title="TitleB",
                description="Desc1",
                published_at="2025-01-02",
                content="Content1",
            ),
            Article(
                url="https://example.com/2",
                source="SourceB",
                author="AuthorB",
                title="TitleA",
                description="Desc2",
                published_at="2025-01-01",
                content="Content2",
            ),
        ]

    def test_to_df_converts_articles_to_dataframe(self) -> None:
        articles = self._build_articles()

        df = self.processor.to_df(articles)

        expected_records = [
            {
                "url": "https://example.com/1",
                "source": "SourceA",
                "author": "AuthorA",
                "title": "TitleB",
                "description": "Desc1",
                "published_at": "2025-01-02",
                "content": "Content1",
            },
            {
                "url": "https://example.com/2",
                "source": "SourceB",
                "author": "AuthorB",
                "title": "TitleA",
                "description": "Desc2",
                "published_at": "2025-01-01",
                "content": "Content2",
            },
        ]
        self.assertEqual(df.to_dict(orient="records"), expected_records)

    def test_to_df_applies_filter_and_sort(self) -> None:
        articles = self._build_articles()
        extra_article = Article(
            url="https://example.com/3",
            source="SourceA",
            author="Another Author",
            title="TitleC",
            description="Desc3",
            published_at="2025-01-03",
            content="Content3",
        )
        articles.append(extra_article)

        df = self.processor.to_df(
            articles,
            sort_by=lambda article: article.title,
            filter_func=lambda article: article.source == "SourceA",
        )

        self.assertEqual(len(df), 2)
        self.assertEqual(df.index.tolist(), [0, 1])
        self.assertEqual(df["title"].tolist(), ["TitleB", "TitleC"])
