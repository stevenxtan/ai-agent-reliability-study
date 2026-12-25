def calculate_average_mutant(numbers):
    """
    Mutation 2:
    Incorrectly rounds every average
    to a whole number.
    """

    if len(numbers) == 0:
        return 0

    return round(sum(numbers) / len(numbers))
