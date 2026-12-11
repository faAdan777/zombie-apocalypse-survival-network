"""Assessed searching algorithms.

Do not use bisect or third-party searching functions.
"""


def linear_search(records: list[dict], key: str, target) -> list[dict]:
    """Return every record whose value at ``key`` equals ``target``.

    Preserve the order in which matching records appear in the input.
    Return an empty list when there is no match.
    """
    matches = []

    for record in records:
        if record[key] == target:
            matches.append(record)

    return matches
    # TODO: Implement linear search directly.
    #raise NotImplementedError


def binary_search(sorted_records: list[dict], key: str, target) -> list[dict]:
    """Return all exact matches from an ascending list using binary search.

    The input is assumed to be sorted in ascending order by ``key``. Once one
    match is found, expand to collect adjacent duplicate keys. Return matches
    in their list order, or an empty list when the target is absent.
    """
    low = 0
    high = len(sorted_records) - 1
    found = -1

    while low <= high:
        middle = (low + high) // 2
        value = sorted_records[middle][key]

        if value == target:
            found = middle
            break
        elif value < target:
            low = middle + 1
        else:
            high = middle - 1

    if found == -1:
        return []

    first = found
    while first > 0 and sorted_records[first - 1][key] == target:
        first -= 1

    last = found
    while last < len(sorted_records) - 1 and sorted_records[last + 1][key] == target:
        last += 1

    return sorted_records[first:last + 1]

    # TODO: Implement binary search directly.
    #raise NotImplementedError

