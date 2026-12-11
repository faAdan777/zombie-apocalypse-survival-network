"""Visible basic checks for Lost in the Wild.

These tests confirm the published interfaces and representative behavior. They
do not cover every declared edge case. Run with: python public_checker.py
"""

import unittest

from graph import build_graph, update_trail_status
from pathfinding import bfs_shortest_path, dfs, dijkstra, path_cost
from searching import binary_search, linear_search
from sorting import sort_records


LOCATIONS = [
    {"location_id": "A", "name": "Alpha", "risk_level": 2},
    {"location_id": "B", "name": "Bravo", "risk_level": 1},
    {"location_id": "C", "name": "Charlie", "risk_level": 2},
    {"location_id": "D", "name": "Delta", "risk_level": 4},
]

TRAILS = [
    {"source": "A", "destination": "B", "distance": 2.0,
     "travel_time": 3.0, "danger_score": 4.0, "status": "open"},
    {"source": "B", "destination": "C", "distance": 2.0,
     "travel_time": 3.0, "danger_score": 1.0, "status": "open"},
    {"source": "A", "destination": "C", "distance": 5.0,
     "travel_time": 2.0, "danger_score": 2.0, "status": "open"},
    {"source": "C", "destination": "D", "distance": 1.0,
     "travel_time": 1.0, "danger_score": 1.0, "status": "closed"},
]


class SortingAndSearchingTests(unittest.TestCase):
    def test_both_sorting_algorithms(self):
        expected = ["Bravo", "Alpha", "Charlie", "Delta"]
        for algorithm in ("insertion", "merge"):
            result = sort_records(LOCATIONS, "risk_level", algorithm)
            self.assertEqual([item["name"] for item in result], expected)
            self.assertEqual(LOCATIONS[0]["name"], "Alpha", "Do not mutate input")

    def test_searching_with_duplicates(self):
        self.assertEqual(len(linear_search(LOCATIONS, "risk_level", 2)), 2)
        ordered = sort_records(LOCATIONS, "risk_level", "merge")
        self.assertEqual(len(binary_search(ordered, "risk_level", 2)), 2)
        self.assertEqual(binary_search(ordered, "risk_level", 99), [])


class GraphTests(unittest.TestCase):
    def setUp(self):
        self.trails = [dict(item) for item in TRAILS]
        self.graph = build_graph(LOCATIONS, self.trails)

    def test_graph_and_dfs(self):
        self.assertIn("D", self.graph, "Isolated vertices must remain in the graph")
        self.assertEqual(set(dfs(self.graph, "A")), {"A", "B", "C"})

    def test_bfs_and_dijkstra(self):
        self.assertEqual(bfs_shortest_path(self.graph, "A", "C"), ["A", "C"])
        path, cost = dijkstra(self.graph, "A", "C", "distance")
        self.assertEqual(path, ["A", "B", "C"])
        self.assertAlmostEqual(cost, 4.0)
        self.assertAlmostEqual(path_cost(self.graph, path, "distance"), 4.0)

    def test_closure_rebuild(self):
        self.assertTrue(update_trail_status(self.trails, "A", "C", "closed"))
        rebuilt = build_graph(LOCATIONS, self.trails)
        self.assertEqual(bfs_shortest_path(rebuilt, "A", "C"), ["A", "B", "C"])


if __name__ == "__main__":
    unittest.main(verbosity=2)

