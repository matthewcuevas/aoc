from collections import deque
from pathlib import Path


input_file = Path(__file__).parent / "input.txt"
input_values = input_file.read_text(encoding="utf-8").split()

neighbor_lists = {}
for value in input_values:
    vertex, neighbors = value.split("-")
    neighbor_lists[vertex] = set(neighbors.split(","))

graph = {}
for vertex, neighbors in neighbor_lists.items():
    for neighbor in neighbors:
        graph.setdefault(vertex, set()).add(neighbor)
        graph.setdefault(neighbor, set()).add(vertex)

corners = [
    vertex
    for vertex, neighbors in graph.items()
    if len(neighbors) == 2
]
print("Corners:", corners)


def distances(graph, start):
    queue = deque([start])
    distance = {start: 0}

    while queue:
        vertex = queue.popleft()

        for neighbor in graph[vertex]:
            if neighbor not in distance:
                distance[neighbor] = distance[vertex] + 1
                queue.append(neighbor)

    return distance


corner_distances = [
    distances(graph, corner)
    for corner in corners
]

center = min(
    graph,
    key=lambda vertex: max(
        distances_to_corner[vertex]
        for distances_to_corner in corner_distances
    ),
)
print("Center:", center) # Part One

def bfs(start):
    path, next = {start: 0}, {start: 0}
    while next:
        next = {
            vn: path.get(v, 0) + 1
            for v in next for vn in graph[v]
            if vn not in path
        }
        path |= next

    return path

def grid_position(vertex):
    row = (distance_to_a[vertex] + distance_to_b[vertex] - n + 1) // 2
    column = (distance_to_a[vertex] + distance_to_c[vertex] - n + 1) // 2
    return row, column


n = int(len(graph) ** 0.5)
corner_a = corners[0]
distance_to_a = bfs(corner_a)
corner_d = max(corners, key=distance_to_a.get)
corner_b, corner_c = [
    corner
    for corner in corners
    if corner not in (corner_a, corner_d)
]
distance_to_b = bfs(corner_b)
distance_to_c = bfs(corner_c)

seeds = {
    "1": (47, 30),
    "2": (29, 59),
    "3": (56, 35),
}

seed_grid_positions = {
    seed: grid_position(seed)
    for seed in seeds
}

# Solve for the transformation from grid coordinates to
# seed-coordinate coordinates.
seed_points = list(seeds.values())
grid_points = list(seed_grid_positions.values())

row1, column1 = grid_points[0]
row2, column2 = grid_points[1]
row3, column3 = grid_points[2]

point1, point2, point3 = seed_points

coefficient_a = row1 - row2
coefficient_b = column1 - column2
coefficient_c = row1 - row3
coefficient_d = column1 - column3
determinant = coefficient_a * coefficient_d - coefficient_b * coefficient_c

if determinant == 0:
    raise ValueError("The three seed coordinates are dependent")

point_difference_12 = (
    point1[0] - point2[0],
    point1[1] - point2[1],
)
point_difference_13 = (
    point1[0] - point3[0],
    point1[1] - point3[1],
)

# Row and column vectors for the coordinate transformation.
row_vector = tuple(
    (
        coefficient_d * point_difference_12[index]
        - coefficient_b * point_difference_13[index]
    ) // determinant
    for index in range(2)
)

column_vector = tuple(
    (
        coefficient_a * point_difference_13[index]
        - coefficient_c * point_difference_12[index]
    ) // determinant
    for index in range(2)
)

origin = tuple(
    point1[index]
    - row1 * row_vector[index]
    - column1 * column_vector[index]
    for index in range(2)
)


def coordinates(vertex):
    row, column = grid_position(vertex)

    return (
        origin[0] + row * row_vector[0] + column * column_vector[0],
        origin[1] + row * row_vector[1] + column * column_vector[1],
    )


print("2026:", coordinates("2026"))  # Part Two