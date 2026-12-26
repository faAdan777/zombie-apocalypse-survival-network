# Lost in the Wild: Zombie Apocalypse System

## 1. Project Description

The Lost in the Wild: Zombie Apocalypse System is a Python-based application designed to help users explore locations and find suitable routes in a survival environment.

The system uses data structures and algorithms to manage location and trail information, search and sort records, explore connected locations, and identify routes based on distance, travel time, or danger level.

## 2. Project Objectives

The objectives of this project are to:

- Apply sorting and searching algorithms to location records.
- Represent connections between locations using a graph.
- Implement graph traversal algorithms to explore locations.
- Find suitable routes using different route preferences.
- Allow trail statuses to be updated.
- Evaluate the performance of sorting and searching algorithms using different dataset sizes.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Programming language |
| Thonny | Python development environment |
| CSV files | Store location and trail records |
| Data Structures and Algorithms | Process and analyse location data |

## 4. Project Structure

| File | Description |
|---|---|
| `main.py` | Main application and interactive menu |
| `data_loader.py` | Loads and validates location and trail data |
| `sorting.py` | Implements Insertion Sort and Merge Sort |
| `searching.py` | Implements Linear Search and Binary Search |
| `graph.py` | Builds the graph and updates trail status |
| `pathfinding.py` | Implements DFS, BFS, Dijkstra and path-cost calculation |
| `generate_dataset.py` | Generates datasets for performance experiments |
| `peformance_test.py` | Runs sorting and searching performance tests |
| `public_checker.py` | Runs automated tests |
| `testSortSearch.py` | Tests sorting and searching operations |
| `zombie_apocalypse_locations.csv` | Contains location records |
| `zombie_apocalypse_roads.csv` | Contains trail records |

## 5. Algorithms Implemented

### 5.1 Sorting Algorithms

- **Insertion Sort:** Sorts location records by a selected attribute.
- **Merge Sort:** Sorts location records using the divide-and-conquer approach.

### 5.2 Searching Algorithms

- **Linear Search:** Checks records one by one to find matching information.
- **Binary Search:** Searches a sorted collection by repeatedly dividing the search range.

### 5.3 Graph Algorithms

- **Depth First Search (DFS):** Explores connected locations by following one path before backtracking.
- **Breadth First Search (BFS):** Finds a path with the fewest edges between two locations.
- **Dijkstra's Algorithm:** Finds a route based on distance, travel time or danger score.

The graph is represented using an adjacency list.

## 6. Application Features

The application provides the following features:

1. View all locations and trails.
2. Find suitable routes based on distance, travel time or danger.
3. Explore locations using DFS or BFS.
4. Sort locations using Insertion Sort or Merge Sort.
5. Search locations using Linear Search or Binary Search.
6. Update trail status between open and closed.
7. Run a performance experiment.
8. Exit the application.

## 7. Installation and Setup

1. Download or extract the project files.
2. Make sure all required Python modules and CSV files are inside the project folder.
3. Open the project folder using Thonny.
4. Ensure Python 3 is installed.

## 8. How to Run the Application

1. Open `main.py` in Thonny.
2. Click **Run** or press **F5**.
3. The application will load the location and trail CSV files.
4. Enter a menu number to select the desired operation.
5. Follow the instructions displayed in the Shell.

**Important:** Keep the location and trail CSV files in the correct project directory when running the application.

## 9. Performance Testing

The project includes a separate performance testing script named `peformance_test.py`.

It evaluates sorting and searching algorithms using three dataset sizes:

- 100 records
- 1,000 records
- 10,000 records

The experiment measures:

- Execution time in milliseconds.
- Number of comparisons.
- Number of shifts for Insertion Sort.
- Number of writes for Merge Sort.

To run the performance experiment, open `peformance_test.py` in Thonny and press **F5**.

The results are used to compare the performance of different algorithms as dataset size increases.

## 10. Testing

The project includes `public_checker.py`, which provides automated tests for selected sorting, searching and graph operations.

To run the tests:

1. Open `public_checker.py` in Thonny.
2. Press **F5**.
3. Check the Shell for the test results.

## 11. Team Members

1. ADANIE FATINIE BINTI ABD RAHMAN
2. NUHA MUNEERA BINTI AHMAD MURAD
3. AN NOUR BALQIS YUSRIENA BINTI RIDZUAN
4. SHARIFAH FATIMAH AMIRAH BINTI SYED AZIZ

## 12. Conclusion

The Lost in the Wild: Zombie Apocalypse System demonstrates how data structures and algorithms can be applied to a location-based survival application. It combines sorting, searching, graph traversal and shortest-path algorithms to process location and trail information.

The performance experiment also allows the execution time and operation counts of different algorithms to be compared using datasets of different sizes.
