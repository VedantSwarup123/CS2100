import unittest
import sys

sys.path.append(".")
from src.wikipedia_page import WikipediaPage


class TestWikipediaPage(unittest.TestCase):
    
    def test_init_valid_page(self) -> None:
        page = WikipediaPage("Python_(programming_language)")
        self.assertEqual(page.keyword, "Python_(programming_language)")
        self.assertIsInstance(page.text, str)
        self.assertGreater(len(page.text), 0)
        self.assertIsInstance(page.links, list)
        self.assertGreater(len(page.links), 0)
        self.assertEqual(page.links, sorted(page.links))
    
    def test_init_invalid_page(self) -> None:
        with self.assertRaises(ValueError):
            WikipediaPage("ThisPageDefinitelyDoesNotExist12345XYZ")
    
    def test_equality(self) -> None:
        page1 = WikipediaPage("Cat")
        page2 = WikipediaPage("Cat")
        page3 = WikipediaPage("Dog")
        
        self.assertEqual(page1, page2)
        self.assertNotEqual(page1, page3)
    
    def test_hash(self) -> None:
        page1 = WikipediaPage("Cat")
        page2 = WikipediaPage("Cat")
        page3 = WikipediaPage("Dog")
        
        self.assertEqual(hash(page1), hash(page2))
        self.assertNotEqual(hash(page1), hash(page3))
        
        page_set = {page1, page2, page3}
        self.assertEqual(len(page_set), 2)
    
    def test_repr(self) -> None:
        page = WikipediaPage("Cat")
        self.assertEqual(repr(page), "Cat")
    
    def test_str_with_target_word(self) -> None:
        WikipediaPage.target_word = "cat"
        page = WikipediaPage("Cat")
        result = str(page)
        self.assertIn("Cat", result)
        self.assertIn("instances", result)
        self.assertIn("cat", result)
    
    def test_comparison_operators(self) -> None:
        WikipediaPage.target_word = "the"
        page1 = WikipediaPage("Cat")
        page2 = WikipediaPage("Dog")
        
        count1 = page1.text.lower().count("the")
        count2 = page2.text.lower().count("the")
        
        if count1 < count2:
            self.assertLess(page1, page2)
            self.assertLessEqual(page1, page2)
            self.assertGreater(page2, page1)
            self.assertGreaterEqual(page2, page1)
        elif count1 > count2:
            self.assertGreater(page1, page2)
            self.assertGreaterEqual(page1, page2)
            self.assertLess(page2, page1)
            self.assertLessEqual(page2, page1)
        else:
            self.assertLessEqual(page1, page2)
            self.assertGreaterEqual(page1, page2)
    
    def test_links_are_unique(self) -> None:
        page = WikipediaPage("Cat")
        self.assertEqual(len(page.links), len(set(page.links)))
    
    def test_links_are_sorted(self) -> None:
        page = WikipediaPage("Cat")
        self.assertEqual(page.links, sorted(page.links))
    
    def test_children_attribute(self) -> None:
        page = WikipediaPage("Cat")
        self.assertIsInstance(page.children, list)
        self.assertEqual(len(page.children), 0)
    
    def test_target_word_class_attribute(self) -> None:
        original_target = WikipediaPage.target_word
        WikipediaPage.target_word = "test"
        self.assertEqual(WikipediaPage.target_word, "test")
        WikipediaPage.target_word = original_target


if __name__ == "__main__":
    unittest.main()
