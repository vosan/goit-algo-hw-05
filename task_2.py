def binary_search(arr, target) -> tuple[int, int] | None:
    low_index = 0
    high_index = len(arr) - 1
    iter_counter = 0

    while low_index <= high_index:
        iter_counter += 1
        mid_index = (low_index + high_index) // 2
        mid_val = arr[mid_index]

        if mid_val == target:
            return iter_counter, mid_index
        elif mid_val < target:
            low_index = mid_index + 1
        else:
            high_index = mid_index - 1
    return None


if __name__ == "__main__":
    test_cases = [
        ([1, 2, 3, 4, 5], 3, (1, 2)),  # target in the middle
        ([1, 2, 3, 4, 5], 6, None),  # no target found
        ([1, 2, 3, 4, 5], 1, (2, 0)),  # target at the beginning
        ([1, 2, 3, 4, 5], 5, (3, 4)),  # target at the end
        ([1, 1, 3, 1, 1], 1, (2, 0)),  # unsorted list
        ([], 1, None),  # empty list
        ([1], 1, (1, 0)),  # list with one element
        ([1], 2, None),  # list with one element, no target
    ]

    for arr, target, expected in test_cases:
        result = binary_search(arr, target)
        print(f"Searching {target} in {arr}: {result}")
        assert result == expected, f"Expected {expected}, but got {result}"
