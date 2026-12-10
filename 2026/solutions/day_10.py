from collections import deque


def bfs(region, start, size):
    queue = deque([(start, 0)])
    visited = {start}

    # Find the shortest path to the shelter
    while queue:
        index, distance = queue.popleft()

        if region[index] == "S":
            return distance

        # Visit all reachable, unvisited neighbors
        for neighbor in get_neighbors(region, index, size):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))

    return None


def get_neighbors(region, index, size):
    neighbors = []

    # Check vertical boundaries
    if index >= size:
        neighbors.append(index - size)

    if index + size < len(region):
        neighbors.append(index + size)

    # Check horizontal boundaries
    if index % size != 0:
        neighbors.append(index - 1)

    if index % size != size - 1:
        neighbors.append(index + 1)

    # Exclude walls
    return [i for i in neighbors if region[i] != "#"]


def get_regions(data):
    regions = []
    region = []

    # Separate regions by empty lines
    for row in data:
        if row == "":
            if region:
                regions.append(region)
                region = []
        else:
            region.append(row)

    # Include the last region
    if region:
        regions.append(region)

    return regions


def split_region(region):
    # Find columns consisting entirely of walls
    divide_index = [
        i for i in range(len(region[0]))
        if all(row[i] == "#" for row in region)
    ]

    mazes = []

    # Extract individual mazes between consecutive walls
    for left, right in zip(divide_index, divide_index[1:]):
        size = right - left - 1

        if size == 0:
            continue

        # Flatten the maze and store its width
        maze = "".join(row[left + 1:right] for row in region)
        mazes.append((maze, size))

    return mazes


def part_one(data):
    result = 1

    for region in get_regions(data):
        # Sum the shortest paths of all robots in the region
        total = sum(
            bfs(maze, maze.index("@"), size)
            for maze, size in split_region(region)
        )

        # Multiply the results of individual regions
        result *= total

    return result