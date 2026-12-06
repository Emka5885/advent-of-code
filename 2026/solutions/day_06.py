from collections import deque


def init_graph(data):
    lights = {}

    # Build an undirected graph
    for row in data:
        light, neighbors = row.split("-")
        light = int(light)

        for n in neighbors.split(","):
            n = int(n)
            lights.setdefault(n, []).append(light)

            lights.setdefault(light, []).append(n)

    return lights


def bfs(start, lights):
    distances = {start: 0}
    queue = deque([start])

    while queue:
        current = queue.popleft()

        # Calculate distances to unvisited lights
        for light in lights[current]:
            if light not in distances:
                distances[light] = distances[current] + 1
                queue.append(light)

    return distances


def manhattan_distance(point1, point2):
    return sum(abs(a - b) for a, b in zip(point1, point2))


def part_one(data):
    lights = {}

    # Build an undirected graph
    for row in data:
        light, neighbors = row.split("-")
        light = int(light)

        for n in neighbors.split(","):
            n = int(n)
            lights.setdefault(n, []).append(light)

            lights.setdefault(light, []).append(n)

    # Find corners (lights with exactly two neighbors)
    corners = [
        light for light, neighbors in lights.items()
        if len(neighbors) == 2
    ]

    # Calculate shortest distances from each corner
    distances = {corner: bfs(corner, lights) for corner in corners}

    # Find the light at the same distance from all corners
    for light, path in distances[corners[0]].items():
        if all(distances[corner][light] == path for corner in corners):
            return light

    return None


def part_two_solution(data, three_lights, considered_lamp):
    lights = init_graph(data)

    distances = {light: bfs(light, lights) for light in three_lights}

    corners = [
        light for light, neighbors in lights.items()
        if len(neighbors) == 2
    ]

    left_corner_distance = sum(three_lights[2]) - sum(three_lights[1])
    left_corner = None

    for corner in corners:
        difference = distances[2][corner] - distances[1][corner]

        if difference == left_corner_distance:
            left_corner = corner
            break

    corner_distances = bfs(left_corner, lights)
    difference = corner_distances[considered_lamp] - corner_distances[1]

    distance = distances[1][considered_lamp]
    x, y = three_lights[1]
    check = x + y + difference

    for x1 in range(x - distance, x + distance + 1):
        for y1 in range(y - distance, y + distance + 1):
            point = (x1, y1)
            if all(manhattan_distance(point, three_lights[light]) == distances[light][considered_lamp] for light in three_lights):

                if sum(point) == check:
                    return point

    return None


def part_two(data):
    three_lights = {
        1: (47, 30),
        2: (29, 59),
        3: (56, 35)
    }
    return part_two_solution(data, three_lights, considered_lamp=2026)


def part_two_test(data):
    three_lights = {
        1: (11, 20),
        2: (10, 22),
        3: (12, 20)
    }
    return part_two_solution(data, three_lights, considered_lamp=7)