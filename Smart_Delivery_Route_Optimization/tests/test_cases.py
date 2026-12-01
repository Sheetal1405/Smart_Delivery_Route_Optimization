import sys
import os

sys.path.append(
    os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )
)

from graph import DeliveryGraph
from algorithms import RouteAlgorithms

def test_add_location():
    graph = DeliveryGraph()

    result, message = graph.add_location(
        "D1",
        "Main Depot"
    )

    assert result is True
    assert graph.location_exists("D1")


def test_duplicate_location():
    graph = DeliveryGraph()

    graph.add_location(
        "D1",
        "Main Depot"
    )

    result, message = graph.add_location(
        "D1",
        "Another Depot"
    )

    assert result is False


def test_add_valid_edge():
    graph = DeliveryGraph()

    graph.add_location("D1", "Depot")
    graph.add_location("C1", "Customer")

    result, message = graph.add_edge(
        "D1",
        "C1",
        10
    )

    assert result is True


def test_negative_edge_rejected():
    graph = DeliveryGraph()

    graph.add_location("D1", "Depot")
    graph.add_location("C1", "Customer")

    result, message = graph.add_edge(
        "D1",
        "C1",
        -5
    )

    assert result is False


def test_dijkstra_shortest_path():
    graph = DeliveryGraph()

    graph.add_location("D1", "Depot")
    graph.add_location("H1", "Hub")
    graph.add_location("C1", "Customer")

    graph.add_edge("D1", "H1", 5)
    graph.add_edge("H1", "C1", 4)
    graph.add_edge("D1", "C1", 15)

    path, distance = RouteAlgorithms.dijkstra(
        graph,
        "D1",
        "C1"
    )

    assert path == ["D1", "H1", "C1"]
    assert distance == 9


def test_unreachable_destination():
    graph = DeliveryGraph()

    graph.add_location("D1", "Depot")
    graph.add_location("C1", "Customer")

    path, distance = RouteAlgorithms.dijkstra(
        graph,
        "D1",
        "C1"
    )

    assert path is None


def test_single_node():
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

    assert path == ["D1"]
    assert distance == 0


def test_remove_location():
    graph = DeliveryGraph()

    graph.add_location(
        "D1",
        "Main Depot"
    )

    result, message = graph.remove_location("D1")

    assert result is True
    assert graph.location_exists("D1") is False


def test_remove_edge():
    graph = DeliveryGraph()

    graph.add_location("D1", "Depot")
    graph.add_location("C1", "Customer")

    graph.add_edge(
        "D1",
        "C1",
        10
    )

    result, message = graph.remove_edge(
        "D1",
        "C1"
    )

    assert result is True


def test_a_star():
    graph = DeliveryGraph()

    graph.add_location(
        "D1",
        "Depot",
        0,
        0
    )

    graph.add_location(
        "H1",
        "Hub",
        3,
        4
    )

    graph.add_location(
        "C1",
        "Customer",
        6,
        8
    )

    graph.add_edge("D1", "H1", 5)
    graph.add_edge("H1", "C1", 5)

    path, distance = RouteAlgorithms.a_star(
        graph,
        "D1",
        "C1"
    )

    assert path == ["D1", "H1", "C1"]
    assert distance == 10