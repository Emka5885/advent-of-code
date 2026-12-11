ACCUMULATOR = 2026

operations = {
    "+" : lambda x, b: x + int(b),
    "-": lambda x, b: int(b) - x,
    ">": lambda x, b: False if x < int(b) else True,
    "<": lambda x, b: False if x > int(b) else True,
}


def part_one(data):
    acc = ACCUMULATOR
    for line in data:
        line_data = line.split()
        print(line_data)
        number = line_data[2] if line_data[2] != "acc" else line_data[4]

        if '>' in line_data:
            if not operations[">"](acc, line_data[-1]):
                continue
        elif '<' in line_data:
            if not operations["<"](acc, line_data[-1]):
                continue

        acc = operations[line_data[3]](acc, number)

    return acc