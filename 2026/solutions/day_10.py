from collections import deque


def bfs(region, start, size):
    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        index, distance = queue.popleft()

        if region[index] == "S":
            return distance

        for neighbor in get_neighbors(region, index, size):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append((neighbor, distance + 1))

    return None


def get_neighbors(region, index, size):
    neighbors = []

    if index >= size:
        neighbors.append(index - size)

    if index + size < len(region):
        neighbors.append(index + size)

    if index % size != 0:
        neighbors.append(index - 1)

    if index % size != size - 1:
        neighbors.append(index + 1)

    return [i for i in neighbors if region[i] != "#"]


def part_one(data):
    regions = []
    next_path = False
    region = []

    for row in data:
        if row == "":
            next_path = True
        elif all(r == "#" for r in row):
            continue
        elif next_path:
            next_path = False
            regions.append(region)
            region = [row]
        else:
            region.append(row)
    regions.append(region)

    new_regions = []
    regions_counter = 1

    for region in regions:
        region_counter = 0
        size = len(region[0])
        divide_index = []

        for i in range(len(region[0])):
            if all(region[r][i] == "#" for r in range(len(region))):
                divide_index.append(i)

        counter = len(divide_index) - 1
        size -= len(divide_index)
        size /= counter

        new_region = ["" for _ in range(counter)]
        for row in region:
            for i in range(counter):
                r = row[divide_index[i]+1:divide_index[i+1]]
                new_region[i] += r
        new_regions.append(new_region)

        for nr in new_region:
            start = nr.index("@")
            region_counter += bfs(nr, start, int(size))
        regions_counter *= region_counter

    return regions_counter