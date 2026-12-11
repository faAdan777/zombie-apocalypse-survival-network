"""CSV loading and validation for Lost in the Wild."""


def load_locations(filename: str) -> list[dict]:
    """Load location records from CSV.

    Required conversions:
    - elevation -> int
    - risk_level -> int
    - supplies -> list[str], split on ``|``; ``none`` becomes an empty list

    Raise ValueError for a missing required field or duplicate location_id.
    """
    # TODO: Implement without third-party libraries.
    raise NotImplementedError


def load_trails(filename: str) -> list[dict]:
    """Load trail records from CSV.

    Required conversions:
    - distance, travel_time, danger_score -> float
    - status -> lowercase string (``open`` or ``closed``)

    Raise ValueError for missing fields, invalid status, or negative weights.
    """
    # TODO: Implement without third-party libraries.
    raise NotImplementedError

