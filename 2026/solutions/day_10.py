from collections import deque
from heapq import heappush, heappop


def move(direction, region, index, size):
    new_index = index

    # Check vertical boundaries
    if direction == 'U' and index >= size:
        new_index = index - size

    if direction == 'D' and index + size < len(region):
        new_index = index + size

    # Check horizontal boundaries
    if direction == 'L' and index % size != 0:
        new_index = index - 1

    if direction == 'R' and index % size != size - 1:
        new_index = index + 1

    # Exclude walls
    return new_index if region[new_index] != "#" else index


def get_distances(maze, size):
    target = maze.index("S")

    # Start BFS from the shelter
    queue = deque([target])
    distances = {target: 0}

    # Calculate the shortest distance from every reachable tile
    while queue:
        index = queue.popleft()

        for direction in "DRUL":
            neighbor = move(direction, maze, index, size)

            # Store distances to previously unvisited tiles
            if neighbor not in distances:
                distances[neighbor] = distances[index] + 1
                queue.append(neighbor)

    return distances


def astar(mazes):
    # Find the initial and target positions of all robots
    starts = tuple(maze.index("@") for maze, _ in mazes)
    targets = tuple(maze.index("S") for maze, _ in mazes)

    # Precompute shortest distances to each shelter
    distances = [
        get_distances(maze, size)
        for maze, size in mazes
    ]

    # Estimate the remaining cost using the largest distance
    heuristic = lambda positions: max(
        table[i] for table, i in zip(distances, positions)
    )

    # Store states as (priority, distance, positions)
    queue = [(heuristic(starts), 0, starts)]
    visited = set()

    while queue:
        # Retrieve the state with the lowest estimated total cost
        _, distance, positions = heappop(queue)

        # Skip already processed states
        if positions in visited:
            continue

        visited.add(positions)

        # Check if all robots have reached their shelters
        if positions == targets:
            return distance

        # Apply the same instruction to every robot
        for direction in "DRUL":
            new_positions = tuple(
                move(direction, maze, index, size)
                for (maze, size), index in zip(mazes, positions)
            )
            
            # Calculate priority as f(n) = g(n) + h(n)
            if new_positions not in visited:
                priority = distance + 1 + heuristic(new_positions)
                heappush(queue, (priority, distance + 1, new_positions))

    return None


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
            get_distances(maze, size)[maze.index("@")]
            for maze, size in split_region(region)
        )

        # Multiply the results of individual regions
        result *= total

    return result


def part_two(data):
    result = 1

    for region in get_regions(data):
        mazes = split_region(region)

        # Find the minimum number of broadcast instructions
        total = astar(mazes)

        # Multiply the results of individual regions
        result *= total

    return result