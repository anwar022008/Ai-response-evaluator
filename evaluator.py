"""Scoring and comparison logic for the AI Response Evaluator."""

CRITERIA = [
    "Accuracy",
    "Relevance",
    "Completeness",
    "Clarity",
    "Instruction Following",
]
MAX_SCORE_PER_CRITERION = 5
MAX_TOTAL_SCORE = len(CRITERIA) * MAX_SCORE_PER_CRITERION


def calculate_total(scores: dict) -> int:
    """Return the sum of the five criterion scores after validating them."""
    missing = [criterion for criterion in CRITERIA if criterion not in scores]
    if missing:
        raise ValueError(f"Missing scores for: {', '.join(missing)}")

    total = 0
    for criterion in CRITERIA:
        value = scores[criterion]
        if not isinstance(value, int) or isinstance(value, bool):
            raise ValueError(f"{criterion} score must be an integer.")
        if not 1 <= value <= MAX_SCORE_PER_CRITERION:
            raise ValueError(f"{criterion} score must be between 1 and 5.")
        total += value
    return total


def compare_responses(scores_a: dict, scores_b: dict) -> dict:
    """Compare two responses and return totals, winner and score difference."""
    total_a = calculate_total(scores_a)
    total_b = calculate_total(scores_b)

    if total_a > total_b:
        winner = "Response A"
    elif total_b > total_a:
        winner = "Response B"
    else:
        winner = "Tie"

    return {
        "total_a": total_a,
        "total_b": total_b,
        "winner": winner,
        "difference": abs(total_a - total_b),
        "max_score": MAX_TOTAL_SCORE,
    }
