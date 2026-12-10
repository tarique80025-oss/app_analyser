
import unittest

from performance_analyzer.validator import (
    validate_score,
    compute_grade
)

from performance_analyzer.metrics import analyze_class


class TestPerformanceAnalyser(unittest.TestCase):

    def test_valid_score(self):
        self.assertEqual(validate_score(92.5), (True, 92.5))

    def test_negative_score(self):
        self.assertEqual(validate_score(-15), (False, 0.0))

    def test_invalid_text(self):
        self.assertEqual(validate_score("absent"), (False, 0.0))

    def test_grade(self):
        self.assertEqual(compute_grade(92.5), ("O", 10))

    def test_class_average(self):
        records = [
            {"score": 80, "valid": True},
            {"score": 60, "valid": True}
        ]

        self.assertEqual(analyze_class(records), (70.0, 100.0))


if __name__ == "__main__":
    unittest.main()
