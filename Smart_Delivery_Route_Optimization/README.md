## Smart Delivery Route Optimization System

A Python-based intelligent delivery route optimization system that uses graph data structures, shortest-path algorithms, greedy scheduling techniques, benchmarking, validation, and visualization to improve delivery planning and route selection.

---


## Student Details

**Name:** Sheetal  
**Class:** MCA AI & ML  
**Roll No.:** 2601940062  

---


## 1. Project Overview

The **Smart Delivery Route Optimization System** is a menu-driven Python application developed to solve common logistics and delivery planning problems.

The system represents delivery locations as nodes and roads as weighted edges in a graph. It provides efficient route calculation using **Dijkstra's Algorithm** and **A\***, along with delivery scheduling and vehicle loading optimization.

The application also provides performance benchmarking, validation test cases, and graphical visualization of the delivery network and algorithm performance.

The complete system is integrated into a **single interactive command-line application**.

---


## 2. Problem Statement

Delivery companies need to select efficient routes between warehouses, hubs, and customer locations.

A poorly selected route can result in:

- Increased travel distance
- Higher fuel consumption
- Longer delivery time
- Delayed deliveries
- Inefficient vehicle usage
- Increased operational cost

This project provides a computational solution by representing the delivery network as a weighted graph and applying suitable algorithms to determine efficient routes and delivery schedules.

---


## 3. Project Objectives

The main objectives of the project are:

1. To represent a delivery network using a weighted graph.
2. To store locations using efficient data structures.
3. To support dynamic addition and removal of delivery locations.
4. To support dynamic addition and removal of roads.
5. To find shortest routes using Dijkstra's Algorithm.
6. To find efficient routes using A*.
7. To compare Dijkstra and A* results.
8. To schedule deliveries using greedy strategies.
9. To optimize vehicle loading based on delivery value and weight.
10. To benchmark algorithm performance for different graph sizes.
11. To validate the system using multiple test scenarios.
12. To visualize the delivery network and optimal routes.
13. To generate runtime scalability charts.
14. To analyze time and space complexity.

---


## 4. Key Features

## 4.1 Delivery Location Management

The system allows users to:

- Add a new delivery location
- Remove an existing location
- Display all delivery locations
- Store location coordinates
- Search locations using unique IDs

---


## 4.2 Road / Edge Management

The system allows users to:

- Add roads between locations
- Remove existing roads
- Store distance as edge weight
- Reject invalid or negative distances
- Display the complete delivery network

---


## 4.3 Shortest Route Calculation

The system provides two route-finding algorithms:


### Dijkstra's Algorithm

Dijkstra's Algorithm is used to find the shortest path from a source location to a destination location.

A **min-heap priority queue** is used to efficiently select the next location with the smallest known distance.

### A* Algorithm

A* combines:

- Actual cost from the source
- Heuristic estimated cost to the destination

This helps in efficient route searching when suitable coordinate information is available.

---


## 5. System Architecture

The project follows a modular architecture.

```text
                    SMART DELIVERY ROUTE
                    OPTIMIZATION SYSTEM
                            |
                            |
                      main.py
                    Main Controller
                            |
       ------------------------------------------------
       |          |           |          |           |
     graph.py  algorithms.py scheduling  benchmarking
       |          |           |          |
   Graph      Dijkstra/A*   Greedy      Performance
   Management Algorithms    Scheduling  Measurement
                                             |
                                             |
                                      visualization.py
                                             |
                                      Graphical Output

                            |
                       validation.py
                            |
                     Test & Validation
```

Each module performs a specific responsibility, making the system easier to understand, test, and maintain.

---


## 6. Project Modules

## 6.1 main.py

`main.py` is the main controller of the application.

It provides the interactive menu and connects all other modules.

Main responsibilities:

- Display application menu
- Accept user input
- Call graph operations
- Call route algorithms
- Run scheduling
- Run benchmarking
- Run validation
- Launch visualizations
- Display complexity information

---


## 6.2 graph.py

`graph.py` contains the `DeliveryGraph` class.

It manages:

- Locations
- Coordinates
- Graph nodes
- Graph edges
- Road distances
- Dynamic insertion
- Dynamic deletion
- Neighbor information

The graph is represented using an **adjacency list**.

---


## 6.3 algorithms.py

`algorithms.py` contains the `RouteAlgorithms` class.

It implements:

- Dijkstra's Algorithm
- A* Algorithm
- Path reconstruction

The module uses `heapq` as a min-heap priority queue.

---


## 6.4 scheduling.py

`scheduling.py` contains the `DeliveryScheduler` class.

It implements:

- Earliest Deadline First
- Shortest Travel Time First
- Value / Distance Ratio

These techniques help prioritize deliveries according to different business requirements.

---


## 6.5 benchmarking.py

`benchmarking.py` is responsible for performance measurement.

It:

- Generates test graphs
- Runs Dijkstra
- Runs A*
- Measures execution time
- Uses `time.perf_counter()`
- Compares runtime for different graph sizes

Benchmark sizes include:

- 10 nodes
- 50 nodes
- 200 nodes
- 500 nodes

---


## 6.6 visualization.py

`visualization.py` provides graphical representations using:

- Matplotlib
- NetworkX

It generates:

1. Delivery network visualization
2. Optimal route visualization
3. Runtime scalability chart

---


## 6.7 validation.py

`validation.py` contains validation and test scenarios.

It checks:

- Standard graph
- Unreachable destination
- Invalid / negative edge weight
- Single-node graph
- Dense graph

---


## 7. Data Structures Used

## 7.1 Dictionary

Dictionaries are used to store location information.

Example:

```text
Location ID → Location Details
```

Average lookup complexity:

```text
O(1)
```

This provides efficient location identification.

---


## 7.2 Adjacency List

The delivery network is represented using an adjacency list.

Example:

```text
D1 → H1 (5 km)
D1 → H2 (9 km)
H1 → H2 (6 km)
```

The adjacency list is memory-efficient for sparse graphs.

---


## 7.3 List

Lists are used for:

- Location IDs
- Graph edges
- Routes
- Delivery schedules
- Test data

---


## 7.4 Min Heap

A min heap is used as the priority queue in Dijkstra and A*.

Python's built-in:

```python
heapq
```

module is used for heap operations.

---


## 8. Algorithms Implemented

## 8.1 Dijkstra's Algorithm

Dijkstra's Algorithm finds the shortest path from a source node to a destination node in a weighted graph with non-negative edge weights.

### Working

1. Set source distance to 0.
2. Set all other distances to infinity.
3. Insert source into the priority queue.
4. Select the node with the smallest distance.
5. Examine its neighboring nodes.
6. Update distances if a shorter route is found.
7. Continue until the destination is reached.
8. Reconstruct the shortest path.

### Complexity

**Time Complexity:**

```text
O((V + E) log V)
```

**Space Complexity:**

```text
O(V + E)
```

Where:

- `V` = Number of vertices
- `E` = Number of edges

---

## 9. A* Algorithm

A* is a heuristic-based pathfinding algorithm.

It uses:

```text
f(n) = g(n) + h(n)
```

Where:

- `g(n)` = Actual cost from the source
- `h(n)` = Estimated cost to the destination
- `f(n)` = Total estimated cost

The project uses location coordinates for calculating the heuristic distance.

### Complexity

For the implementation used in this project, the general upper-bound discussion is:

**Time Complexity:**

```text
O((V + E) log V)
```

**Space Complexity:**

```text
O(V + E)
```

---


## 10. Delivery Scheduling

The system provides multiple scheduling strategies.

## 10.1 Earliest Deadline First

Deliveries are sorted according to their deadlines.

The delivery with the earliest deadline is processed first.

Example:

```text
C2 → Deadline 2
C4 → Deadline 4
C1 → Deadline 5
C3 → Deadline 8
```

### Complexity

```text
O(n log n)
```

---


## 10.2 Shortest Travel Time First

Deliveries are arranged according to travel time.

Deliveries requiring less travel time are prioritized.

### Complexity

```text
O(n log n)
```

---


## 10.3 Value / Distance Ratio

The system calculates:

```text
Value / Distance
```

Deliveries with higher value per unit distance receive higher priority.

### Complexity

```text
O(n log n)
```

---


## 11. Vehicle Loading Optimization

The project also provides a greedy vehicle-loading strategy.

Each delivery contains:

- Delivery ID
- Delivery value
- Delivery weight

The system calculates:

```text
Value / Weight
```

and prioritizes deliveries with a higher value-to-weight ratio.

The vehicle capacity is then used to select suitable deliveries.

This approach is based on a greedy / knapsack-style strategy.

---


## 12. Benchmarking

Performance benchmarking is an important part of the project.

The system measures the execution time of route algorithms using:

```python
time.perf_counter()
```

### Benchmark Graph Sizes

```text
10 nodes
50 nodes
200 nodes
500 nodes
```

For each graph size, the system records:

- Dijkstra execution time
- A* execution time

The results are displayed in a runtime table.

Example:

```text
-----------------------------------------------------------
Nodes        Dijkstra (sec)       A* (sec)
-----------------------------------------------------------
10           0.0000               0.0000
50           0.0000               0.0000
200          0.0000               0.0000
500          0.0000               0.0000
-----------------------------------------------------------
```

Actual runtime values depend on the computer and execution environment.

---


## 13. Validation and Testing

The system includes multiple validation scenarios.

## Test Case 1 — Standard Graph

Checks whether the system can correctly find a route in a normal connected graph.

**Expected Result:** Shortest route is returned.

---


## Test Case 2 — Unreachable Destination

Tests a graph where the destination has no reachable path from the source.

**Expected Result:**

```text
Destination is unreachable.
```

---


## Test Case 3 — Negative Weight

Attempts to add a road with a negative distance.

**Expected Result:**

```text
Distance must be greater than zero.
```

Negative weights are rejected because Dijkstra's Algorithm requires non-negative edge weights.

---


## Test Case 4 — Single Node

Tests a graph containing only one node.

**Expected Result:**

```text
Route: ['D1']
Distance: 0
```

---


## Test Case 5 — Dense Graph

Tests a graph with a large number of connections between nodes.

**Expected Result:** The shortest route is successfully calculated.

---


## 14. Complexity Analysis

| Operation / Algorithm | Time Complexity | Space Complexity |
|---|---|---|
| Location Lookup | O(1) average | O(1) |
| Add Location | O(1) average | O(1) |
| Dijkstra | O((V+E) log V) | O(V+E) |
| A* | O((V+E) log V) | O(V+E) |
| EDF Scheduling | O(n log n) | O(n) |
| Shortest Travel Time | O(n log n) | O(n) |
| Value / Distance Ratio | O(n log n) | O(n) |
| Benchmarking | Depends on graph size | O(V+E) |
| Visualization | Depends on V and E | O(V+E) |

---


## 15. Time and Space Complexity Concepts

The project uses standard asymptotic analysis.

## Big-O

Big-O represents the upper-bound growth of an algorithm.

Example:

```text
O(n log n)
```

is commonly associated with efficient sorting algorithms.

## V and E

For graph algorithms:

```text
V = Number of vertices / locations
E = Number of edges / roads
```

---


## 16. Visualization

The system provides three major visual outputs.

## 16.1 Delivery Network

Displays:

- Delivery locations
- Roads
- Edge distances
- Network structure

---


## 16.2 Optimal Route

Displays:

- Source
- Destination
- Route sequence
- Optimal path
- Total route distance

---


## 16.3 Runtime Scalability Chart

Displays algorithm runtime against the number of graph nodes.

It compares:

```text
Dijkstra
A*
```

This helps analyze how execution time changes as the graph size increases.

---


## 17. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Dictionaries | Fast location lookup |
| Lists | Data storage |
| Adjacency List | Graph representation |
| `heapq` | Priority queue |
| Matplotlib | Graph and chart visualization |
| NetworkX | Network graph visualization |
| `time.perf_counter()` | Performance measurement |
| PyCharm | Development environment |

---


## 18. Installation Requirements

The project requires Python and the following external libraries:

```text
matplotlib
networkx
```

These are listed in:

```text
requirements.txt
```

Install them using:

```bash
python -m pip install -r requirements.txt
```

---


## 19. How to Run the Project

## Step 1 — Open Project

Open the following project in PyCharm:

```text
Smart_Delivery_Route_Optimization
```

---


## Step 2 — Open Terminal

In PyCharm:

```text
View → Tool Windows → Terminal
```

---


## Step 3 — Install Dependencies

Run:

```bash
python -m pip install -r requirements.txt
```

---


## Step 4 — Run Main Application

Open:

```text
main.py
```

Right-click and select:

```text
Run 'main'
```

---


## 20. Main Menu

The application provides the following options:

```text
1. Add Delivery Location
2. Remove Delivery Location
3. Add Road / Edge
4. Remove Road / Edge
5. Display Delivery Network
6. Find Shortest Route - Dijkstra
7. Find Route - A*
8. Compare Dijkstra and A*
9. Schedule Deliveries
10. Optimize Vehicle Loading
11. Run Performance Benchmark
12. Run Validation Test Cases
13. Visualize Delivery Network
14. Visualize Optimal Route
15. Generate Scalability Chart
16. Display Time & Space Complexity
17. Exit
```

---


## 21. Sample Route

A sample delivery network contains:

```text
D1 = Main Depot
H1 = Gurgaon Hub
H2 = Delhi Hub
C1 = Customer 1
C2 = Customer 2
```

Example route:

```text
D1 → H1 → H2 → C1
```

The system calculates the total route distance automatically.

---


## 22. Project Directory Structure

```text
Smart_Delivery_Route_Optimization/
│
├── main.py
│
├── graph.py
│
├── algorithms.py
│
├── scheduling.py
│
├── benchmarking.py
│
├── visualization.py
│
├── validation.py
│
├── requirements.txt
│
├── README.md
│
├── data/
│   └── delivery_data.json
│
└── tests/
    └── test_cases.py
```

---


## 23. Input Validation

The system validates several types of incorrect input.

Examples include:

- Duplicate location ID
- Unknown source location
- Unknown destination location
- Negative distance
- Zero distance
- Non-numeric distance
- Unreachable destination
- Invalid menu choice

This prevents invalid graph data from being added to the system.

---


## 24. Advantages of the System

The system provides the following benefits:

- Efficient route calculation
- Modular design
- Dynamic graph management
- Multiple scheduling strategies
- Performance analysis
- Error and input validation
- Graphical visualization
- Easy-to-use menu interface
- Practical application of DSA concepts

---


## 25. Limitations

The current project is an academic prototype.

It does not currently include:

- Real-time GPS traffic data
- Live road conditions
- Real-time vehicle tracking
- Weather-based route adjustment
- Multiple vehicle fleet optimization
- Live map APIs

These features can be added in future versions.

---


##26. Future Enhancements

The project can be extended with:

1. Real-time traffic information.
2. GPS integration.
3. Multiple vehicle route optimization.
4. Dynamic traffic-aware routing.
5. Delivery time prediction using Machine Learning.
6. Cloud-based deployment.
7. Database integration.
8. Web or mobile interface.
9. Real-time driver tracking.
10. Advanced vehicle routing algorithms.

---


## 27. Applications

The system can be useful in:

- E-commerce delivery
- Courier services
- Food delivery
- Warehouse logistics
- Supply chain management
- Fleet management
- Last-mile delivery
- Distribution networks

---


## 28. Learning Outcomes

This project demonstrates practical understanding of:

- Graph data structures
- Adjacency lists
- Dictionaries and hashing
- Priority queues
- Dijkstra's Algorithm
- A* Algorithm
- Greedy algorithms
- Knapsack-style optimization
- Time complexity
- Space complexity
- Performance benchmarking
- Software modularity
- Input validation
- Data visualization
- Python programming

---


## 29. Conclusion

The **Smart Delivery Route Optimization System** successfully demonstrates how data structures and algorithms can be applied to a practical logistics problem.

The project combines graph representation, shortest path algorithms, greedy scheduling, vehicle loading optimization, benchmarking, validation, and visualization within a single Python-based interactive application.

The modular architecture makes the system easier to maintain, test, and extend. The project also provides a practical demonstration of how algorithmic techniques can support efficient delivery planning and route optimization.

---


## 30. Author

**Sheetal**  
**MCA AI & ML**  
**Roll No.: 2601940062**

**Project:** Smart Delivery Route Optimization System
 
 
