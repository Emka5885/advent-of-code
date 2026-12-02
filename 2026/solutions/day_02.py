from collections import Counter

WAYPOINTS = "roygbv"


def part_one(data):
    program = data[0]
    size = len(WAYPOINTS)

    distance = 0
    current_index = 0

    for point in program:
        index = WAYPOINTS.index(point)
        distance += (index - current_index) % size or size
        current_index = index

    return distance


def part_two(data):
    program = data[0]
    size = len(WAYPOINTS)
    counter = Counter(program)

    distance = 0
    current = "r"

    while counter:
        distance += size * counter.pop(current, 0)

        if not counter:
            break

        current_index = WAYPOINTS.index(current)
        left = counter.keys()

        distances = {
            point: (WAYPOINTS.index(point) - current_index) % size or size
            for point in left
        }

        current, road = max(distances.items(), key=lambda x: x[1])
        distance += road
        counter[current] -= 1

    return distance