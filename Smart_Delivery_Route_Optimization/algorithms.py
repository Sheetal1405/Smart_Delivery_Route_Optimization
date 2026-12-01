import heapq
import math


class RouteAlgorithms:

    # ==================================================
    # DIJKSTRA ALGORITHM
    # ==================================================
    @staticmethod
    def dijkstra(graph, start, end):

        if start not in graph.graph:
            return None, math.inf

        if end not in graph.graph:
            return None, math.inf

        # Distance dictionary
        distances = {
            node: math.inf
            for node in graph.graph
        }

        distances[start] = 0

        # Previous node for path reconstruction
        previous = {
            node: None
            for node in graph.graph
        }

        # Min Heap
        priority_queue = [(0, start)]

        while priority_queue:

            current_distance, current_node = heapq.heappop(
                priority_queue
            )

            # Ignore outdated heap entries
            if current_distance > distances[current_node]:
                continue

            # Destination reached
            if current_node == end:
                break

            for neighbor, weight in graph.get_neighbors(
                    current_node
            ):

                new_distance = current_distance + weight

                if new_distance < distances[neighbor]:

                    distances[neighbor] = new_distance
                    previous[neighbor] = current_node

                    heapq.heappush(
                        priority_queue,
                        (new_distance, neighbor)
                    )

        if distances[end] == math.inf:
            return None, math.inf

        path = RouteAlgorithms.reconstruct_path(
            previous,
            start,
            end
        )

        return path, distances[end]

    # ==================================================
    # A* ALGORITHM
    # ==================================================
    @staticmethod
    def a_star(graph, start, end):

        if start not in graph.graph:
            return None, math.inf

        if end not in graph.graph:
            return None, math.inf

        g_score = {
            node: math.inf
            for node in graph.graph
        }

        g_score[start] = 0

        previous = {
            node: None
            for node in graph.graph
        }

        # f(n) = g(n) + h(n)
        f_score = {
            node: math.inf
            for node in graph.graph
        }

        f_score[start] = graph.euclidean_distance(
            start,
            end
        )

        priority_queue = [
            (f_score[start], start)
        ]

        visited = set()

        while priority_queue:

            current_f, current_node = heapq.heappop(
                priority_queue
            )

            if current_node in visited:
                continue

            visited.add(current_node)

            if current_node == end:
                break

            for neighbor, weight in graph.get_neighbors(
                    current_node
            ):

                tentative_g = (
                    g_score[current_node] + weight
                )

                if tentative_g < g_score[neighbor]:

                    previous[neighbor] = current_node
                    g_score[neighbor] = tentative_g

                    heuristic = graph.euclidean_distance(
                        neighbor,
                        end
                    )

                    f_score[neighbor] = (
                        tentative_g + heuristic
                    )

                    heapq.heappush(
                        priority_queue,
                        (
                            f_score[neighbor],
                            neighbor
                        )
                    )

        if g_score[end] == math.inf:
            return None, math.inf

        path = RouteAlgorithms.reconstruct_path(
            previous,
            start,
            end
        )

        return path, g_score[end]

    # ==================================================
    # PATH RECONSTRUCTION
    # ==================================================
    @staticmethod
    def reconstruct_path(previous, start, end):

        path = []
        current = end

        while current is not None:
            path.append(current)

            if current == start:
                break

            current = previous[current]

        path.reverse()

        if not path or path[0] != start:
            return None

        return path