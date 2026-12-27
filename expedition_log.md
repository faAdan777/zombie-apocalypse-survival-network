# Expedition Log

Record meaningful development decisions throughout the project. Add rows as needed.

| Date | Member | Problem or decision | AI/tool assistance used | Accepted, modified, or rejected? | Evidence and reason |
|10-12-  | Member2 | Draft Section2    |AI assitance(drafting&metric check)    |      Modified                          | Cross checked against
2026                 complexity notes&                                                              searching.py.sorting.py,
                     section 5BFS                                                                   and csv outputs ;
                     vs Dijkstra                                                                    simplified wording & fixed
                     comparison                                                                     copy notes.
                     (L01->L10)
|18-12-  | Member 1| Section 1.1-1.6         | Text editor& |  Modified                             | Checked dict adjacency notation,
2026                 system overview module    spellcheck                                            L15 isolated node note and
                     table and graph contract                                                        main.py CLI flow against code.| 
                     wording
|12-12-  |Member2 |Add extra BFS vs Dijkstra trade off|AI assistant(Pyhton verification) |Accepted        |Verified routes from zombie_apocalypse_location
2026               example(L01-L12)in section 5                                                      .csv and zombie_apocalypse_road(1).csv
|5-12- |Member 3| Implemented searching and sorting |AI assistant(logic checking)  |Modified and    |Used AI suggestion as references then reviewed 
2026              algorithms in searching.py and     and debugging guidance|        verified         and tested the code to ensure the algorithms
                  sorting.py                                                                           worked correctly with main.py|
|15-12- |Member 3| Prepared manual algorithm traces   |AI assistant(double checking)| Verified    |Completed the traces independently and used
2026               for Binary Search,BFS and Dijkstra  calculations and explanations                AI only to cross check the calculation,steps
                                                                                                    and explanations.|
|28-12- |Member 1 | Section7.0 limitations,future work|Writing Review       |Modified|               Synced expedition_log.md decisions with final report notes and 
2026                and AI reflection alignment                                                    removed redundant phrasing.

|21-12-|Member 4 |Analysing test results.            |Explanation of execution  |Accepted |Used in performing testing|
2026                                                  time and operation counts 

|27-12-|Member 4|Preparing schedule log.        | Suggested schedule format    | Modified           |Adjusted to completed the task|
2026
## AI-use summary

1. Which parts were substantially shaped by AI assistance?
AI assistance was mainly used to draft and refine Section 2 complexity notes and Section 5 BFS vs Dijkstra comparisons (L01 -> L10 and L01 -> L12), check logic 
and debug `searching.py` and `sorting.py`, double-check manual algorithm traces (Binary Search, BFS, Dijkstra), explain execution time and operation counts during test analysis
and suggest formats for the schedule log.

2. Identify one AI suggestion that was incorrect, unsafe, inefficient, or unsuitable.
The initial drafted complexity/copy notes for Section 2 were slightly inaccurate and overly worded and the general AI suggestions for `searching.py` / `sorting.py` needed adjustments to match the project's actual code structure and integration with `main.py`.

3. How did the team test and correct it?
The team cross-checked all AI-drafted metrics and notes directly against `searching.py`, `sorting.py`, `zombie_apocalypse_locations.csv`, and `zombie_apocalypse_roads(1).csv`, verified routes using Python, reviewed and tested the code with `main.py`
and simplified redundant wording to keep the log and final report consistent.

4. Which core algorithms can each member trace without assistance?
Member 1:DFS,BFS
Member 2:Binary Search,Linear Search
Member 3: Binary Search,BFS and Dijkstra(completed manual traces 
Member 4:Linear Search,Insertion Sort
5. What human design decision most improved the final system?
Separating manual verification from AI assistance—such as Member 1 checking the dict adjacency notation, isolated node `L15`and `main.py` CLI flow, Member 2 adding the L01 -> L12 trade-off example to show distance/time vs safety differences and Member 3 testing and reviewing the final code integration 
with `main.py`—ensured the final report and code remained accurate and consistent.

