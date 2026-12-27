# Design Document: Lost in the Wild

Complete this document before substantial coding begins.

## Team

 Member 1: AN NOUR BALQIS YUSRIENA BINTI RIDZUAN
 Member 2: NUHA MUNEERA BINTI AHMAD MURAD
 Member 3: SHARIFAH FATIMAH AMIRAH BINTI SYED AZIZ
 Member 4: ADANIE FATINIE BINTI ABD RAHMAN

## 1. Module responsibilities

'data_loader.py': Loads 'zombie_apocalypse_locations.csv' and 'zombie_apocalypse_roads.csv', validates numeric fields, converts 'supplies' into a list and handle missing/invalid records ('list[dict]').
'graph.py': Builds an undirected adjacency lijst ('build_graph') that preserves isolated vertices such as 'L15', includes only 'open' trails as edges and updates trail status ('update_trail_status').
'pathfinding.py': Provide pure graph algorithms operating on the graph structure: 'dfs', 'bfs_shortest_path', 'dijkstra' (returning '(path, cost)') and 'path_cost'.
'sorting.py': Provides no-mutating, stable 'insertion_sort', 'merge_sort' and 'sort_records'
'searching.py': Provides 'linear_search' and 'binary_search' (on sorted data) with duplicate-key expansion.
'main.py': CLI entry point and orchestractor (option 1-8), holding runtime state ('location', 'trails', 'graph') and dispatching calls to modules.
'generate_dataset.py' & 'public_checker.py': Supporting modules outside the main user flow for synthetic benchmark generation (100, 1000 and 10000 records) and interface/contract verification.

Data flow: 'data_loader.py' produces validated records -> 'graph.py' constructs the graph -> 'main.py' orchestrates calls into 'pathfinding.py', 'sorting.py' and 'searching.py' (rebuilding the graph whenever trail status changes).

## 2. Data representation

Location format ('zombie_apocalypse_locations.csv'): 'location_id', 'name', 'type', 'elevation', 'risk_level', 'supplies'
 Sample: '{"location_id": "L01", "name": "Base Camp Alpha", "type": "camp", "elevation": 120.0, "risk_level": 2, "supplies": ["water", "medkit"]}'
Trail Format ('zombie_apocalypse_roads.csv'): 'source', 'destination', 'distance', 'travel_time', 'danger_score'', 'status'.
 Sample: '{"source": "L01", "destintion": "L02", "distance": 4.5, "travel_time": 18.0, "danger_score": 1.2, "status": "open"}'

## 3. Graph representation

Representation: Undirected adjacency list implemented as a nested dictionary ('dict[str, dict[str, dict[str, float]]]'), storing symmetric edges ('graph[u][v]' and 'graph[v][u]') for 'open' trails with 'distance', 'travel_time' and 'danger_score'.
All 'location_id' keys are initialized up front so isolated vertices ('L15') remain present.
Rationale: Spare rescue networks use less memory than an adjacency matrix, neighbor iteration for BFS/DFS/Dijkstra scales with vertex degree and path/cost reconstruction stays straightforward.

## 4. Algorithm plan

- **DFS ('dfs(graph, start) -> list[str]')**: Explores reachability from 'start'. Input: graph, start ID. Output: visited vertex order. Edge cases: isolated node ('L15'), empty graph, unknown start node.
- **BFS Shortest Path ('bfs_shortest_path(graph, start, destination) -> list[str]')**: Finds the fewest-edge (unweighted) route. Input: graph, origin, destination. Output: path list (paired with 'path_cost' in 'main.py' output). Edge cases: 'start == destination', unreachable/disconnected target.
- **Dijkstra ('dijkstra(graph, start, destination, weigh) -> tuple[list[str], float]')**: Computes minimum-cost routes for 'distance', 'travel_time' or 'danger_score'. Input: graph, origin, destination, weigh metric. Output: '(path, total_cost)'. Edge cases: closed trails, invalid weights, unreachable target.
- **Insertion Sort & Merge Sort ('sorting.py')**: Sorts records by key ('name', 'elevation', 'risk_level', etc.) without mutating the input list. Edge cases: empty list, single element, duplicate keys.
- **Linear Search & Binary Search ('searching.py')**: Exact matching with duplicate expansion ('binary_search' requires ascending sorted input by key). Edge cases: missing target, contiguous duplicates.

## 5. Integration plan

- CLI menu in 'main.py' (option 1-8): view locations/trails, shortest route (Dijkstra), exploration (DFS/BFS), sorting, searching, update trail status & recalculate route, performance experiment and exit.
- On **Option 6**: 'update_trail_status()' updates trail availability, 'graph' is rebuilt from the latest state and the route is recalculated using the preserved destination variable (avoiding accidental overwrite during recalculation).

## 6. Testing plan

1. **Normal (Dijkstra)**: Route from 'L01' to an active destination using distance.
2. **Normal (BFS)**: Hop count and 'path_cost' check in Option 3.
3. **Normal (Sort & Search)**: 'merge_sort' followed by 'binary_search' with duplicate keys.
4. **Boundary (Isolated node)**: 'L15' behavior under DFS, BFS and Dijkstra.
5. **Boundary (Same start & destination)**: Return trivial path cleanly without error.
6. **Failure (Missing/corrupt CSV)**: FileNotFoundError / ValueError handling in 'data_loader.py'
7. **Failure (Disconnected/Closed trail)**: Closing a trail (e.g., 'L02'-'L03') triggers unreachable handling or alternative routing.
8. **Performance (Benchmark)**: Runtime measurements across synthetic dataset of 100, 1000 and 10000 records.
 
## 7. Team responsibilities

Member 1:Prepares design_document.md (module responsibilities, data/graph representation, algorithm, integration and testing plans). 
Member 2:Compiles expedition_log.md (decision log, verification evidence and AI-use summary).
Member 3:Writes a brief README.md explaining how to run the application and tests,
Member 4:Gather evidence of public_checker.py checks and the performance experiment.
all members remain accountable for the full system, code accuracy and alignment between expedition_log.md and the final PDF report.


