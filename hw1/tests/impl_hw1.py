"""
Integration tests for the Housing Priority Calculator.
Tests the main calculate_score function that coordinates both classes.
"""

import unittest
from unittest.mock import patch
from src.question_asker import HousingQuestionAsker
from src.hw1 import calculate_score
class TestHousingPriorityIntegration(unittest.TestCase):
    """Integration tests for the Housing Priority Calculator.

    Instructions on using unittest.mock.patch:

    - Each patch context manager replaces the target function with a mock value.
    - Supply return_value to specify what the mock should return.
    - Since we're now using classes in separate files, we patch the class methods.

    e.g.:

        with patch.object(HousingQuestionAsker, 'ask_class_year', return_value=4):
            with patch.object(HousingQuestionAsker, 'ask_credits_earned', return_value=16):
                # test code here
    """

    def test_calculate_score_senior_graduating(self) -> None:
        """Test calculate_score for a graduating senior."""
        # year=4 (70), grad=True (+30), credits=16 (+16),
        # extras: {'older_than_23': False, 'honors': True} (+15)
        # total = 70 + 30 + 16 + 15 = 131
        with patch.object(HousingQuestionAsker, 'ask_class_year', return_value=4), \
             patch.object(HousingQuestionAsker, 'ask_graduation_status', return_value=True), \
             patch.object(HousingQuestionAsker, 'ask_credits_earned', return_value=16), \
             patch.object(HousingQuestionAsker, 'ask_additional_questions',
                          return_value={'older_than_23': False, 'honors': True}):
            expected = 131
            result = calculate_score()
            self.assertEqual(result, expected)

    def test_calculate_score_freshman(self) -> None:
        """Test calculate_score for a freshman (no graduation question should be asked)."""
        # year=1 (10), credits=8 (+8), extras all False (+0) → total 18
        with patch.object(HousingQuestionAsker, 'ask_class_year', return_value=1), \
             patch.object(HousingQuestionAsker, 'ask_credits_earned', return_value=8), \
             patch.object(HousingQuestionAsker, 'ask_additional_questions',
                          return_value={'older_than_23': False, 'honors': False}):
            expected = 18
            result = calculate_score()
            self.assertEqual(result, expected)

    def test_calculate_score_senior_not_graduating(self) -> None:
        """Test calculate_score for a non-graduating senior."""
        # year=4 (70), grad=False (+0), credits=20 (+20),
        # extras: {'older_than_23': True, 'honors': False} (+10)
        # total = 70 + 0 + 20 + 10 = 100
        with patch.object(HousingQuestionAsker, 'ask_class_year', return_value=4), \
             patch.object(HousingQuestionAsker, 'ask_graduation_status', return_value=False), \
             patch.object(HousingQuestionAsker, 'ask_credits_earned', return_value=20), \
             patch.object(HousingQuestionAsker, 'ask_additional_questions',
                          return_value={'older_than_23': True, 'honors': False}):
            expected = 100
            result = calculate_score()
            self.assertEqual(result, expected)

    def test_calculate_score_junior(self) -> None:
        """Test calculate_score for a junior (no graduation question should be asked)."""
        # year=3 (40), credits=12 (+12),
        # extras: {'older_than_23': True, 'honors': True} (+10 + 15)
        # total = 40 + 12 + 25 = 77
        with patch.object(HousingQuestionAsker, 'ask_class_year', return_value=3), \
             patch.object(HousingQuestionAsker, 'ask_credits_earned', return_value=12), \
             patch.object(HousingQuestionAsker, 'ask_additional_questions',
                          return_value={'older_than_23': True, 'honors': True}):
            expected = 77
            result = calculate_score()
            self.assertEqual(result, expected)