from collections import deque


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