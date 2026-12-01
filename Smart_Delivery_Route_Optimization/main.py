from graph import DeliveryGraph
from algorithms import RouteAlgorithms
from scheduling import DeliveryScheduler
from benchmarking import Benchmarking
from visualization import DeliveryVisualizer
from validation import ValidationTests


def create_sample_graph():
    graph = DeliveryGraph()

    graph.add_location(
        "D1",
        "Main Depot",
        0,
        0
    )

    graph.add_location(
        "H1",
        "Gurgaon Hub",
        3,
        4
    )

    graph.add_location(
        "H2",
        "Delhi Hub",
        8,
        3
    )

    graph.add_location(
        "C1",
        "Customer 1",
        10,
        5
    )

    graph.add_location(
        "C2",
        "Customer 2",
        6,
        8
    )

    graph.add_edge("D1", "H1", 5)
    graph.add_edge("D1", "H2", 9)
    graph.add_edge("H1", "H2", 6)
    graph.add_edge("H1", "C1", 7)
    graph.add_edge("H2", "C1", 3)
    graph.add_edge("H1", "C2", 6)
    graph.add_edge("C2", "C1", 5)

    return graph


def display_header():
    print("\n")
    print("=" * 65)
    print("       SMART DELIVERY ROUTE OPTIMIZATION SYSTEM")
    print("=" * 65)
    print("Name     : Sheetal")
    print("Class    : MCA AI & ML")
    print("Roll No. : 2601940062")
    print("=" * 65)


def add_location(graph):
    print("\n========== ADD DELIVERY LOCATION ==========")

    location_id = input("Enter Location ID: ")
    name = input("Enter Location Name: ")

    try:
        x = float(input("Enter X coordinate: "))
        y = float(input("Enter Y coordinate: "))
    except ValueError:
        print("Invalid coordinates.")
        return

    success, message = graph.add_location(
        location_id,
        name,
        x,
        y
    )

    print(message)


def remove_location(graph):
    print("\n========== REMOVE DELIVERY LOCATION ==========")

    location_id = input("Enter Location ID: ")

    success, message = graph.remove_location(
        location_id
    )

    print(message)


def add_road(graph):
    print("\n========== ADD ROAD / EDGE ==========")

    source = input("Enter Source Location ID: ")
    destination = input(
        "Enter Destination Location ID: "
    )

    try:
        distance = float(
            input("Enter Distance in km: ")
        )
    except ValueError:
        print("Invalid distance.")
        return

    success, message = graph.add_edge(
        source,
        destination,
        distance
    )

    print(message)


def remove_road(graph):
    print("\n========== REMOVE ROAD / EDGE ==========")

    source = input("Enter Source Location ID: ")
    destination = input(
        "Enter Destination Location ID: "
    )

    success, message = graph.remove_edge(
        source,
        destination
    )

    print(message)


def find_dijkstra_route(graph):
    print("\n========== DIJKSTRA SHORTEST ROUTE ==========")

    start = input("Enter Start Location ID: ")
    end = input("Enter Destination Location ID: ")

    path, distance = RouteAlgorithms.dijkstra(
        graph,
        start,
        end
    )

    if path:
        print("\nShortest Route:")
        print(" -> ".join(path))

        print(
            f"Total Distance: {distance:.2f} km"
        )
    else:
        print("\nDestination is unreachable.")


def find_a_star_route(graph):
    print("\n========== A* ROUTE ==========")

    start = input("Enter Start Location ID: ")
    end = input("Enter Destination Location ID: ")

    path, distance = RouteAlgorithms.a_star(
        graph,
        start,
        end
    )

    if path:
        print("\nOptimal Route:")
        print(" -> ".join(path))

        print(
            f"Total Distance: {distance:.2f} km"
        )
    else:
        print("\nDestination is unreachable.")


def compare_algorithms(graph):
    print("\n========== DIJKSTRA vs A* ==========")

    start = input("Enter Start Location ID: ")
    end = input("Enter Destination Location ID: ")

    d_path, d_distance = RouteAlgorithms.dijkstra(
        graph,
        start,
        end
    )

    a_path, a_distance = RouteAlgorithms.a_star(
        graph,
        start,
        end
    )

    print("\n----- Dijkstra -----")

    if d_path:
        print("Route:", " -> ".join(d_path))
        print(
            f"Distance: {d_distance:.2f} km"
        )
    else:
        print("No route found.")

    print("\n----- A* -----")

    if a_path:
        print("Route:", " -> ".join(a_path))
        print(
            f"Distance: {a_distance:.2f} km"
        )
    else:
        print("No route found.")

    if d_distance == a_distance:
        print("\nResult: Both algorithms found the same distance.")
    else:
        print("\nResult: Different distances found.")


def schedule_deliveries():
    deliveries = [
        {
            "id": "C1",
            "customer": "Customer 1",
            "deadline": 5,
            "travel_time": 20,
            "distance": 10,
            "value": 500
        },
        {
            "id": "C2",
            "customer": "Customer 2",
            "deadline": 2,
            "travel_time": 15,
            "distance": 8,
            "value": 300
        },
        {
            "id": "C3",
            "customer": "Customer 3",
            "deadline": 8,
            "travel_time": 10,
            "distance": 15,
            "value": 700
        },
        {
            "id": "C4",
            "customer": "Customer 4",
            "deadline": 4,
            "travel_time": 8,
            "distance": 5,
            "value": 400
        }
    ]

    print("\n========== DELIVERY SCHEDULING ==========")

    print("\n1. Earliest Deadline First")
    print("2. Shortest Travel Time First")
    print("3. Value / Distance Ratio")

    choice = input("\nEnter choice: ")

    if choice == "1":

        result = DeliveryScheduler.earliest_deadline_first(
            deliveries.copy()
        )

        DeliveryScheduler.display_schedule(
            result,
            "EARLIEST DEADLINE FIRST"
        )

    elif choice == "2":

        result = DeliveryScheduler.shortest_travel_time_first(
            deliveries.copy()
        )

        DeliveryScheduler.display_schedule(
            result,
            "SHORTEST TRAVEL TIME FIRST"
        )

    elif choice == "3":

        result = DeliveryScheduler.value_distance_ratio(
            deliveries.copy()
        )

        print("\n========== VALUE / DISTANCE RATIO ==========")

        for delivery in result:
            print(
                f"{delivery['id']} -> "
                f"{delivery['customer']} | "
                f"Value = {delivery['value']} | "
                f"Distance = {delivery['distance']} km | "
                f"Ratio = {delivery['ratio']:.2f}"
            )

    else:
        print("Invalid choice.")


def optimize_loading():
    deliveries = [
        {
            "id": "C1",
            "value": 500,
            "weight": 10
        },
        {
            "id": "C2",
            "value": 300,
            "weight": 8
        },
        {
            "id": "C3",
            "value": 700,
            "weight": 15
        },
        {
            "id": "C4",
            "value": 400,
            "weight": 5
        }
    ]

    capacity = 20
    selected = []
    remaining_capacity = capacity

    deliveries.sort(
        key=lambda x: x["value"] / x["weight"],
        reverse=True
    )

    total_value = 0

    for delivery in deliveries:

        if delivery["weight"] <= remaining_capacity:

            selected.append(delivery)

            remaining_capacity -= delivery["weight"]

            total_value += delivery["value"]

    print("\n========== VEHICLE LOADING OPTIMIZATION ==========")

    print(
        f"Vehicle Capacity: {capacity} kg"
    )

    print("\nSelected Deliveries:")

    for delivery in selected:
        print(
            f"{delivery['id']} | "
            f"Value = {delivery['value']} | "
            f"Weight = {delivery['weight']} kg"
        )

    print(
        f"\nTotal Value: {total_value}"
    )

    print(
        f"Remaining Capacity: "
        f"{remaining_capacity} kg"
    )


def visualize_network(graph):
    DeliveryVisualizer.show_network(
        graph
    )


def visualize_route(graph):
    start = input("Enter Start Location ID: ")
    end = input("Enter Destination Location ID: ")

    path, distance = RouteAlgorithms.dijkstra(
        graph,
        start,
        end
    )

    if path:
        print(
            "\nRoute:",
            " -> ".join(path)
        )

        print(
            f"Distance: {distance:.2f} km"
        )

        DeliveryVisualizer.show_optimal_route(
            graph,
            path
        )

    else:
        print("Destination is unreachable.")


def display_complexity():
    print("\n")
    print("=" * 75)
    print("             TIME & SPACE COMPLEXITY")
    print("=" * 75)

    print(
        "\nDijkstra:"
    )
    print(
        "Time Complexity  : O((V + E) log V)"
    )
    print(
        "Space Complexity : O(V + E)"
    )

    print(
        "\nA*:"
    )
    print(
        "Time Complexity  : O((V + E) log V)"
    )
    print(
        "Space Complexity : O(V + E)"
    )

    print(
        "\nGraph Operations:"
    )
    print(
        "Add Location     : O(1)"
    )
    print(
        "Location Lookup  : O(1)"
    )
    print(
        "Add Edge         : O(degree)"
    )
    print(
        "Remove Edge      : O(degree)"
    )

    print(
        "\nScheduling:"
    )
    print(
        "EDF              : O(n log n)"
    )
    print(
        "Shortest Time    : O(n log n)"
    )
    print(
        "Value/Distance   : O(n log n)"
    )

    print(
        "\nBenchmarking:"
    )
    print(
        "Runtime measured using time.perf_counter()"
    )


def main():

    graph = create_sample_graph()

    while True:

        display_header()

        print("\n1. Add Delivery Location")
        print("2. Remove Delivery Location")
        print("3. Add Road / Edge")
        print("4. Remove Road / Edge")
        print("5. Display Delivery Network")
        print("6. Find Shortest Route - Dijkstra")
        print("7. Find Route - A*")
        print("8. Compare Dijkstra and A*")
        print("9. Schedule Deliveries")
        print("10. Optimize Vehicle Loading")
        print("11. Run Performance Benchmark")
        print("12. Run Validation Test Cases")
        print("13. Visualize Delivery Network")
        print("14. Visualize Optimal Route")
        print("15. Generate Scalability Chart")
        print("16. Display Time & Space Complexity")
        print("17. Exit")

        choice = input(
            "\nEnter your choice: "
        )

        if choice == "1":
            add_location(graph)

        elif choice == "2":
            remove_location(graph)

        elif choice == "3":
            add_road(graph)

        elif choice == "4":
            remove_road(graph)

        elif choice == "5":
            graph.display_locations()
            graph.display_graph()

        elif choice == "6":
            find_dijkstra_route(graph)

        elif choice == "7":
            find_a_star_route(graph)

        elif choice == "8":
            compare_algorithms(graph)

        elif choice == "9":
            schedule_deliveries()

        elif choice == "10":
            optimize_loading()

        elif choice == "11":
            Benchmarking.run_benchmark()

        elif choice == "12":
            ValidationTests.run_all_tests()

        elif choice == "13":
            visualize_network(graph)

        elif choice == "14":
            visualize_route(graph)

        elif choice == "15":

            results = Benchmarking.run_benchmark()

            DeliveryVisualizer.show_scalability_chart(
                results
            )

        elif choice == "16":
            display_complexity()

        elif choice == "17":
            print("\nThank you for using Smart Delivery Route Optimization System.")
            print("Project completed by Sheetal.")
            break

        else:
            print("\nInvalid choice. Please try again.")


if __name__ == "__main__":
    main()