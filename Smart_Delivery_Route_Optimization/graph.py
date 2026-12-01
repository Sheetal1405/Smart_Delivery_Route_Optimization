import math


class DeliveryGraph:
    def __init__(self):
        # Adjacency List
        # Example:
        # {
        #   "D1": {"H1": 10, "H2": 15},
        #   "H1": {"D1": 10}
        # }
        self.graph = {}

        # Hash table for O(1) location lookup
        self.locations = {}

        # List/array for storing location IDs
        self.location_array = []

    # --------------------------------------------------
    # ADD LOCATION
    # --------------------------------------------------
    def add_location(self, location_id, name, x=0, y=0):
        if location_id in self.locations:
            return False, "Location ID already exists."

        self.locations[location_id] = {
            "name": name,
            "x": x,
            "y": y
        }

        self.graph[location_id] = []
        self.location_array.append(location_id)

        return True, "Location added successfully."

    # --------------------------------------------------
    # REMOVE LOCATION
    # --------------------------------------------------
    def remove_location(self, location_id):
        if location_id not in self.locations:
            return False, "Location not found."

        # Remove all incoming edges
        for node in self.graph:
            self.graph[node] = [
                edge for edge in self.graph[node]
                if edge[0] != location_id
            ]

        # Remove node
        del self.graph[location_id]
        del self.locations[location_id]

        if location_id in self.location_array:
            self.location_array.remove(location_id)

        return True, "Location removed successfully."

    # --------------------------------------------------
    # ADD EDGE
    # --------------------------------------------------
    def add_edge(self, source, destination, distance):
        if source not in self.graph:
            return False, "Source location not found."

        if destination not in self.graph:
            return False, "Destination location not found."

        if distance <= 0:
            return False, "Distance must be greater than zero."

        # Prevent duplicate edge
        for node, weight in self.graph[source]:
            if node == destination:
                return False, "Edge already exists."

        self.graph[source].append((destination, distance))

        return True, "Road/edge added successfully."

    # --------------------------------------------------
    # REMOVE EDGE
    # --------------------------------------------------
    def remove_edge(self, source, destination):
        if source not in self.graph:
            return False, "Source location not found."

        original_length = len(self.graph[source])

        self.graph[source] = [
            edge for edge in self.graph[source]
            if edge[0] != destination
        ]

        if len(self.graph[source]) == original_length:
            return False, "Edge not found."

        return True, "Road/edge removed successfully."

    # --------------------------------------------------
    # DISPLAY LOCATIONS
    # --------------------------------------------------
    def display_locations(self):
        if not self.locations:
            print("\nNo locations available.")
            return

        print("\n========== DELIVERY LOCATIONS ==========")

        for location_id, details in self.locations.items():
            print(
                f"ID: {location_id} | "
                f"Name: {details['name']} | "
                f"Coordinates: ({details['x']}, {details['y']})"
            )

    # --------------------------------------------------
    # DISPLAY GRAPH
    # --------------------------------------------------
    def display_graph(self):
        if not self.graph:
            print("\nGraph is empty.")
            return

        print("\n========== DELIVERY NETWORK ==========")

        for source in self.graph:
            print(f"\n{source} ({self.locations[source]['name']})")

            if not self.graph[source]:
                print("  No outgoing roads")
            else:
                for destination, distance in self.graph[source]:
                    print(
                        f"  -> {destination} "
                        f"({self.locations[destination]['name']}) "
                        f"[{distance} km]"
                    )

    # --------------------------------------------------
    # GET NEIGHBORS
    # --------------------------------------------------
    def get_neighbors(self, node):
        return self.graph.get(node, [])

    # --------------------------------------------------
    # CHECK LOCATION
    # --------------------------------------------------
    def location_exists(self, location_id):
        return location_id in self.locations

    # --------------------------------------------------
    # GET COORDINATES
    # --------------------------------------------------
    def get_coordinates(self, location_id):
        if location_id not in self.locations:
            return None

        return (
            self.locations[location_id]["x"],
            self.locations[location_id]["y"]
        )

    # --------------------------------------------------
    # CALCULATE HEURISTIC DISTANCE
    # --------------------------------------------------
    def euclidean_distance(self, node1, node2):
        if node1 not in self.locations or node2 not in self.locations:
            return math.inf

        x1, y1 = self.get_coordinates(node1)
        x2, y2 = self.get_coordinates(node2)

        return math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)