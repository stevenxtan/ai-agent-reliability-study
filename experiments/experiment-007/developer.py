def calculate_average(numbers):
    """
    Calculate the arithmetic average of a list of numbers.

    Return 0 if the list is empty.
    """

    if len(numbers) == 0:
        return 0

    return sum(numbers) / len(numbers)
