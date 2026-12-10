from collections import deque


def bfs(mazes):
    starts = tuple(maze.index("@") for maze, size in mazes)
    targets = tuple(maze.index("S") for maze, size in mazes)

    queue = deque([(starts, 0)])
    visited = {starts}

    # Find the shortest sequence of instructions
    while queue:
        positions, distance = queue.popleft()

        if positions == targets:
            return distance

        # Apply the same instruction to every robot
        for direction in "DRUL":
            new_position = tuple(
                move(direction, maze, index, size)
                for (maze, size), index in zip(mazes, positions)
            )
            if new_position not in visited:
                visited.add(new_position)
                queue.append((new_position, distance + 1))

    return None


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
            bfs([maze])
            for maze in split_region(region)
        )

        # Multiply the results of individual regions
        result *= total

    return result


def part_two(data):
    result = 1

    for region in get_regions(data):
        mazes = split_region(region)

        # Find the minimum number of broadcast instructions
        total = bfs(mazes)

        # Multiply the results of individual regions
        result *= total
        print(total)

    return result