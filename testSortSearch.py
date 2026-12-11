
from sorting import sort_records
from searching import linear_search, binary_search

locations = [
    {"name": "Central Hospital", "type": "Hospital", "risk_level": 3},
    {"name": "Safe Haven", "type": "Shelter", "risk_level": 1},
    {"name": "Military Base", "type": "Checkpoint", "risk_level": 4},
    {"name": "North Shelter", "type": "Shelter", "risk_level": 1}
]

# Test Insertion Sort
print("Insertion Sort:")
print(sort_records(locations, "risk_level", "insertion"))

# Test Merge Sort
print("\nMerge Sort:")
print(sort_records(locations, "name", "merge"))

# Test Linear Search
print("\nLinear Search:")
print(linear_search(locations, "type", "Shelter"))

# Test Binary Search
print("\nBinary Search:")
ordered = sort_records(locations, "risk_level", "merge")
print(binary_search(ordered, "risk_level", 1))

# Test no matching result
print("\nSearch for unavailable location:")
print(linear_search(locations, "name", "Unknown Base"))
