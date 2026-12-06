def bfs(start, lights):
    visited = set()
    distances = {start: 0}
    queue = [start]

    while queue:
        current = queue.pop(0)
        if current not in visited:
            visited.add(current)

            for light in lights[current]:
                if light not in distances:
                    distances[light] = distances[current] + 1
                queue.append(light)

    return distances



def part_one(data):
    lights = {}
    for row in data:
        light, neighbors = row.split("-")
        if int(light) not in lights:
            lights[int(light)] = []

        for n in neighbors.split(","):
            if int(n) not in lights:
                lights[int(n)] = []
            lights[int(n)].append(int(light))

            lights[int(light)].append(int(n))

    corners = [corner for corner in lights.keys() if len(lights[corner]) == 2]
    distances = {corner: bfs(corner, lights) for corner in corners}

    middle = None
    for light in distances[corners[0]]:
        path = distances[corners[0]][light]
        middle = light

        for i in range(1, 4):
            if distances[corners[i]][light] != path:
                middle = None

        if middle is not None:
            break

    return middle