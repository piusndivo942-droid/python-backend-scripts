"""
Data Structures & Algorithms
Clean implementations of fundamental search, string manipulation, and hash-map
frequency problems with explicit time and space complexity documentation.
"""


def binary_search(sorted_nums: list[int], target: int) -> int:
    """
    Returns the index of target in a sorted list, or -1 if not found.
    Time Complexity: O(log n) | Space Complexity: O(1)
    """
    left, right = 0, len(sorted_nums) - 1

    while left <= right:
        mid = left + (right - left) // 2
        if sorted_nums[mid] == target:
            return mid
        elif sorted_nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1

    return -1


def is_palindrome(text: str) -> bool:
    """
    Checks if a string reads the same forward and backward using two pointers,
    ignoring case and non-alphanumeric characters.
    Time Complexity: O(n) | Space Complexity: O(1)
    """
    left, right = 0, len(text) - 1

    while left < right:
        while left < right and not text[left].isalnum():
            left += 1
        while left < right and not text[right].isalnum():
            right -= 1

        if text[left].lower() != text[right].lower():
            return False

        left += 1
        right -= 1

    return True


def first_non_repeating_char(text: str) -> str | None:
    """
    Finds the first character that appears exactly once using a frequency map.
    Time Complexity: O(n) | Space Complexity: O(k) where k is unique characters
    """
    counts: dict[str, int] = {}
    for char in text:
        counts[char] = counts.get(char, 0) + 1

    for char in text:
        if counts[char] == 1:
            return char

    return None


if __name__ == "__main__":
    print("Binary Search (target 14):", binary_search([2, 5, 8, 12, 14, 19, 23], 14))
    print("Is Palindrome:", is_palindrome("A man, a plan, a canal: Panama"))
    print("First Unique Char:", first_non_repeating_char("swiss"))
