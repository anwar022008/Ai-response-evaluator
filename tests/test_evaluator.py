import unittest

from evaluator import CRITERIA, calculate_total, compare_responses


class EvaluatorTests(unittest.TestCase):
    def setUp(self):
        self.scores_a = {
            "Accuracy": 3,
            "Relevance": 4,
            "Completeness": 2,
            "Clarity": 4,
            "Instruction Following": 3,
        }
        self.scores_b = {
            "Accuracy": 5,
            "Relevance": 5,
            "Completeness": 5,
            "Clarity": 4,
            "Instruction Following": 5,
        }

    def test_calculate_total(self):
        self.assertEqual(calculate_total(self.scores_a), 16)
        self.assertEqual(calculate_total(self.scores_b), 24)

    def test_response_b_wins(self):
        result = compare_responses(self.scores_a, self.scores_b)
        self.assertEqual(result["winner"], "Response B")
        self.assertEqual(result["difference"], 8)

    def test_tie(self):
        result = compare_responses(self.scores_a, self.scores_a)
        self.assertEqual(result["winner"], "Tie")

    def test_missing_criterion_is_rejected(self):
        incomplete = dict(self.scores_a)
        incomplete.pop(CRITERIA[0])
        with self.assertRaises(ValueError):
            calculate_total(incomplete)

    def test_out_of_range_score_is_rejected(self):
        invalid = dict(self.scores_a)
        invalid["Accuracy"] = 6
        with self.assertRaises(ValueError):
            calculate_total(invalid)


if __name__ == "__main__":
    unittest.main()
