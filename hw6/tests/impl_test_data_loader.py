import unittest
import sys
import os
import tempfile

sys.path.append(".")
from src.data_loader import DataLoader


class TestDataLoader(unittest.TestCase):

    def test_load_dictionary_basic_structure(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
5.0,W,great teacher
1.0,M,bad class"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertIsInstance(result, dict)
            self.assertIn('great', result)
            self.assertIn('teacher', result)
            self.assertIn('bad', result)
            self.assertIn('class', result)
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_gender_structure(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
5.0,W,great teacher
1.0,M,bad class"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertIn('W', result['great'])
            self.assertIn('M', result['great'])
            self.assertIsInstance(result['great']['W'], list)
            self.assertIsInstance(result['great']['M'], list)
            self.assertEqual(len(result['great']['W']), 3)
            self.assertEqual(len(result['great']['M']), 3)
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_high_reviews(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
5.0,W,excellent
4.0,M,excellent"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertEqual(result['excellent']['W'], [0, 0, 1])
            self.assertEqual(result['excellent']['M'], [0, 0, 1])
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_medium_reviews(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
3.0,W,okay
2.5,M,okay
3.5,W,okay"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertEqual(result['okay']['W'], [0, 2, 0])
            self.assertEqual(result['okay']['M'], [0, 1, 0])
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_low_reviews(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
1.0,W,terrible
2.0,M,terrible
2.4,W,terrible"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertEqual(result['terrible']['W'], [2, 0, 0])
            self.assertEqual(result['terrible']['M'], [1, 0, 0])
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_case_insensitive(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
5.0,W,Great GREAT great"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertIn('great', result)
            self.assertNotIn('Great', result)
            self.assertNotIn('GREAT', result)
            self.assertEqual(result['great']['W'], [0, 0, 3])
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_multiple_words_same_review(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
5.0,W,great teacher very helpful"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertEqual(result['great']['W'], [0, 0, 1])
            self.assertEqual(result['teacher']['W'], [0, 0, 1])
            self.assertEqual(result['very']['W'], [0, 0, 1])
            self.assertEqual(result['helpful']['W'], [0, 0, 1])
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_word_count_accumulation(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
5.0,W,good
4.5,W,good
4.0,M,good"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertEqual(result['good']['W'], [0, 0, 2])
            self.assertEqual(result['good']['M'], [0, 0, 1])
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_comma_in_comment(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
5.0,W,great teacher, very helpful, amazing class"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertIn('great', result)
            self.assertIn('teacher,', result)
            self.assertIn('helpful,', result)
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_empty_after_header(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertEqual(result, {})
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_missing_file(self) -> None:
        with self.assertRaises(FileNotFoundError):
            DataLoader.load_dictionary('nonexistent_file.txt')

    def test_load_dictionary_malformed_line(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
5.0,W,good teacher
invalid line
4.0,M,nice class"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertIn('good', result)
            self.assertIn('nice', result)
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_boundary_rating_2_5(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
2.5,W,boundary"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertEqual(result['boundary']['W'], [0, 1, 0])
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_boundary_rating_3_5(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
3.5,W,boundary"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertEqual(result['boundary']['W'], [0, 1, 0])
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_small_sample(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
5.0,W,great teacher
3.0,W,okay teacher
1.0,W,bad teacher
5.0,M,great professor
3.0,M,okay professor
1.0,M,bad professor"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertEqual(result['teacher']['W'], [1, 1, 1])
            self.assertEqual(result['teacher']['M'], [0, 0, 0])
            self.assertEqual(result['professor']['W'], [0, 0, 0])
            self.assertEqual(result['professor']['M'], [1, 1, 1])
            self.assertEqual(result['great']['W'], [0, 0, 1])
            self.assertEqual(result['great']['M'], [0, 0, 1])
            self.assertEqual(result['okay']['W'], [0, 1, 0])
            self.assertEqual(result['okay']['M'], [0, 1, 0])
            self.assertEqual(result['bad']['W'], [1, 0, 0])
            self.assertEqual(result['bad']['M'], [1, 0, 0])
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_empty_comment(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
5.0,W,
4.0,M,good"""

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertIn('good', result)
            self.assertEqual(result['good']['M'], [0, 0, 1])
        finally:
            os.unlink(temp_file)

    def test_load_dictionary_whitespace_handling(self) -> None:
        test_data = """Rating,Professor Gender,Comment Text
5.0,W,  great   teacher  """

        with tempfile.NamedTemporaryFile(mode='w', delete=False, suffix='.txt') as f:
            f.write(test_data)
            temp_file = f.name

        try:
            result = DataLoader.load_dictionary(temp_file)

            self.assertIn('great', result)
            self.assertIn('teacher', result)
            self.assertEqual(result['great']['W'], [0, 0, 1])
            self.assertEqual(result['teacher']['W'], [0, 0, 1])
        finally:
            os.unlink(temp_file)
