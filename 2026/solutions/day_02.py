def part_one(data):
    program = data[0]
    waypoints = "roygbv"
    size = len(waypoints)

    distance = 0
    current_index = 0

    for point in program:
        index = waypoints.index(point)
        road = (index - current_index) % size
        distance += road if road != 0 else size
        current_index = index

    return distance