"""Graph traversal and pathfinding algorithms."""

from collections import deque
import heapq
from typing import Any

VALID_WEIGHTS = ("distance", "travel_time", "danger_score")
Graph = dict[str, dict[str, dict[str, float]]]


def _validate_weight(weight: str) -> None:
    """Raise ValueError if ``weight`` is not a supported edge metric."""
    if weight not in VALID_WEIGHTS:
        raise ValueError(f"Unsupported weight: {weight!r}")


def _validate_vertex(graph: Graph, vertex: str, label: str = "vertex") -> None:
    """Raise ValueError if ``vertex`` is not present in ``graph``."""
    if vertex not in graph:
        raise ValueError(f"Unknown {label}: {vertex!r}")


def _reconstruct_path(
    parent: dict[str, str | None], start: str, destination: str
) -> list[str]:
    """Reconstruct path from ``start`` to ``destination`` using ``parent`` links."""
    if destination not in parent:
        return []

    path: list[str] = [destination]
    current: str | None = destination
    while current is not None and current != start:
        current = parent[current]
        if current is not None:
            path.append(current)
    path.reverse()
    return path


def dfs(graph: Graph, start: str) -> list[str]:
    """Return vertices reachable from ``start`` in DFS visitation order.

    Raise ValueError if ``start`` is not in the graph.
    """
    _validate_vertex(graph, start, "start")

    visited: set[str] = set()
    order: list[str] = []

    def _visit(vertex: str) -> None:
        visited.add(vertex)
        order.append(vertex)
        for neighbour in graph.get(vertex, {}):
            if neighbour not in visited:
                _visit(neighbour)

    _visit(start)
    return order


def bfs_shortest_path(graph: Graph, start: str, destination: str) -> list[str]:
    """Return a path with the fewest edges using BFS.

    Return [] when the destination is unreachable. Raise ValueError if either
    endpoint is absent. Use a FIFO queue, not a list as a disguised stack.
    """
    _validate_vertex(graph, start, "start")
    _validate_vertex(graph, destination, "destination")

    if start == destination:
        return [start]

    queue: deque[str] = deque([start])
    parent: dict[str, str | None] = {start: None}

    while queue:
        current = queue.popleft()
        if current == destination:
            return _reconstruct_path(parent, start, destination)

        for neighbour in graph.get(current, {}):
            if neighbour not in parent:
                parent[neighbour] = current
                queue.append(neighbour)

    return []


def dijkstra(
    graph: Graph,
    start: str,
    destination: str,
    weight: str = "distance",
) -> tuple[list[str], float]:
    """Return the minimum-cost path and total cost using Dijkstra.

    ``weight`` must be ``distance``, ``travel_time``, or ``danger_score``.
    Return ([], float("inf")) when unreachable. Raise ValueError for unknown
    endpoints or an unsupported weight. ``heapq`` is permitted.
    """
    _validate_vertex(graph, start, "start")
    _validate_vertex(graph, destination, "destination")
    _validate_weight(weight)

    if start == destination:
        return [start], 0.0

    best_cost: dict[str, float] = {vertex: float("inf") for vertex in graph}
    best_cost[start] = 0.0
    parent: dict[str, str | None] = {start: None}
    heap: list[tuple[float, str]] = [(0.0, start)]

    while heap:
        current_cost, current = heapq.heappop(heap)

        if current_cost > best_cost[current]:
            continue

        if current == destination:
            return _reconstruct_path(parent, start, destination), float(current_cost)

        neighbours: dict[str, dict[str, Any]] = graph.get(current, {})
        for neighbour, edge_data in neighbours.items():
            step_cost = float(edge_data[weight])
            if step_cost < 0:
                raise ValueError(
                    f"Negative weight not allowed for Dijkstra: {step_cost}"
                )

            new_cost = current_cost + step_cost
            if new_cost < best_cost[neighbour]:
                best_cost[neighbour] = new_cost
                parent[neighbour] = current
                heapq.heappush(heap, (new_cost, neighbour))

    return [], float("inf")


def path_cost(graph: Graph, path: list[str], weight: str) -> float:
    """Return the sum of ``weight`` along a valid path.

    Return 0.0 for a path containing zero or one vertex. Raise ValueError if a
    consecutive pair is not connected or the weight name is unsupported.
    """
    _validate_weight(weight)

    if len(path) == 0:
        return 0.0

    if len(path) == 1:
        _validate_vertex(graph, path[0], "vertex")
        return 0.0

    total = 0.0
    for index in range(len(path) - 1):
        u = path[index]
        v = path[index + 1]
        _validate_vertex(graph, u, "vertex")
        _validate_vertex(graph, v, "vertex")

        neighbours = graph.get(u, {})
        if v not in neighbours:
            raise ValueError(f"No connected edge between {u!r} and {v!r}")

        total += float(neighbours[v][weight])

    return float(total)
    return float(total)
