"""Assessed sorting algorithms.

The use of sorted() or list.sort() is prohibited inside this module.
"""


def insertion_sort(records: list[dict], key: str, descending: bool = False) -> list[dict]:
    """Return a new list sorted by ``key`` using insertion sort.

    The input list must not be modified. Equal-key records must retain their
    original relative order.
    """
    result = records.copy()

    for i in range(1, len(result)):
        current = result[i]
        j = i - 1

        while j >= 0:
            if descending:
                should_move = result[j][key] < current[key]
            else:
                should_move = result[j][key] > current[key]

            if not should_move:
                break

            result[j + 1] = result[j]
            j -= 1

        result[j + 1] = current

    return result
    # TODO: Implement insertion sort directly.
    #raise NotImplementedError


def merge_sort(records: list[dict], key: str, descending: bool = False) -> list[dict]:
    """Return a new list sorted by ``key`` using merge sort.

    The input list must not be modified. Equal-key records must retain their
    original relative order.
    """
    if len(records) <= 1:
        return records.copy()

    middle = len(records) // 2

    left = merge_sort(records[:middle], key, descending)
    right = merge_sort(records[middle:], key, descending)

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if descending:
            take_left = left[i][key] >= right[j][key]
        else:
            take_left = left[i][key] <= right[j][key]

        if take_left:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result
    # TODO: Implement merge sort directly.
    #raise NotImplementedError


def sort_records(
    records: list[dict],
    key: str,
    algorithm: str,
    descending: bool = False,
) -> list[dict]:
    """Dispatch to ``insertion`` or ``merge`` sorting.

    Raise ValueError for an unsupported algorithm or missing key.
    """
    if not records:
        return []

    if key not in records[0]:
        raise ValueError("Invalid sorting key")

    if algorithm == "insertion":
        return insertion_sort(records, key, descending)

    elif algorithm == "merge":
        return merge_sort(records, key, descending)

    else:
        raise ValueError("Unsupported sorting algorithm")
    # TODO: Validate inputs and call the selected algorithm.
    #raise NotImplementedError

