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

    for i in range(size):
        distance += size * counter[current]
        counter.pop(current)
        if len(counter) == 0:
            break
        left = counter.keys()

        distances = {}
        current_index = WAYPOINTS.index(current)
        for  l in left:
            index = WAYPOINTS.index(l)
            distances.update({l : (index - current_index) % size or size})
        sorted_distances = sorted(distances.items(), key=lambda x: x[1], reverse=True)
        current = sorted_distances[0][0]
        distance += sorted_distances[0][1]
        counter[current] -= 1

    return distance