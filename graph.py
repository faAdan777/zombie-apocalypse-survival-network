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
    #Create an empty adjacency list for every location
    graph = {}
    
    for location in locations:
        
        location_id = location["location_id"]
        
        graph[location_id] = {}
        
    #Add open trails into a graph
    for trail in trails:
        
        source = trail["source"]
        destination = trail["destination"]
        
        #Check whether both location exist
        if source not in graph or destination not in graph:
            
            raise ValueError(
                f"Trail references unknown location:"
                f"{source} - {destination}"
            )
        
        #Only include open trails
        if trails["status"].strip().lower() == "open":
           
            edge_data = {
                "distance": float(trail["distance"]),
                "travel_time": float(trail["travel_time"]),
                "danger_score" : float(trail["danger_score"])
            }
            
            #Undirected graph: add both directions
            graph[source][destination] = edge_data.copy()

            graph[destination][source] = edge_data.copy()
            
    return graph

            


def update_trail_status(
    trails: list[dict], source: str, destination: str, status: str
) -> bool:
    """Set an undirected trail to ``open`` or ``closed``.

    Mutate the matching trail record and return True. Return False if the trail
    does not exist. Raise ValueError for any other status.
    """
    # Validate status
    status = status.strip().lower()

    if status not in ("open", "closed"):

        raise ValueError(
            "Invalid trail status. Status must be 'open' or 'closed'."
        )

    # Search for matching trail (undirected)
    for trail in trails:

        if (
            trail["source"] == source
            and trail["destination"] == destination
        ) or (
            trail["source"] == destination
            and trail["destination"] == source
        ):

            # Update trail status
            trail["status"] = status

            return True

    # Trail does not exist
    return False

    



