"""Lost in the Wild application entry point."""

from data_loader import load_locations, load_trails
from graph import build_graph, update_trail_status
from pathfinding import bfs_shortest_path, dfs, dijkstra, path_cost
from searching import binary_search, linear_search
from sorting import sort_records


def display_menu() -> None:
    print("\n===================================")
    print("       ZOMBIE APOCALYPSE SYSTEM")
    print("===================================")
    print("1. View All Locations")
    print("2. Find Shortest Route")
    print("3. Explore Locations")
    print("4. Sort Locations")
    print("5. Search Locations")
    print("6. Update Trail Status")
    print("7. Exit")
    print("===================================")


def main() -> None:
    """Load the data and coordinate all project operations."""

    # Load data from CSV files
    locations = load_locations("zombie_apocalypse_locations.csv")
    trails = load_trails("zombie_apocalypse_roads.csv")

    # Build the graph
    graph = build_graph(locations, trails)

    print("\nZombie Apocalypse System Started!")
    print("Total locations:", len(locations))
    print("Total open connections:", sum(len(edges) for edges in graph.values()) // 2)

    # Display menu repeatedly
    while True:
        display_menu()

        choice = input("Enter your choice (1-7): ")

        if choice == "1":
            print("\n========== ALL LOCATIONS ==========")

            for location in locations:
                print("\nLocation ID:", location["location_id"])
                print("Name:", location["name"])
                print("Type:", location["type"])
                print("Elevation:", location["elevation"])
                print("Risk Level:", location["risk_level"])
                print("Supplies:", location["supplies"])

        elif choice == "2":
            print("\n========== FIND SHORTEST ROUTE ==========")

            start = input("Enter starting location ID (e.g. L01): ").upper()
            destination = input("Enter destination location ID (e.g. L05): ").upper()

            print("\nChoose route preference:")
            print("1. Shortest Distance")
            print("2. Least Travel Time")
            print("3. Lowest Danger")

            preference = input("Enter your preference (1-3): ")

            if preference == "1":
                weight = "distance"
            elif preference == "2":
                weight = "travel_time"
            elif preference == "3":
                weight = "danger_score"
            else:
                print("Invalid preference.")
                continue

            try:
                route, cost = dijkstra(graph, start, destination, weight)

                if route:
                    print("\nRoute found:", " -> ".join(route))
                    print("Total", weight, ":", cost)
                else:
                    print("\nNo available route found.")

            except ValueError as error:
                print("Error:", error)

        elif choice == "3":
            print("\n========== EXPLORE LOCATIONS ==========")

            start = input("Enter starting location ID (e.g. L01): ").upper()

            print("\nChoose exploration method:")
            print("1. Depth First Search (DFS)")
            print("2. Breadth First Search (BFS)")

            method = input("Enter your choice (1-2): ")

            try:
                if method == "1":
                    result = dfs(graph, start)

                    print("\nDFS Exploration Order:")
                    print(" -> ".join(result))

                elif method == "2":
                    destination = input(
                        "Enter destination location ID (e.g. L05): "
                    ).upper()

                    result = bfs_shortest_path(
                        graph, start, destination
                    )

                    if result:
                        print("\nBFS Shortest Path:")
                        print(" -> ".join(result))
                    else:
                        print("\nNo available path found.")

                else:
                    print("Invalid exploration method.")

            except ValueError as error:
                print("Error:", error)


        elif choice == "4":
            print("\n========== SORT LOCATIONS ==========")

            print("\nSort by:")
            print("1. Location ID")
            print("2. Name")
            print("3. Elevation")
            print("4. Risk Level")
            print("5. Supplies")

            sort_choice = input("Enter your choice (1-5): ")

            if sort_choice == "1":
                key = "location_id"
            elif sort_choice == "2":
                key = "name"
            elif sort_choice == "3":
                key = "elevation"
            elif sort_choice == "4":
                key = "risk_level"
            elif sort_choice == "5":
                key = "supplies"
            else:
                print("Invalid sorting choice.")
                continue

            print("\nChoose sorting algorithm:")
            print("1. Insertion Sort")
            print("2. Merge Sort")

            algorithm_choice = input("Enter your choice (1-2): ")

            if algorithm_choice == "1":
                algorithm = "insertion"
            elif algorithm_choice == "2":
                algorithm = "merge"
            else:
                print("Invalid algorithm choice.")
                continue

            print("\nChoose order:")
            print("1. Ascending")
            print("2. Descending")

            order_choice = input("Enter your choice (1-2): ")

            if order_choice == "1":
                descending = False
            elif order_choice == "2":
                descending = True
            else:
                print("Invalid sorting order.")
                continue

            try:
                sorted_locations = sort_records(
                    locations, key, algorithm, descending
                )

                print("\n========== SORTED LOCATIONS ==========")

                for location in sorted_locations:
                    print(
                        location["location_id"],
                        "-",
                        location["name"],
                        "-",
                        location[key]
                    )

            except ValueError as error:
                print("Error:", error)


        elif choice == "5":
            print("\n========== SEARCH LOCATIONS ==========")

            print("\nSearch by:")
            print("1. Location ID")
            print("2. Name")
            print("3. Type")

            search_choice = input("Enter your choice (1-3): ")

            if search_choice == "1":
                key = "location_id"
            elif search_choice == "2":
                key = "name"
            elif search_choice == "3":
                key = "type"
            else:
                print("Invalid search choice.")
                continue

            target = input("Enter search value: ").strip()

            print("\nChoose searching algorithm:")
            print("1. Linear Search")
            print("2. Binary Search")

            algorithm_choice = input("Enter your choice (1-2): ")

            if algorithm_choice == "1":
                results = linear_search(locations, key, target)

            elif algorithm_choice == "2":
                sorted_locations = sort_records(
                    locations, key, "merge"
                )

                results = binary_search(
                    sorted_locations, key, target
                )

            else:
                print("Invalid searching algorithm.")
                continue

            if results:
                print("\n========== SEARCH RESULTS ==========")

                for location in results:
                    print("Location ID:", location["location_id"])
                    print("Name:", location["name"])
                    print("Type:", location["type"])
            else:
                print("\nNo matching location found.")


        elif choice == "6":
            print("\n========== UPDATE TRAIL STATUS ==========")

            source = input(
                "Enter first location ID (e.g. L01): "
            ).upper()

            destination = input(
                "Enter second location ID (e.g. L02): "
            ).upper()

           
            # Check whether the trail exists first
            trail_exists = any(
                (
                    trail["source"] == source
                    and trail["destination"] == destination
                )
                or (
                    trail["source"] == destination
                    and trail["destination"] == source
                )
                for trail in trails
            )

            if not trail_exists:
                print("\nTrail not found.")
                continue

            # Only ask for status if trail exists
            print("\nChoose new trail status:")
            print("1. Open")
            print("2. Closed")

            status_choice = input("Enter your choice (1-2): ")

            if status_choice == "1":
                status = "open"
            elif status_choice == "2":
                status = "closed"
            else:
                print("Invalid status choice.")
                continue

            try:
                updated = update_trail_status(
                    trails, source, destination, status
                )

                if updated:
                    graph = build_graph(locations, trails)

                    print("\nTrail status updated successfully!")
                    print("Trail:", source, "<->", destination)
                    print("New status:", status)

            except ValueError as error:
                print("Error:", error)


            except ValueError as error:
                print("Error:", error)


        elif choice == "7":
            print("Thank you for using the Zombie Apocalypse System!")
            break

        else:
            print("Invalid choice or feature not implemented yet.")


if __name__ == "__main__":
    main()


