import random
import time
from graph import DeliveryGraph
from algorithms import RouteAlgorithms


class Benchmarking:

    # ==================================================
    # CREATE RANDOM GRAPH
    # ==================================================
    @staticmethod
    def create_graph(number_of_nodes):

        graph = DeliveryGraph()

        # Add nodes
        for i in range(number_of_nodes):

            node_id = f"N{i}"

            graph.add_location(
                node_id,
                f"Location {i}",
                random.randint(0, 100),
                random.randint(0, 100)
            )

        # Add edges
        for i in range(number_of_nodes - 1):

            source = f"N{i}"
            destination = f"N{i + 1}"

            distance = random.randint(1, 100)

            graph.add_edge(
                source,
                destination,
                distance
            )

        # Add some additional edges
        extra_edges = number_of_nodes // 2

        for _ in range(extra_edges):

            source = f"N{random.randint(0, number_of_nodes - 2)}"
            destination = f"N{random.randint(1, number_of_nodes - 1)}"

            if source != destination:

                distance = random.randint(1, 100)

                graph.add_edge(
                    source,
                    destination,
                    distance
                )

        return graph

    # ==================================================
    # BENCHMARK DIJKSTRA
    # ==================================================
    @staticmethod
    def benchmark_dijkstra(graph):

        start = time.perf_counter()

        RouteAlgorithms.dijkstra(
            graph,
            "N0",
            f"N{len(graph.graph) - 1}"
        )

        end = time.perf_counter()

        return end - start

    # ==================================================
    # BENCHMARK A*
    # ==================================================
    @staticmethod
    def benchmark_a_star(graph):

        start = time.perf_counter()

        RouteAlgorithms.a_star(
            graph,
            "N0",
            f"N{len(graph.graph) - 1}"
        )

        end = time.perf_counter()

        return end - start

    # ==================================================
    # RUN COMPLETE BENCHMARK
    # ==================================================
    @staticmethod
    def run_benchmark():

        sizes = [10, 50, 200, 500]

        results = []

        print("\n")
        print("=" * 75)
        print("PERFORMANCE BENCHMARK")
        print("=" * 75)

        print(
            f"{'Nodes':<15}"
            f"{'Dijkstra (sec)':<25}"
            f"{'A* (sec)':<20}"
        )

        print("-" * 75)

        for size in sizes:

            graph = Benchmarking.create_graph(size)

            dijkstra_time = (
                Benchmarking.benchmark_dijkstra(graph)
            )

            a_star_time = (
                Benchmarking.benchmark_a_star(graph)
            )

            results.append(
                {
                    "nodes": size,
                    "dijkstra": dijkstra_time,
                    "a_star": a_star_time
                }
            )

            print(
                f"{size:<15}"
                f"{dijkstra_time:<25.8f}"
                f"{a_star_time:<20.8f}"
            )

        print("=" * 75)

        return results