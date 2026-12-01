import matplotlib.pyplot as plt
import networkx as nx


class DeliveryVisualizer:

    @staticmethod
    def show_network(graph):
        G = nx.DiGraph()

        # Add nodes
        for node, details in graph.locations.items():
            G.add_node(
                node,
                label=details["name"],
                pos=(details["x"], details["y"])
            )

        # Add edges
        for source in graph.graph:
            for destination, distance in graph.graph[source]:
                G.add_edge(
                    source,
                    destination,
                    weight=distance
                )

        if len(G.nodes) == 0:
            print("\nNo locations available for visualization.")
            return

        positions = nx.get_node_attributes(G, "pos")

        plt.figure(figsize=(10, 7))

        nx.draw(
            G,
            positions,
            with_labels=True,
            node_size=1800,
            font_size=10,
            arrows=True
        )

        edge_labels = nx.get_edge_attributes(
            G,
            "weight"
        )

        nx.draw_networkx_edge_labels(
            G,
            positions,
            edge_labels=edge_labels
        )

        plt.title("Smart Delivery Network")
        plt.xlabel("X Coordinate")
        plt.ylabel("Y Coordinate")
        plt.grid(True)

        plt.show()

    @staticmethod
    def show_optimal_route(graph, path):
        if not path:
            print("\nNo route available for visualization.")
            return

        G = nx.DiGraph()

        # Add all locations
        for node, details in graph.locations.items():
            G.add_node(
                node,
                pos=(details["x"], details["y"])
            )

        # Add all roads
        for source in graph.graph:
            for destination, distance in graph.graph[source]:
                G.add_edge(
                    source,
                    destination,
                    weight=distance
                )

        positions = nx.get_node_attributes(G, "pos")

        plt.figure(figsize=(10, 7))

        # Draw complete network
        nx.draw(
            G,
            positions,
            with_labels=True,
            node_size=1200,
            font_size=10,
            arrows=True
        )

        # Create route edges
        route_edges = []

        for i in range(len(path) - 1):
            route_edges.append(
                (path[i], path[i + 1])
            )

        # Highlight optimal route
        nx.draw_networkx_edges(
            G,
            positions,
            edgelist=route_edges,
            width=4,
            arrows=True
        )

        # Highlight route nodes
        nx.draw_networkx_nodes(
            G,
            positions,
            nodelist=path,
            node_size=1800
        )

        route_labels = {}

        for i, node in enumerate(path):
            route_labels[node] = f"{node}\nStep {i + 1}"

        nx.draw_networkx_labels(
            G,
            positions,
            labels=route_labels
        )

        total_distance = 0

        for i in range(len(path) - 1):
            source = path[i]
            destination = path[i + 1]

            for neighbor, distance in graph.get_neighbors(source):
                if neighbor == destination:
                    total_distance += distance
                    break

        plt.title(
            f"Optimal Delivery Route | "
            f"Distance = {total_distance} km"
        )

        plt.xlabel("X Coordinate")
        plt.ylabel("Y Coordinate")
        plt.grid(True)

        plt.show()

    @staticmethod
    def show_scalability_chart(results):
        if not results:
            print("\nNo benchmark results available.")
            return

        nodes = [
            result["nodes"]
            for result in results
        ]

        dijkstra_times = [
            result["dijkstra"]
            for result in results
        ]

        a_star_times = [
            result["a_star"]
            for result in results
        ]

        plt.figure(figsize=(10, 6))

        plt.plot(
            nodes,
            dijkstra_times,
            marker="o",
            label="Dijkstra"
        )

        plt.plot(
            nodes,
            a_star_times,
            marker="o",
            label="A*"
        )

        plt.title(
            "Algorithm Runtime Scalability"
        )

        plt.xlabel(
            "Number of Nodes"
        )

        plt.ylabel(
            "Runtime (seconds)"
        )

        plt.legend()
        plt.grid(True)

        plt.show()