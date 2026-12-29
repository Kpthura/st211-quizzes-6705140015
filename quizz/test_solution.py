import pytest

from solution import letter_grade


@pytest.mark.parametrize(
    "score, expected",
    [(0, "F"), (59, "F"), (60, "C"), (69, "C"), (70, "B"), (79, "B"), (80, "A"), (100, "A")],
)
def test_grade_thresholds(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("score", [-1, 101])
def test_out_of_range_score_raises_value_error(score):
    with pytest.raises(ValueError, match="0 and 100"):
        letter_grade(score)