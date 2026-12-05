def part_one(data):
    buttons = [button[1:-1] for button in data[0].split()]

    operations = {}
    for button in buttons:
        if button.isdigit():
            operations[button] = lambda x, b=button: int(str(x) + b)
        elif button.startswith("*"):
            operations[button] = lambda x, b=button: x * int(b[1:])
        elif button.startswith("/"):
            operations[button] = lambda x, b=button: x // int(b[1:])
        elif button == "bksp":
            operations[button] = lambda x: x // 10
        elif button == "oct":
            operations[button] = lambda x: int(oct(x)[2:])
        else:
            operations[button] = lambda x, b=button: int(str(x).replace(b[0], b[3]))

    possibilities = set()
    for operation in operations.values():
        value = operation(0)
        possibilities.add(value)
        for operation1 in operations.values():
            value1 = operation1(value)
            possibilities.add(value1)
            for operation2 in operations.values():
                value2 = operation2(value1)
                possibilities.add(value2)

    result = sum(possibilities)

    return result