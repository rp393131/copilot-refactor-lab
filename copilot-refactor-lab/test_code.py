import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("values", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 2, 1], [1, 2, 3]),
        ([2, 2, 1, 2], [1, 2, 2, 2]),
        ([0, -3, 5, -1], [-3, -1, 0, 5]),
        ([], []),
        ([42], [42]),
    ],
)
def test_bubble_sort(values, expected):
    original_identity = values

    result = bubble_sort(values)

    assert result == expected
    assert result is original_identity


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([0, 0, 0], 0),
        ([-1, -2, -3], 14),
        ([1.5, 2.5], 8.5),
        ([], 0),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == pytest.approx(expected)


def test_sum_of_squares_accepts_an_iterable():
    numbers = (number for number in range(4))

    assert sum_of_squares(numbers) == 14
