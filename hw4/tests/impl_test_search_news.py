import os
import tempfile
import unittest

from src.search_news import SearchNews


class TestSearchNews(unittest.TestCase):
    def test_init_reads_api_key_from_file(self) -> None:
        tmp_path = ""
        try:
            with tempfile.NamedTemporaryFile("w", delete=False) as tmp:
                tmp.write("secret-key")
                tmp_path = tmp.name

            search_news = SearchNews(tmp_path)

            self.assertEqual(search_news.api_key, "secret-key")
        finally:
            if tmp_path and os.path.exists(tmp_path):
                os.unlink(tmp_path)

    def test_init_raises_error_for_empty_file(self) -> None:
        tmp_path = ""
        try:
            with tempfile.NamedTemporaryFile("w", delete=False) as tmp:
                tmp_path = tmp.name

            with self.assertRaises(ValueError) as context:
                SearchNews(tmp_path)

            self.assertEqual(str(context.exception), "API key file was empty.")
        finally:
            if tmp_path and os.path.exists(tmp_path):
                os.unlink(tmp_path)
