from collections import Counter

WAYPOINTS = "roygbv"


def part_one(data):
    program = data[0]
    size = len(WAYPOINTS)

    distance = 0
    current_index = 0

    for point in program:
        index = WAYPOINTS.index(point)

        # Calculate the distance or make a full lap if the waypoint is the same.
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
        # Make full laps for the current waypoint.
        distance += size * counter.pop(current, 0)

        if not counter:
            break

        current_index = WAYPOINTS.index(current)
        left = counter.keys()

        # Calculate distances to remaining waypoints.
        distances = {
            point: (WAYPOINTS.index(point) - current_index) % size or size
            for point in left
        }

        # Choose the farthest waypoint.
        current, road = max(distances.items(), key=lambda x: x[1])
        distance += road

        # Mark one visit as completed.
        counter[current] -= 1

    return distance