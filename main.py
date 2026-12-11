"""Lost in the Wild application entry point.

Build the complete menu-driven application here. The assessed integration work
belongs to the student team; only the module contracts are supplied.
"""

from data_loader import load_locations, load_trails
from graph import build_graph, update_trail_status
from pathfinding import bfs_shortest_path, dfs, dijkstra, path_cost
from searching import binary_search, linear_search
from sorting import sort_records


def display_menu() -> None:
    """Display the team-designed command menu."""
    # TODO: Replace this placeholder with a clear menu.
    raise NotImplementedError("Build the project menu in main.py")


def main() -> None:
    """Load the data and coordinate all project operations."""
    # TODO: Load CSV files, construct the graph, and implement the menu loop.
    # Keep the imports above: they show the required integration points.
    raise NotImplementedError("Integrate all project modules in main.py")


if __name__ == "__main__":
    main()

