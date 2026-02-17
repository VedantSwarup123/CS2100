"""Tests for the Fingerprint class."""
import sys
import unittest

from src.fingerprint import Fingerprint

sys.path.append(".")


class TestFingerprintInit(unittest.TestCase):
    """Test cases for Fingerprint initialization."""

    def test_init_stores_data_copy(self) -> None:
        """Test that initialization stores data correctly."""
        data = [['M', ' ', 'M'], [' ', 'M', ' ']]
        fp = Fingerprint(data, "Test", 2020, 2, 3)
        expected_image = "M M\n M "
        self.assertEqual(fp.image, expected_image)
        # Verify it's a string
        self.assertIsInstance(fp.image, str)

    def test_init_stores_metadata(self) -> None:
        """Test that initialization stores metadata correctly."""
        data = [['M', ' '], [' ', 'M']]
        fp = Fingerprint(data, "Alice", 2021, 2, 2)
        self.assertEqual(fp.name, "Alice")
        self.assertEqual(fp.year, 2021)
        self.assertEqual(fp.rows, 2)
        self.assertEqual(fp.cols, 2)


class TestFingerprintProperties(unittest.TestCase):
    """Test cases for Fingerprint properties."""

    def test_image_property(self) -> None:
        """Test the image property."""
        data = [['M', 'M'], ['M', 'M']]
        fp = Fingerprint(data, "Test", 2020, 2, 2)
        expected_image = "MM\nMM"
        self.assertEqual(fp.image, expected_image)

    def test_name_property(self) -> None:
        """Test the name property."""
        data = [['M']]
        fp = Fingerprint(data, "Bob", 2020, 1, 1)
        self.assertEqual(fp.name, "Bob")

    def test_year_property(self) -> None:
        """Test the year property."""
        data = [['M']]
        fp = Fingerprint(data, "Test", 2025, 1, 1)
        self.assertEqual(fp.year, 2025)

    def test_rows_property(self) -> None:
        """Test the rows property."""
        data = [['M', 'M'], ['M', 'M'], ['M', 'M']]
        fp = Fingerprint(data, "Test", 2020, 3, 2)
        self.assertEqual(fp.rows, 3)

    def test_cols_property(self) -> None:
        """Test the cols property."""
        data = [['M', 'M', 'M', 'M']]
        fp = Fingerprint(data, "Test", 2020, 1, 4)
        self.assertEqual(fp.cols, 4)


class TestFingerprintStr(unittest.TestCase):
    """Test cases for Fingerprint __str__ method."""

    def test_str_format(self) -> None:
        """Test the __str__ format."""
        data = [['M']]
        fp = Fingerprint(data, "Mini", 2025, 1, 1)
        self.assertEqual(str(fp), "Fingerprint for: Mini. Year recorded: 2025")

    def test_str_different_name_year(self) -> None:
        """Test __str__ with different name and year."""
        data = [['M']]
        fp = Fingerprint(data, "Student1", 2003, 1, 1)
        self.assertEqual(str(fp), "Fingerprint for: Student1. Year recorded: 2003")


class TestFingerprintEquality(unittest.TestCase):
    """Test cases for Fingerprint equality comparison."""

    def test_eq_not_fingerprint(self) -> None:
        """Test equality with non-Fingerprint objects."""
        data = [['M', 'M']]
        fp = Fingerprint(data, "Test", 2020, 1, 2)
        self.assertFalse(fp == "not a fingerprint")
        self.assertFalse(fp == 123)
        self.assertFalse(fp is None)

    def test_eq_different_dimensions(self) -> None:
        """Test equality with different dimensions."""
        data1 = [['M', 'M']]
        data2 = [['M'], ['M']]
        fp1 = Fingerprint(data1, "Test", 2020, 1, 2)
        fp2 = Fingerprint(data2, "Test", 2020, 2, 1)
        self.assertFalse(fp1 == fp2)

    def test_eq_identical_fingerprints(self) -> None:
        """Test equality with identical fingerprints."""
        data = [['M', ' ', 'M'], [' ', 'M', ' ']]
        fp1 = Fingerprint(data, "Test1", 2020, 2, 3)
        fp2 = Fingerprint(data, "Test2", 2021, 2, 3)
        Fingerprint.match_threshold = 0.9
        self.assertTrue(fp1 == fp2)

    def test_eq_completely_different(self) -> None:
        """Test equality with completely different fingerprints."""
        data1 = [['M', 'M', 'M'], ['M', 'M', 'M']]
        data2 = [[' ', ' ', ' '], [' ', ' ', ' ']]
        fp1 = Fingerprint(data1, "Test", 2020, 2, 3)
        fp2 = Fingerprint(data2, "Test", 2020, 2, 3)
        Fingerprint.match_threshold = 0.9
        self.assertFalse(fp1 == fp2)

    def test_eq_with_threshold(self) -> None:
        """Test equality with different thresholds."""
        data1 = [['M', 'M', 'M', 'M', 'M']]
        data2 = [['M', 'M', 'M', 'M', ' ']]
        fp1 = Fingerprint(data1, "Test", 2020, 1, 5)
        fp2 = Fingerprint(data2, "Test", 2020, 1, 5)

        Fingerprint.match_threshold = 0.9
        self.assertFalse(fp1 == fp2)

        Fingerprint.match_threshold = 0.8
        self.assertTrue(fp1 == fp2)


class TestFingerprintFromFile(unittest.TestCase):
    """Test cases for Fingerprint.from_file method."""

    def test_from_file_original(self) -> None:
        """Test loading from Original.txt file."""
        fp = Fingerprint.from_file("data/Original.txt")
        self.assertEqual(fp.name, "Student1")
        self.assertEqual(fp.year, 2003)
        self.assertEqual(fp.rows, 65)
        self.assertEqual(fp.cols, 80)
        # Image is now a string with newlines
        lines = fp.image.split('\n')
        self.assertEqual(len(lines), 65)
        self.assertEqual(len(lines[0]), 80)

    def test_from_file_user1(self) -> None:
        """Test loading from User1.txt file."""
        fp = Fingerprint.from_file("data/User1.txt")
        self.assertIsInstance(fp, Fingerprint)
        lines = fp.image.split('\n')
        self.assertEqual(fp.rows, len(lines))
        if lines:
            self.assertEqual(fp.cols, len(lines[0]))

    def test_from_file_variation(self) -> None:
        """Test loading from variation1.txt file."""
        fp = Fingerprint.from_file("data/variation1.txt")
        self.assertIsInstance(fp, Fingerprint)
        lines = fp.image.split('\n')
        self.assertEqual(fp.rows, len(lines))


class TestFingerprintMatchThreshold(unittest.TestCase):
    """Test cases for match_threshold class variable."""

    def test_class_variable_exists(self) -> None:
        """Test that match_threshold class variable exists."""
        self.assertTrue(hasattr(Fingerprint, 'match_threshold'))

    def test_default_threshold(self) -> None:
        """Test the default threshold value."""
        self.assertEqual(Fingerprint.match_threshold, 0.9)

    def test_threshold_modification(self) -> None:
        """Test modifying the threshold value."""
        original_threshold = Fingerprint.match_threshold
        Fingerprint.match_threshold = 0.85
        self.assertEqual(Fingerprint.match_threshold, 0.85)
        Fingerprint.match_threshold = original_threshold


class TestFingerprintIntegration(unittest.TestCase):
    """Integration tests with real fingerprint files."""

    def test_original_vs_variations(self) -> None:
        """Test comparing original with variation."""
        original = Fingerprint.from_file("data/Original.txt")
        variation1 = Fingerprint.from_file("data/variation1.txt")

        Fingerprint.match_threshold = 0.9
        self.assertTrue(original == variation1)

    def test_original_vs_different_user(self) -> None:
        """Test comparing original with different user."""
        original = Fingerprint.from_file("data/Original.txt")
        user1 = Fingerprint.from_file("data/User1.txt")

        Fingerprint.match_threshold = 0.9
        self.assertFalse(original == user1)


if __name__ == '__main__':
    unittest.main()
