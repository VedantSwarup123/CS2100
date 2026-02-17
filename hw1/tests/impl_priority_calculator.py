"""
Unit tests for the HousingPriorityCalculator class.
"""

import unittest
from src.priority_calculator import HousingPriorityCalculator


class TestHousingPriorityCalculator(unittest.TestCase):
    """Unit tests for the HousingPriorityCalculator class."""

    def setUp(self) -> None:
        """Set up test fixtures before each test method."""
        self.priority_calculator = HousingPriorityCalculator()

    def test_points_for_class_year_freshman(self) -> None:
        """Test points_for_class_year for freshman (year 1)."""
        expected_points = 10  # per Summary.md
        result = self.priority_calculator.points_for_class_year(1)
        self.assertEqual(result, expected_points)

    def test_points_for_class_year_sophomore(self) -> None:
        """Test points_for_class_year for sophomore (year 2)."""
        expected_points = 25
        result = self.priority_calculator.points_for_class_year(2)
        self.assertEqual(result, expected_points)

    def test_points_for_class_year_junior(self) -> None:
        """Test points_for_class_year for junior (year 3)."""
        expected_points = 40
        result = self.priority_calculator.points_for_class_year(3)
        self.assertEqual(result, expected_points)

    def test_points_for_class_year_senior(self) -> None:
        """Test points_for_class_year for senior (year 4)."""
        expected_points = 70
        result = self.priority_calculator.points_for_class_year(4)
        self.assertEqual(result, expected_points)

    def test_points_for_graduation_true(self) -> None:
        """Test points_for_graduation when graduating."""
        expected_points = 30
        result = self.priority_calculator.points_for_graduation(True)
        self.assertEqual(result, expected_points)

    def test_points_for_graduation_false(self) -> None:
        """Test points_for_graduation when not graduating."""
        expected_points = 0
        result = self.priority_calculator.points_for_graduation(False)
        self.assertEqual(result, expected_points)

    def test_points_for_credits_zero(self) -> None:
        """Test points_for_credits with 0 credits."""
        result = self.priority_calculator.points_for_credits(0)
        self.assertEqual(result, 0)

    def test_points_for_credits_low(self) -> None:
        """Test points_for_credits with low credit count (e.g., 7)."""
        result = self.priority_calculator.points_for_credits(7)
        self.assertEqual(result, 7)

    def test_points_for_credits_medium(self) -> None:
        """Test points_for_credits with medium credit count (e.g., 15)."""
        result = self.priority_calculator.points_for_credits(15)
        self.assertEqual(result, 15)

    def test_points_for_credits_high(self) -> None:
        """Test points_for_credits with high credit count (e.g., 30)."""
        result = self.priority_calculator.points_for_credits(30)
        self.assertEqual(result, 30)

    def test_points_for_additional_questions_all_true(self) -> None:
        """Test points_for_additional_questions with all True responses."""
        responses = {'older_than_23': True, 'honors': True}
        # older_than_23 (+10) + honors (+15) = 25
        expected_points = 25
        result = self.priority_calculator.points_for_additional_questions(responses)
        self.assertEqual(result, expected_points)

    def test_points_for_additional_questions_all_false(self) -> None:
        """Test points_for_additional_questions with all False responses."""
        responses = {'older_than_23': False, 'honors': False}
        expected_points = 0
        result = self.priority_calculator.points_for_additional_questions(responses)
        self.assertEqual(result, expected_points)

    def test_points_for_additional_questions_mixed(self) -> None:
        """Test points_for_additional_questions with mixed responses."""
        responses = {'older_than_23': True, 'honors': False}
        # older_than_23 True (+10), honors False (+0) = 10
        expected_points = 10
        result = self.priority_calculator.points_for_additional_questions(responses)
        self.assertEqual(result, expected_points)

    def test_calculate_total_score_freshman_scenario(self) -> None:
        """Test calculate_total_score for a freshman scenario."""
        # year=1 (10), is_graduating=False (+0), credits=8 (+8),
        # additional={'older_than_23': False, 'honors': True} (+15)
        # total = 10 + 0 + 8 + 15 = 33
        expected_total = 33
        result = self.priority_calculator.calculate_total_score(
            year=1,
            is_graduating=False,
            num_credits=8,
            additional_responses={'older_than_23': False, 'honors': True},
        )
        self.assertEqual(result, expected_total)

    def test_calculate_total_score_senior_graduating_scenario(self) -> None:
        """Test calculate_total_score for a graduating senior scenario."""
        # year=4 (70), is_graduating=True (+30), credits=16 (+16),
        # additional={'older_than_23': True, 'honors': True} (+25)
        # total = 70 + 30 + 16 + 25 = 141
        expected_total = 141
        result = self.priority_calculator.calculate_total_score(
            year=4,
            is_graduating=True,
            num_credits=16,
            additional_responses={'older_than_23': True, 'honors': True},
        )
        self.assertEqual(result, expected_total)

    def test_calculate_total_score_senior_non_graduating_scenario(self) -> None:
        """Test calculate_total_score for a non-graduating senior scenario."""
        # year=4 (70), is_graduating=False (+0), credits=20 (+20),
        # additional={'older_than_23': False, 'honors': False} (+0)
        # total = 70 + 0 + 20 + 0 = 90
        expected_total = 90
        result = self.priority_calculator.calculate_total_score(
            year=4,
            is_graduating=False,
            num_credits=20,
            additional_responses={'older_than_23': False, 'honors': False},
        )
        self.assertEqual(result, expected_total)

    def test_calculate_total_score_edge_cases(self) -> None:
        """Test calculate_total_score with edge cases."""
        # Edge case 1: zero credits, all extras False, sophomore
        # year=2 (25) + grad False (0) + credits 0 (0) + extras 0 (0) = 25
        r1 = self.priority_calculator.calculate_total_score(
            year=2,
            is_graduating=False,
            num_credits=0,
            additional_responses={'older_than_23': False, 'honors': False},
        )
        self.assertEqual(r1, 25)

        # Edge case 2: very large credits, extras mixed, junior
        # year=3 (40) + grad False (0) + credits 200 (200) + older_than_23 True (10) + honors False (0)
        # total = 40 + 0 + 200 + 10 = 250
        r2 = self.priority_calculator.calculate_total_score(
            year=3,
            is_graduating=False,
            num_credits=200,
            additional_responses={'older_than_23': True, 'honors': False},
        )
        self.assertEqual(r2, 250)
