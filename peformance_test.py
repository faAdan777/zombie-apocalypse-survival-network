
import csv
import random
import time

from generate_dataset import generate_locations
from sorting import insertion_sort, merge_sort
from searching import linear_search, binary_search


# Read generated CSV records
def read_dataset(filename):
    with open(filename, "r", newline="", encoding="utf-8") as file:
        records = list(csv.DictReader(file))

    for record in records:
        record["elevation"] = int(record["elevation"])
        record["risk_level"] = int(record["risk_level"])

    return records


# Count Insertion Sort operations
def count_insertion(records, key):
    data = records.copy()
    comparisons = 0
    shifts = 0

    for i in range(1, len(data)):
        current = data[i]
        j = i - 1

        while j >= 0:
            comparisons += 1
            if data[j][key] > current[key]:
                data[j + 1] = data[j]
                shifts += 1
                j -= 1
            else:
                break

        data[j + 1] = current

    return comparisons, shifts


# Count Merge Sort operations
def count_merge(records, key):
    comparisons = 0
    writes = 0

    def divide(data):
        nonlocal comparisons, writes

        if len(data) <= 1:
            return data

        middle = len(data) // 2
        left = divide(data[:middle])
        right = divide(data[middle:])

        result = []
        i = 0
        j = 0

        while i < len(left) and j < len(right):
            comparisons += 1

            if left[i][key] <= right[j][key]:
                result.append(left[i])
                i += 1
            else:
                result.append(right[j])
                j += 1

            writes += 1

        while i < len(left):
            result.append(left[i])
            i += 1
            writes += 1

        while j < len(right):
            result.append(right[j])
            j += 1
            writes += 1

        return result

    divide(records.copy())
    return comparisons, writes


# Count Linear Search comparisons
def count_linear(records, target):
    comparisons = 0

    for record in records:
        comparisons += 1
        if record["location_id"] == target:
            break

    return comparisons


# Count Binary Search comparisons
def count_binary(records, target):
    low = 0
    high = len(records) - 1
    comparisons = 0

    while low <= high:
        middle = (low + high) // 2
        comparisons += 1

        if records[middle]["location_id"] == target:
            return comparisons

        comparisons += 1
        if target < records[middle]["location_id"]:
            high = middle - 1
        else:
            low = middle + 1

    return comparisons


# Run the experiment
def run_experiment():
    sizes = [100, 1000, 10000]

    for size in sizes:
        filename = f"dataset_{size}.csv"

        print("\n================================")
        print("DATASET SIZE:", size)
        print("================================")

        # Generate and load dataset
        generate_locations(size, filename, seed=42)
        records = read_dataset(filename)

        # Shuffle sorting input
        random.Random(2026).shuffle(records)

        # SORTING TEST
        insertion_times = []
        merge_times = []

        for _ in range(5):
            start = time.perf_counter()
            insertion_sort(records, "elevation")
            insertion_times.append(time.perf_counter() - start)

            start = time.perf_counter()
            merge_sort(records, "elevation")
            merge_times.append(time.perf_counter() - start)

        insertion_avg = sum(insertion_times) / 5 * 1000
        merge_avg = sum(merge_times) / 5 * 1000

        insertion_comp, insertion_shifts = count_insertion(
            records, "elevation"
        )

        merge_comp, merge_writes = count_merge(
            records, "elevation"
        )

        print("\nSORTING RESULTS")
        print("Insertion Sort:", round(insertion_avg, 5), "ms")
        print("Merge Sort:", round(merge_avg, 5), "ms")
        print("Insertion comparisons:", insertion_comp)
        print("Insertion shifts:", insertion_shifts)
        print("Merge comparisons:", merge_comp)
        print("Merge writes:", merge_writes)

        # SEARCHING TEST
        target = f"X{size:06d}"

        sorted_records = merge_sort(records, "location_id")

        linear_times = []
        binary_times = []

        for _ in range(20):
            start = time.perf_counter()
            linear_search(records, "location_id", target)
            linear_times.append(time.perf_counter() - start)

            start = time.perf_counter()
            binary_search(sorted_records, "location_id", target)
            binary_times.append(time.perf_counter() - start)

        linear_avg = sum(linear_times) / 20 * 1000
        binary_avg = sum(binary_times) / 20 * 1000

        linear_comp = count_linear(records, target)
        binary_comp = count_binary(sorted_records, target)

        print("\nSEARCHING RESULTS")
        print("Linear Search:", round(linear_avg, 6), "ms")
        print("Binary Search:", round(binary_avg, 6), "ms")
        print("Linear comparisons:", linear_comp)
        print("Binary comparisons:", binary_comp)

        print("\nDataset saved as:", filename)


run_experiment()
