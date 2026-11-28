"""Reusable toolkit of functions for calculations, counting, and palindrome checks."""


def calculate_average(numbers):
    """Calculate the arithmetic mean of a sequence of numbers.

    Args:
        numbers: List or sequence of numeric values.

    Returns:
        The average as a float, or 0 if numbers is empty.
    """
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)


def find_max_and_min(numbers):
    """Find the maximum and minimum values in a list using a loop.

    Args:
        numbers: List of numeric values.

    Returns:
        A tuple of (max_value, min_value), or (None, None) if numbers is empty.
    """
    if not numbers:
        return (None, None)

    max_value = numbers[0]
    min_value = numbers[0]

    for num in numbers[1:]:
        if num > max_value:
            max_value = num
        if num < min_value:
            min_value = num

    return (max_value, min_value)


def count_occurrences(items, target):
    """Count how many times target appears in items without using list.count().

    Args:
        items: List of elements to search through.
        target: Value to count in items.

    Returns:
        Integer count of matching elements.
    """
    match_count = 0
    for item in items:
        if item == target:
            match_count += 1
    return match_count


def is_palindrome(text):
    """Check whether text is a palindrome, ignoring case and spaces.

    Args:
        text: Input string to evaluate.

    Returns:
        True if text reads the same forward and backward after normalizing, else False.
    """
    cleaned = "".join(ch.lower() for ch in text if not ch.isspace())
    left = 0
    right = len(cleaned) - 1

    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1

    return True


def create_report(title, scores):
    """Build a formatted summary report string from a list of scores.

    Args:
        title: Title displayed in the report header.
        scores: List of numeric score values.

    Returns:
        A formatted multi-line string containing total count, average, highest, and lowest.
    """
    avg = calculate_average(scores)
    highest, lowest = find_max_and_min(scores)
    total = len(scores)
    formatted_avg = f"{avg:.2f}" if scores else f"{avg}"

    lines = [
        "=" * 36,
        f"Report: {title}",
        "=" * 36,
        f"Total Scores: {total}",
        f"Average:      {formatted_avg}",
        f"Highest:      {highest}",
        f"Lowest:       {lowest}",
        "=" * 36,
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    test_scores = [85, 92, 78, 95, 88, 70, 93]

    # Required baseline tests
    print(f"Average: {calculate_average(test_scores)}")
    print(f"Max/Min: {find_max_and_min(test_scores)}")
    print(f"Count of 85: {count_occurrences(test_scores, 85)}")
    print(f"'racecar' palindrome: {is_palindrome('racecar')}")
    print(f"'hello' palindrome: {is_palindrome('hello')}")
    print()
    print(create_report("Class Scores", test_scores))

    # Edge case tests
    print("\n--- Edge Case Tests ---")
    empty_list = []
    print(f"Empty list average: {calculate_average(empty_list)}")
    print(f"Empty list max/min: {find_max_and_min(empty_list)}")
    print(f"Empty list report:\n{create_report('Empty Class', empty_list)}")

    repeated_items = [5, 10, 5, 20, 5, 30]
    print(f"Count of 5 (multiple): {count_occurrences(repeated_items, 5)}")
    print(f"Count of 99 (zero): {count_occurrences(repeated_items, 99)}")

    print(f"Phrase palindrome: {is_palindrome('A man a plan a canal Panama')}")
    print(f"Single char palindrome: {is_palindrome('x')}")
    print(f"Empty string palindrome: {is_palindrome('')}")
