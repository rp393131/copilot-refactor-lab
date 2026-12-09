"""Utility functions for sorting and numeric calculations."""


def bubble_sort(values):
    """Sort a sequence in ascending order using bubble sort.

    Args:
        values (list): The list of values to sort in place.

    Returns:
        list: The same list, sorted in ascending order.
    """

    n = len(values)
    for i in range(n):
        swapped = False
        for j in range(n - i - 1):
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:
            break
    return values


def sum_of_squares(numbers):
    """Calculate the sum of the squares of the given numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number squared.
    """

    return sum(number * number for number in numbers)