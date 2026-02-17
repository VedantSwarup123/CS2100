
from src.article import Article
import unittest

class TestArticle(unittest.TestCase):
    def test_init_sets_attributes(self) -> None:
        art1 = Article(
            url="https://www.cnn.com/2025/10/22/politics/bessent-sanctions-russia",
            source="CNN",
            author= "Kit Maher, Kaitlan Collins, Jennifer Hansler",
            title="US sanctions Russia’s two largest oil companies and calls on Moscow to agree to immediate ceasefire",
            description= "US pressures Russia with sanctions",
            published_at="2025-10-22",
            content="Example of content")
        self.assertEqual(art1.url, "https://www.cnn.com/2025/10/22/politics/bessent-sanctions-russia")
        self.assertEqual(art1.source,"CNN") 
        self.assertEqual(art1.author, "Kit Maher, Kaitlan Collins, Jennifer Hansler") 
        self.assertEqual (art1.title,"US sanctions Russia’s two largest oil companies and calls on Moscow to agree to immediate ceasefire")
        self.assertEqual (art1.description,"US pressures Russia with sanctions")
        self.assertEqual (art1.published_at,"2025-10-22")
        self.assertEqual (art1.content,"Example of content")
    
    def test_str_returns_expected_format(self) -> None:
        art = Article(
            title="T",
            author="A",
            source="S",
            published_at="2025-10-22"
        )
        expected = "T by A from S on 2025-10-22"
        self.assertEqual(str(art), expected)

    def test_repr_returns_expected_format(self) -> None: 
        art = Article(
            title="T",
            author="A",
            source="S",
            published_at="2025-10-22"
        )
        expected = "Article(title=T, author=A, source=S, publishedAt=2025-10-22)"
        self.assertEqual(repr(art), expected)





       
       
       
