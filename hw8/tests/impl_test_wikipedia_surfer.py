from unittest.mock import patch, MagicMock
import unittest
import sys

sys.path.append(".")
from src.main import WikipediaSurfer
from src.wikipedia_page import WikipediaPage


class TestWikipediaSurfer(unittest.TestCase):
    
    @patch("builtins.input", return_value="computer")
    def test_init_valid_page(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        self.assertEqual(surfer.current_page.keyword.lower(), "computer")
        self.assertEqual(surfer.root.keyword.lower(), "computer")
        self.assertEqual(len(surfer.previous_pages), 0)
        self.assertEqual(WikipediaPage.target_word, "cat")
    
    @patch("builtins.input", side_effect=["InvalidPage123XYZ", "Cat"])
    def test_init_retry_on_invalid_page(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("dog")
        self.assertEqual(surfer.current_page.keyword, "Cat")
        self.assertEqual(mock_input.call_count, 2)
    
    @patch("builtins.input", return_value="Cat")
    def test_list_options_no_previous_pages(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        options = surfer.list_options()
        self.assertIn("1: Quit", options)
        self.assertNotIn("2: Go back", options)
        self.assertIn("2:", options)
    
    @patch("builtins.input", return_value="Cat")
    def test_list_options_with_previous_pages(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        surfer.previous_pages.append(WikipediaPage("Dog"))
        options = surfer.list_options()
        self.assertIn("1: Quit", options)
        self.assertIn("2: Go back to the previous page", options)
        self.assertIn("3:", options)
    
    @patch("builtins.input", return_value="Cat")
    def test_list_options_with_max_options(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        surfer.max_options = 20
        options = surfer.list_options()
        lines = options.split("\n")
        self.assertLessEqual(len(lines), 22)
    
    @patch("builtins.input", side_effect=["Cat", "1"])
    def test_get_user_choice_quit(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        choice = surfer.get_user_choice()
        self.assertEqual(choice, 1)
    
    @patch("builtins.input", side_effect=["Cat", "invalid", "abc", "1"])
    def test_get_user_choice_invalid_then_valid(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        choice = surfer.get_user_choice()
        self.assertEqual(choice, 1)
    
    @patch("builtins.input", return_value="Cat")
    def test_update_graph_quit(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        original_page = surfer.current_page
        surfer.update_graph(1)
        self.assertEqual(surfer.current_page, original_page)
    
    @patch("builtins.input", return_value="Cat")
    def test_update_graph_go_back(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        previous_page = WikipediaPage("Dog")
        surfer.previous_pages.append(previous_page)
        surfer.update_graph(2)
        self.assertEqual(surfer.current_page, previous_page)
        self.assertEqual(len(surfer.previous_pages), 0)
    
    @patch("builtins.input", return_value="Cat")
    def test_update_graph_navigate_forward(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        original_page = surfer.current_page
        
        if len(surfer.current_page.links) > 0:
            surfer.update_graph(2)
            self.assertNotEqual(surfer.current_page, original_page)
            self.assertIn(surfer.current_page, original_page.children)
            self.assertIn(original_page, surfer.previous_pages)
    
    @patch("builtins.input", return_value="Cat")
    def test_display_page(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        with patch("builtins.print") as mock_print:
            surfer.display_page()
            mock_print.assert_called_once()
            call_args = str(mock_print.call_args)
            self.assertIn("Cat", call_args)
    
    @patch("builtins.input", return_value="Cat")
    def test_webpages_so_far_single_page(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        pages = surfer.webpages_so_far
        self.assertEqual(len(pages), 1)
        self.assertIn(surfer.root, pages)
    
    @patch("builtins.input", return_value="Cat")
    def test_webpages_so_far_multiple_pages(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        
        if len(surfer.current_page.links) > 0:
            surfer.update_graph(2)
            pages = surfer.webpages_so_far
            self.assertGreaterEqual(len(pages), 2)
    
    @patch("builtins.input", return_value="Cat")
    def test_webpages_so_far_no_duplicates(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        
        if len(surfer.current_page.links) > 0:
            surfer.update_graph(2)
            surfer.update_graph(2)
            
            pages = surfer.webpages_so_far
            keywords = [page.keyword for page in pages]
            self.assertEqual(len(keywords), len(set(keywords)))
    
    @patch("builtins.input", return_value="Cat")
    def test_str_method(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        result = str(surfer)
        self.assertIn("Cat", result)
        self.assertIn("[", result)
        self.assertIn("]", result)
    
    @patch("builtins.input", return_value="Cat")
    def test_repr_method(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        self.assertEqual(repr(surfer), str(surfer))
    
    @patch("builtins.input", side_effect=["Cat", "1"])
    def test_interaction_loop_quit_immediately(self, mock_input: unittest.mock.Mock) -> None:
        surfer = WikipediaSurfer("cat")
        with patch.object(surfer, 'display_page'):
            surfer.interaction_loop()
        self.assertEqual(len(surfer.previous_pages), 0)
    
    @patch("builtins.input", return_value="Cat")
    def test_target_word_updated(self, mock_input: unittest.mock.Mock) -> None:
        original_target = WikipediaPage.target_word
        surfer = WikipediaSurfer("test_word")
        self.assertEqual(WikipediaPage.target_word, "test_word")
        WikipediaPage.target_word = original_target


if __name__ == "__main__":
    unittest.main()
