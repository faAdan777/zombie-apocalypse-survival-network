import json


def build_graph(locations: list[dict], trails: list[dict]) -> dict:
    """Build an undirected adjacency-list graph from open trails only."""
    # Create an empty adjacency list for every location
    graph = {}
    for location in locations:
        location_id = location["location_id"]
        graph[location_id] = {}

    # Add open trails into the graph
    for trail in trails:
        source = trail["source"]
        destination = trail["destination"]

        # Check whether both locations exist
        if source not in graph or destination not in graph:
            raise ValueError(
                f"Trail references unknown location: {source} - {destination}"
            )

        # Only include open trails
        if trail["status"].strip().lower() == "open":
            edge_data = {
                "distance": float(trail["distance"]),
                "travel_time": float(trail["travel_time"]),
                "danger_score": float(trail["danger_score"]),
            }

            # Dua hala (undirected)
            graph[source][destination] = edge_data.copy()
            graph[destination][source] = edge_data.copy()

    return graph


def update_trail_status(
    trails: list[dict], source: str, destination: str, status: str
) -> bool:
    """Set an undirected trail to ``open`` or ``closed``."""
    status = status.strip().lower()

    if status not in ("open", "closed"):
        raise ValueError(
            "Invalid trail status. Status must be 'open' or 'closed'."
        )

    for trail in trails:
        if (
            trail["source"] == source
            and trail["destination"] == destination
        ) or (
            trail["source"] == destination
            and trail["destination"] == source
        ):
            trail["status"] = status
            return True

    return False


# --- Data dicipta terus dalam kod (tanpa fail CSV/Excel) ---
if __name__ == "__main__":
    locations = [
        {"location_id": "L01"},
        {"location_id": "L02"},
        {"location_id": "L03"},
        {"location_id": "L04"},
    ]

    trails = [
        {
            "source": "L01",
            "destination": "L02",
            "distance": 2.4,
            "travel_time": 35.0,
            "danger_score": 1.0,
            "status": "open",
        },
        {
            "source": "L02",
            "destination": "L04",
            "distance": 3.0,
            "travel_time": 40.0,
            "danger_score": 2.0,
            "status": "open",
        },
        {
            "source": "L02",
            "destination": "L03",
            "distance": 1.5,
            "travel_time": 20.0,
            "danger_score": 3.0,
            "status": "closed",  # Contoh laluan tutup supaya L03 jadi {}
        },
    ]

    graph = build_graph(locations, trails)
    print(json.dumps(graph, indent=4))



