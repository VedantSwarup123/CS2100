"""
Please implement the is_in_order() function according to the comments.
You will need to write documentation.
"""

import sys

sys.path.append(".")
from src.q1 import Coordinates


def is_in_order(coordinates: list[Coordinates]) -> bool:
    """
    Check if a list of Coordinates is in nondecreasing order.

    A list is in nondecreasing order if each element is less than or equal to
    the next element (i.e., each coordinate is the same distance or farther
    from Oakland than the previous one).

    Args:
        coordinates: A list of Coordinates objects to check

    Returns:
        True if the list is in nondecreasing order (or empty), False otherwise
    """
    if len(coordinates) <= 1:
        return True
    for i in range(len(coordinates) - 1):
        if coordinates[i] > coordinates[i + 1]:
            return False

    return True
if __name__ == "__main__":
    oakland = Coordinates(37.8044, -122.2712)  
    berkeley = Coordinates(37.8715, -122.2730)  
    san_francisco = Coordinates(37.7749, -122.4194) 
    los_angeles = Coordinates(34.0522, -118.2437)  

    print("Testing is_in_order function:")
    print()

    # Test 1: List in order (closest to farthest from Oakland)
    ordered_list = [oakland, berkeley, san_francisco, los_angeles]
    print(f"List 1: {[str(c) for c in ordered_list]}")
    print(f"Is in order: {is_in_order(ordered_list)}")  # Should be True
    print()

    # Test 2: List not in order
    unordered_list = [los_angeles, oakland, san_francisco, berkeley]
    print(f"List 2: {[str(c) for c in unordered_list]}")
    print(f"Is in order: {is_in_order(unordered_list)}")  # Should be False
    print()

    # Test 3: Empty list
    empty_list = []
    print(f"List 3: {empty_list}")
    print(f"Is in order: {is_in_order(empty_list)}")  # Should be True
    print()

    # Test 4: Single element
    single_list = [oakland]
    print(f"List 4: {[str(c) for c in single_list]}")
    print(f"Is in order: {is_in_order(single_list)}")  # Should be True
