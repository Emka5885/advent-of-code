def part_one(data):
    program = data[0]
    waypoints = "roygbv"

    distance = 0
    current_index = 0
    for point in program:
        index = waypoints.find(point)
        road = index - current_index
        if road == 0:
            distance += 6
        elif road > 0:
            distance += road
        else:
            distance += 6 + road
        current_index = index
    return distance