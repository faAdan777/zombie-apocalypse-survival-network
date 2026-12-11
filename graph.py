"""Graph construction and trail-status operations."""


def build_graph(locations: list[dict], trails: list[dict]) -> dict:
    """Build an undirected adjacency-list graph from open trails only.

    Required representation::

        {
            "L01": {
                "L02": {
                    "distance": 2.4,
                    "travel_time": 35.0,
                    "danger_score": 1.0,
                }
            }
        }

    Every location must appear as a vertex, including isolated locations.
    Raise ValueError if a trail references an unknown location.
    """
    # TODO: Implement adjacency-list construction.
    raise NotImplementedError


def update_trail_status(
    trails: list[dict], source: str, destination: str, status: str
) -> bool:
    """Set an undirected trail to ``open`` or ``closed``.

    Mutate the matching trail record and return True. Return False if the trail
    does not exist. Raise ValueError for any other status.
    """
    # TODO: Implement trail-status modification.
    raise NotImplementedError

