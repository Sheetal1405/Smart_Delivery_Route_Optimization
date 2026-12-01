from graph import DeliveryGraph
from algorithms import RouteAlgorithms


class ValidationTests:

    @staticmethod
    def standard_graph_test():
        print("\n[TEST 1] Standard Graph")

        graph = DeliveryGraph()

        graph.add_location("D1", "Depot", 0, 0)
        graph.add_location("H1", "Hub 1", 3, 4)
        graph.add_location("C1", "Customer", 8, 3)

        graph.add_edge("D1", "H1", 5)
        graph.add_edge("H1", "C1", 6)

        path, distance = RouteAlgorithms.dijkstra(
            graph,
            "D1",
            "C1"
        )

        if path and distance == 11:
            print("PASS")
            print("Route:", " -> ".join(path))
            print("Distance:", distance, "km")
        else:
            print("FAIL")

    @staticmethod
    def unreachable_test():
        print("\n[TEST 2] Unreachable Node")

        graph = DeliveryGraph()

        graph.add_location("D1", "Depot")
        graph.add_location("C1", "Customer")

        path, distance = RouteAlgorithms.dijkstra(
            graph,
            "D1",
            "C1"
        )

        if path is None:
            print("PASS")
            print("Destination is unreachable.")
        else:
            print("FAIL")

    @staticmethod
    def invalid_weight_test():
        print("\n[TEST 3] Invalid / Negative Weight")

        graph = DeliveryGraph()

        graph.add_location("D1", "Depot")
        graph.add_location("C1", "Customer")

        result, message = graph.add_edge(
            "D1",
            "C1",
            -10
        )

        if result is False:
            print("PASS")
            print("Message:", message)
        else:
            print("FAIL")

    @staticmethod
    def single_node_test():
        print("\n[TEST 4] Single Node Graph")

        graph = DeliveryGraph()

        graph.add_location(
            "D1",
            "Main Depot"
        )

        path, distance = RouteAlgorithms.dijkstra(
            graph,
            "D1",
            "D1"
        )

        if path == ["D1"] and distance == 0:
            print("PASS")
            print("Route:", path)
            print("Distance:", distance)
        else:
            print("FAIL")

    @staticmethod
    def dense_graph_test():
        print("\n[TEST 5] Dense Graph")

        graph = DeliveryGraph()

        for i in range(5):
            graph.add_location(
                f"N{i}",
                f"Location {i}",
                i * 2,
                i * 2
            )

        # Add many edges
        for i in range(5):
            for j in range(5):
                if i != j:
                    graph.add_edge(
                        f"N{i}",
                        f"N{j}",
                        i + j + 1
                    )

        path, distance = RouteAlgorithms.dijkstra(
            graph,
            "N0",
            "N4"
        )

        if path:
            print("PASS")
            print("Route:", " -> ".join(path))
            print("Distance:", distance)
        else:
            print("FAIL")

    @staticmethod
    def run_all_tests():

        print("\n")
        print("=" * 60)
        print("       VALIDATION TEST SUITE")
        print("=" * 60)

        ValidationTests.standard_graph_test()
        ValidationTests.unreachable_test()
        ValidationTests.invalid_weight_test()
        ValidationTests.single_node_test()
        ValidationTests.dense_graph_test()

        print("\n")
        print("=" * 60)
        print("       VALIDATION COMPLETED")
        print("=" * 60)