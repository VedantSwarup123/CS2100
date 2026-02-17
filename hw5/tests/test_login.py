"""Tests for the Login class."""
import io
import sys
import unittest

from src.fingerprint import Fingerprint
from src.login import Login, MaxTriesExceededError

sys.path.append(".")


class TestMaxTriesExceededError(unittest.TestCase):
    """Test cases for MaxTriesExceededError exception."""

    def test_exception_exists(self) -> None:
        """Test that MaxTriesExceededError is an Exception subclass."""
        self.assertTrue(issubclass(MaxTriesExceededError, Exception))

    def test_can_raise_exception(self) -> None:
        """Test that MaxTriesExceededError can be raised."""
        with self.assertRaises(MaxTriesExceededError):
            raise MaxTriesExceededError()


class TestLoginInit(unittest.TestCase):
    """Test cases for Login initialization."""

    def test_init_with_fingerprint(self) -> None:
        """Test initialization with a fingerprint."""
        data = [['M', 'M'], ['M', 'M']]
        fp = Fingerprint(data, "Test", 2020, 2, 2)
        login = Login(fp, 3)
        self.assertIsInstance(login, Login)

    def test_init_default_max_tries(self) -> None:
        """Test initialization with default max_tries."""
        data = [['M']]
        fp = Fingerprint(data, "Test", 2020, 1, 1)
        login = Login(fp)
        self.assertIsInstance(login, Login)

    def test_init_custom_max_tries(self) -> None:
        """Test initialization with custom max_tries."""
        data = [['M']]
        fp = Fingerprint(data, "Test", 2020, 1, 1)
        login = Login(fp, 5)
        self.assertIsInstance(login, Login)


class TestLoginAuthenticate(unittest.TestCase):
    """Test cases for Login.authenticate method."""

    def test_successful_authentication(self) -> None:
        """Test successful authentication."""
        data = [['M', 'M'], ['M', 'M']]
        original = Fingerprint(data, "Original", 2020, 2, 2)
        test_fp = Fingerprint(data, "Test", 2020, 2, 2)

        login = Login(original, 3)
        result = login.authenticate(test_fp, 0.9)
        self.assertTrue(result)

    def test_failed_authentication(self) -> None:
        """Test failed authentication."""
        data1 = [['M', 'M'], ['M', 'M']]
        data2 = [[' ', ' '], [' ', ' ']]
        original = Fingerprint(data1, "Original", 2020, 2, 2)
        test_fp = Fingerprint(data2, "Test", 2020, 2, 2)

        login = Login(original, 3)
        result = login.authenticate(test_fp, 0.9)
        self.assertFalse(result)

    def test_failed_attempts_reset_on_success(self) -> None:
        """Test that failed attempts reset after successful authentication."""
        data1 = [['M', 'M'], ['M', 'M']]
        data2 = [[' ', ' '], [' ', ' ']]
        original = Fingerprint(data1, "Original", 2020, 2, 2)
        wrong_fp = Fingerprint(data2, "Wrong", 2020, 2, 2)
        correct_fp = Fingerprint(data1, "Correct", 2020, 2, 2)

        login = Login(original, 3)

        login.authenticate(wrong_fp, 0.9)
        login.authenticate(wrong_fp, 0.9)

        result = login.authenticate(correct_fp, 0.9)
        self.assertTrue(result)

        login.authenticate(wrong_fp, 0.9)
        login.authenticate(wrong_fp, 0.9)
        result = login.authenticate(correct_fp, 0.9)
        self.assertTrue(result)

    def test_max_tries_exceeded(self) -> None:
        """Test that MaxTriesExceededError is raised after max tries."""
        data1 = [['M', 'M'], ['M', 'M']]
        data2 = [[' ', ' '], [' ', ' ']]
        original = Fingerprint(data1, "Original", 2020, 2, 2)
        wrong_fp = Fingerprint(data2, "Wrong", 2020, 2, 2)

        login = Login(original, 3)

        login.authenticate(wrong_fp, 0.9)
        login.authenticate(wrong_fp, 0.9)

        with self.assertRaises(MaxTriesExceededError):
            login.authenticate(wrong_fp, 0.9)

    def test_locked_out_after_max_tries(self) -> None:
        """Test that user stays locked out after max tries."""
        data1 = [['M', 'M'], ['M', 'M']]
        data2 = [[' ', ' '], [' ', ' ']]
        original = Fingerprint(data1, "Original", 2020, 2, 2)
        wrong_fp = Fingerprint(data2, "Wrong", 2020, 2, 2)

        login = Login(original, 2)

        login.authenticate(wrong_fp, 0.9)

        with self.assertRaises(MaxTriesExceededError):
            login.authenticate(wrong_fp, 0.9)

        with self.assertRaises(MaxTriesExceededError):
            login.authenticate(original, 0.9)

    def test_match_threshold_parameter(self) -> None:
        """Test authentication with different match thresholds."""
        data1 = [['M', 'M', 'M', 'M', 'M']]
        data2 = [['M', 'M', 'M', 'M', ' ']]
        original = Fingerprint(data1, "Original", 2020, 1, 5)
        test_fp = Fingerprint(data2, "Test", 2020, 1, 5)

        login = Login(original, 3)

        result = login.authenticate(test_fp, 0.9)
        self.assertFalse(result)

        result = login.authenticate(test_fp, 0.8)
        self.assertTrue(result)

    def test_prints_authentication_failed(self) -> None:
        """Test that 'Authentication failed' is printed on failure."""
        data1 = [['M', 'M'], ['M', 'M']]
        data2 = [[' ', ' '], [' ', ' ']]
        original = Fingerprint(data1, "Original", 2020, 2, 2)
        wrong_fp = Fingerprint(data2, "Wrong", 2020, 2, 2)

        login = Login(original, 3)

        captured_output = io.StringIO()
        sys.stdout = captured_output
        login.authenticate(wrong_fp, 0.9)
        sys.stdout = sys.__stdout__

        self.assertIn("Authentication failed", captured_output.getvalue())


class TestLoginIntegration(unittest.TestCase):
    """Integration tests with real fingerprint files."""

    def test_with_real_fingerprints(self) -> None:
        """Test authentication with real fingerprint files."""
        original = Fingerprint.from_file("data/Original.txt")
        variation = Fingerprint.from_file("data/variation1.txt")
        user1 = Fingerprint.from_file("data/User1.txt")

        login = Login(original, 3)

        result = login.authenticate(variation, 0.9)
        self.assertTrue(result)

        result = login.authenticate(user1, 0.9)
        self.assertFalse(result)

    def test_multiple_failed_attempts_with_real_data(self) -> None:
        """Test multiple failed attempts with real data."""
        original = Fingerprint.from_file("data/Original.txt")
        user1 = Fingerprint.from_file("data/User1.txt")
        user2 = Fingerprint.from_file("data/User2.txt")

        login = Login(original, 3)

        login.authenticate(user1, 0.9)
        login.authenticate(user2, 0.9)

        with self.assertRaises(MaxTriesExceededError):
            login.authenticate(user1, 0.9)

    def test_recovery_after_failed_attempts(self) -> None:
        """Test recovery after failed attempts with successful authentication."""
        original = Fingerprint.from_file("data/Original.txt")
        variation = Fingerprint.from_file("data/variation1.txt")
        user1 = Fingerprint.from_file("data/User1.txt")

        login = Login(original, 5)

        login.authenticate(user1, 0.9)
        login.authenticate(user1, 0.9)
        login.authenticate(user1, 0.9)

        result = login.authenticate(variation, 0.9)
        self.assertTrue(result)

        login.authenticate(user1, 0.9)
        login.authenticate(user1, 0.9)
        result = login.authenticate(original, 0.9)
        self.assertTrue(result)


if __name__ == '__main__':
    unittest.main()
