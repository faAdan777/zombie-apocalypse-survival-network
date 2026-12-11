"""Graph traversal and pathfinding algorithms."""


def dfs(graph: dict, start: str) -> list[str]:
    """Return vertices reachable from ``start`` in DFS visitation order.

    Raise ValueError if ``start`` is not in the graph.
    """
    # TODO: Implement recursively or with an explicit stack.
    raise NotImplementedError


def bfs_shortest_path(graph: dict, start: str, destination: str) -> list[str]:
    """Return a path with the fewest edges using BFS.

    Return [] when the destination is unreachable. Raise ValueError if either
    endpoint is absent. Use a FIFO queue, not a list as a disguised stack.
    """
    # TODO: Implement BFS and predecessor-based path reconstruction.
    raise NotImplementedError


def dijkstra(
    graph: dict,
    start: str,
    destination: str,
    weight: str = "distance",
) -> tuple[list[str], float]:
    """Return the minimum-cost path and total cost using Dijkstra.

    ``weight`` must be ``distance``, ``travel_time``, or ``danger_score``.
    Return ([], float("inf")) when unreachable. Raise ValueError for unknown
    endpoints or an unsupported weight. ``heapq`` is permitted.
    """
    # TODO: Implement Dijkstra and predecessor-based path reconstruction.
    raise NotImplementedError


def path_cost(graph: dict, path: list[str], weight: str) -> float:
    """Return the sum of ``weight`` along a valid path.

    Return 0.0 for a path containing zero or one vertex. Raise ValueError if a
    consecutive pair is not connected or the weight name is unsupported.
    """
    # TODO: Implement path-cost calculation.
    raise NotImplementedError

