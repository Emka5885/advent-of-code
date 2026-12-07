operations = {
    "+" : lambda x, b: x + int(b[1:]),
    "-": lambda x, b: x - int(b[1:])
}

def dfs(data, current):
    first, second = data[current]

    if first.isdigit():
        return int(first), int(second)

    if isinstance(second, list):
        previous_coordinates = dfs(data, first)
        new_coordinate_x = operations[second[0][0]](previous_coordinates[0], second[0])
        new_coordinate_y = operations[second[1][0]](previous_coordinates[1], second[1])
        return new_coordinate_x, new_coordinate_y

    point1 = dfs(data, first)
    point2 = dfs(data, second)

    x = (point1[0] + point2[0]) / 2
    y = (point1[1] + point2[1]) / 2

    return int(x), int(y)


def part_one(data):
    lines = [line.split(" ") for line in data]
    dictionary = {
        line[0]: (
            [line[3], line[5]] if len(line) > 5 else
            [line[4], line[2].split(",")] if len(line) == 5 else line[3].split(","))
        for line in lines
    }

    coordinates = dfs(dictionary, "SHOVEL")

    return coordinates