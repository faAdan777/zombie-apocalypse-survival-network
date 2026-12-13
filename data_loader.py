"""CSV loading and validation for Zombie Apocalypse Evacuation."""

import csv


def load_locations(filename: str) -> list[dict]:
    """Load location records from CSV.

    Required conversions:
    - elevation -> int
    - risk_level -> int
    - supplies -> list[str], split on "|"; "none" becomes an empty list

    Raise ValueError for a missing required field or duplicate location_id.
    """

    locations = []

    required_fields = [
        "location_id",
        "name",
        "type",
        "elevation",
        "risk_level",
        "supplies"
    ]

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        # Check required column names
        if reader.fieldnames is None:
            raise ValueError("CSV file is empty or has no header.")

        for field in required_fields:
            if field not in reader.fieldnames:
                raise ValueError(f"Missing required field: {field}")

        seen_ids = set()

        for row in reader:

            # Check for missing values
            for field in required_fields:
                if row[field] is None or row[field].strip() == "":
                    raise ValueError(f"Missing value in field: {field}")

            # Check duplicate location_id
            location_id = row["location_id"].strip()

            if location_id in seen_ids:
                raise ValueError(f"Duplicate location_id: {location_id}")

            seen_ids.add(location_id)

            # Convert elevation and risk_level to integer
            row["elevation"] = int(row["elevation"])
            row["risk_level"] = int(row["risk_level"])

            # Convert supplies into a list
            if row["supplies"].strip().lower() == "none":
                row["supplies"] = []
            else:
                row["supplies"] = [
                    item.strip()
                    for item in row["supplies"].split("|")
                ]

            # Remove unnecessary spaces from text fields
            row["location_id"] = location_id
            row["name"] = row["name"].strip()
            row["type"] = row["type"].strip()

            locations.append(row)

    return locations


def load_trails(filename: str) -> list[dict]:
    """Load trail records from CSV.

    Required conversions:
    - distance, travel_time, danger_score -> float
    - status -> lowercase string ("open" or "closed")

    Raise ValueError for missing fields, invalid status, or negative weights.
    """

    trails = []

    required_fields = [
        """

       01 / Zombie Apocalypse Evacuation
       Build a network of shelters, hospitals, supply depots, and evacuation points connected by roads.
       Help survivors find facilities and select an escape route.
       Use DFS to identify reachable shelters, BFS to minimise road segments, and Dijkstra to compare
       distance, travel time, and total danger. Sort and search the location directory through the same
       application.
       Live challenge: An infected road closes after a route is selected. Recalculate the journey and explain
       whether the destination is still reachable.
       Scope note: Infection spread and minimum spanning trees are optional extensions; a spanning tree is not a
       shortest delivery route.
       """
     ]

    with open(filename, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)

        # Check required column names
        if reader.fieldnames is None:
            raise ValueError("CSV file is empty or has no header.")

        for field in required_fields:
            if field not in reader.fieldnames:
                raise ValueError(f"Missing required field: {field}")

        for row in reader:

            # Check for missing values
            for field in required_fields:
                if row[field] is None or row[field].strip() == "":
                    raise ValueError(f"Missing value in field: {field}")

            # Convert weights into float
            row["distance"] = float(row["distance"])
            row["travel_time"] = float(row["travel_time"])
            row["danger_score"] = float(row["danger_score"])

            # Check for negative weights
            if (
                row["distance"] < 0
                or row["travel_time"] < 0
                or row["danger_score"] < 0
            ):
                raise ValueError("Trail weights cannot be negative.")

            # Convert status into lowercase
            row["status"] = row["status"].strip().lower()

            if row["status"] not in ["open", "closed"]:
                raise ValueError(
                    f"Invalid trail status: {row['status']}"
                )

            # Remove unnecessary spaces
            row["source"] = row["source"].strip()
            row["destination"] = row["destination"].strip()

            trails.append(row)

    return trails


